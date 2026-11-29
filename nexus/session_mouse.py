"""Observe physical mouse buttons on the current Windows desktop."""

import ctypes as C
from ctypes import wintypes as W
from threading import Event, Thread

from .windows import user32, kernel32, UPTR


SESSION_MOUSE = -(1 << 62)
HOOKPROC = C.WINFUNCTYPE(C.c_ssize_t, C.c_int, UPTR, C.c_ssize_t)


class MouseHookPacket(C.Structure):
    _fields_ = [('point', W.POINT), ('data', W.DWORD), ('flags', W.DWORD),
                ('time', W.DWORD), ('extra', UPTR)]


user32.SetWindowsHookExW.argtypes = [C.c_int, HOOKPROC, W.HINSTANCE, W.DWORD]
user32.SetWindowsHookExW.restype = W.HANDLE
user32.CallNextHookEx.argtypes = [W.HANDLE, C.c_int, UPTR, C.c_ssize_t]
user32.CallNextHookEx.restype = C.c_ssize_t
user32.UnhookWindowsHookEx.argtypes = [W.HANDLE]
user32.GetMessageW.argtypes = [C.POINTER(W.MSG), W.HWND, W.UINT, W.UINT]
user32.PeekMessageW.argtypes = [C.POINTER(W.MSG), W.HWND, W.UINT, W.UINT, W.UINT]
user32.PostThreadMessageW.argtypes = [W.DWORD, W.UINT, UPTR, C.c_ssize_t]
kernel32.GetModuleHandleW.argtypes = [W.LPCWSTR]
kernel32.GetModuleHandleW.restype = W.HMODULE
kernel32.GetCurrentThreadId.restype = W.DWORD


def mouse_button_event(message, packet):
    if packet.flags & 3:
        return None
    if message in (0x207, 0x208):
        return {'type': 'mouse', 'button': 'middle', 'down': message == 0x207}
    if message in (0x20B, 0x20C):
        button = {1: 'x1', 2: 'x2'}.get(packet.data >> 16)
        if button:
            return {'type': 'mouse', 'button': button, 'down': message == 0x20B}
    return None


class SessionMouseHook:
    def __init__(self, emit):
        self.emit = emit
        self.ready = Event()
        self.stopping = Event()
        self.thread = None
        self.thread_id = None
        self.error = None

    def start(self):
        if self.thread is None:
            self.thread = Thread(target=self.run, name='LogiGian64-session-mouse', daemon=True)
            self.thread.start()
        if not self.ready.wait(2):
            raise OSError('Windows tardó demasiado en activar la entrada de ratón del puesto.')
        if self.error:
            raise self.error

    def run(self):
        @HOOKPROC
        def callback(code, message, lparam):
            if code == 0 and message in (0x207, 0x208, 0x20B, 0x20C):
                event = mouse_button_event(message, MouseHookPacket.from_address(lparam))
                if event and not self.stopping.is_set():
                    self.emit(event)
            return user32.CallNextHookEx(None, code, message, lparam)

        message = W.MSG()
        user32.PeekMessageW(C.byref(message), None, 0, 0, 0)
        self.thread_id = kernel32.GetCurrentThreadId()
        hook = user32.SetWindowsHookExW(14, callback, kernel32.GetModuleHandleW(None), 0)
        if not hook:
            self.error = C.WinError(C.get_last_error())
        self.ready.set()
        if hook:
            try:
                while not self.stopping.is_set() and user32.GetMessageW(C.byref(message), None, 0, 0) > 0:
                    pass
            finally:
                user32.UnhookWindowsHookEx(hook)

    def close(self):
        self.stopping.set()
        if self.thread and self.thread.is_alive():
            if self.thread_id:
                user32.PostThreadMessageW(self.thread_id, 0x0012, 0, 0)
            self.thread.join(2)
