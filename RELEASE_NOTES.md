# LogiGian64 0.3.7 — Windows y Linux

## Cambios desde la v0.3.5

- **Teclado HAVIT KB830WB.** Imagen del teclado y objetivos de asignación F1–F12.
- **Ratón inalámbrico HAVIT.** Imagen del modelo blanco y objetivos para los clics principales y la rueda. Puedes identificar el modelo con «HAVIT Mouse inalámbrico» en el menú de dispositivos.
- **Receptores inalámbricos compartidos en Windows.** Se conservan el teclado y el ratón como dispositivos independientes cuando ambos se identifican por separado. La identificación del usuario puede recordarse al cambiar de puerto USB cuando la coincidencia es única. El receptor 1EA7:0066 puede usar descriptores genéricos, por lo que la confirmación del modelo se guarda en cada equipo.
- **Windows con ASTER.** Los botones G del G502 HERO asignado al puesto se activan automáticamente al abrir LogiGian64 o al iniciar sesión con la aplicación en la bandeja, según las asignaciones del perfil activo.
- **Linux.** La edición de prueba incluye las imágenes HAVIT y mantiene la identificación local de modelos y la activación automática del G502 HERO con evdev/uinput.

## Descargas

| Sistema | Archivo |
|---|---|
| Windows 10/11 x64 | `LogiGian64-Setup.exe` |
| Windows portable | `LogiGian64-0.3.7-Windows-x64.zip` |
| Ubuntu 24.04 / Linux Mint 22, amd64 | `LogiGian64-0.3.7-amd64.deb` |
| Debian y otras versiones de Linux | `LogiGian64-0.3.7-Linux-source.tar.gz` |

Los paquetes incluyen fuentes, manifiestos y un archivo común `SHA256SUMS.txt`.

## Validación y alcance de Linux

Se ejecutaron 166 pruebas en Windows y 89 en Linux. Se comprobó la detección del conjunto HAVIT conectado en Windows y la presentación de sus imágenes en ambas ediciones.

El `.deb` requiere amd64 y glibc 2.39 o posterior. La [guía de Linux](https://github.com/Gian64BR/LogiGian64/blob/v0.3.7/linux/README-LINUX.md) explica la instalación y los permisos de usuario.

Queda pendiente validar físicamente en Linux el conjunto HAVIT y el G502 (botones, DPI, frecuencia y RGB). El texto automático admite ASCII con distribución US. La velocidad global del puntero se configura desde el escritorio. Otras distribuciones y versiones de Linux requieren validación en un escritorio real.
