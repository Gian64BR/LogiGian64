# LogiGian64 0.3.5 — Windows y Linux

## Cambios desde la v0.3.3

- **Detección en Windows.** En **Detectar dispositivos** puedes actualizar por separado el inventario de ratones y teclados, identificar su modelo y, en ASTER, asignarlos al puesto. El inventario incluye dispositivos HID, USB, ACPI y Bluetooth compatibles.
- **Vínculos en ASTER.** Se agrupan las entradas que corresponden al mismo periférico y se puede reconocer la entrada del puesto cuando se usa por primera vez. Las tarjetas indican si el dispositivo está vinculado, usa la entrada compartida o espera una señal.
- **Ratón compartido en ASTER.** Cuando Raw Input no identifica el origen, el ratón genérico elegido puede usar la entrada de Windows del puesto para el botón central y los laterales 4 y 5. La escucha se activa durante el aprendizaje y mientras haya asignaciones activas para ese ratón. La alternativa excluye las pulsaciones generadas por software y los clics principales. El G502 HERO usa su ruta HID++ para los botones G.
- **Asignaciones más precisas.** Para guardar una macro en el botón central o lateral de un ratón genérico, pulsa y suelta el botón solicitado. Si cambia la entrada durante el aprendizaje, se vuelve a pedir la confirmación.

Linux recibe la versión 0.3.5 como parte de la misma Release y continúa en prueba con evdev/uinput.

## Qué descargar

| Sistema | Archivo |
|---|---|
| Windows 10/11 x64 | `LogiGian64-Setup.exe` |
| Windows portable | `LogiGian64-0.3.5-Windows-x64.zip` |
| Ubuntu 24.04 / Linux Mint 22, amd64 | `LogiGian64-0.3.5-amd64.deb` |
| Debian y otras versiones de Linux | `LogiGian64-0.3.5-Linux-source.tar.gz` |

También se incluyen las fuentes de Windows, los manifiestos de ambas plataformas
y un único `SHA256SUMS.txt`. Las fuentes completas de ambas plataformas están en
la etiqueta Git `v0.3.5`.

## Instalación de Linux y alcance

Consulta [la guía de Linux](https://github.com/Gian64BR/LogiGian64/blob/v0.3.5/linux/README-LINUX.md)
para instalar y habilitar los permisos como usuario normal. El `.deb` requiere
amd64 y glibc 2.39 o posterior; para otras versiones se ofrece la instalación desde fuentes.

En Linux queda pendiente validar el G502 físico (botones, DPI, frecuencia y RGB).
El texto automático admite ASCII con distribución US. Unicode y otras distribuciones
de teclado quedan pendientes. La velocidad global del puntero se configura en el
escritorio Linux. Debian y otras versiones necesitan validación en un escritorio real.

Se ejecutaron 164 pruebas en Windows y 89 en Linux. En Ubuntu 24.04 bajo WSL se
comprobaron la apertura del paquete, el inicio automático y el cierre con liberación
del bloqueo. La validación de las asignaciones en ASTER incluye pruebas automatizadas
de la pulsación y liberación del botón.
