"""Associate the ASTER input streams with models confirmed for this workplace."""

import ctypes as C
from ctypes import wintypes as W
from dataclasses import replace
import os
from pathlib import Path
import winreg


def workplace_number():
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\IBIK\ASTER') as key:
            directory = Path(winreg.QueryValueEx(key, 'InstallPath')[0])
        if not directory.is_absolute():
            return None
        api = C.WinDLL(str(directory / 'mute64.dll')).ProcessIdToTerminalId
        api.argtypes = [W.DWORD, C.POINTER(W.DWORD)]
        api.restype = W.BOOL
        index = W.DWORD()
        if api(os.getpid(), C.byref(index)) and index.value < 64:
            return index.value + 1
    except (OSError, AttributeError, TypeError):
        pass
    return None


def bind_session_devices(devices, selections):
    inventory = {device.id: device for device in devices if device.inventory_only}
    result = []
    live_models = {device.id for device in devices if not device.inventory_only and not device.aster_input}
    linked = {}
    for device in devices:
        if device.inventory_only:
            continue
        if device.aster_input:
            model = inventory.get(selections.get(device.kind))
            if model and model.kind == device.kind:
                if device.kind in linked:
                    current = linked[device.kind]
                    current.handles.extend(handle for handle in device.handles if handle not in current.handles)
                    current.button_count = max(current.button_count or 0, device.button_count or 0) or None
                    continue
                device = replace(model, handles=device.handles.copy(), button_count=device.button_count,
                                 inventory_only=False, aster_input=True)
                linked[device.kind] = device
            elif selections.get(device.kind) in live_models:
                continue
        result.append(device)
    for kind, identity in selections.items():
        model = inventory.get(identity)
        if kind not in linked and model and model.kind == kind:
            result.append(replace(model, aster_input=True))
    return result
