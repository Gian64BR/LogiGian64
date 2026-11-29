<p align="center">
  <img src="assets/logigian64-logo.png" width="108" alt="Icono de LogiGian64">
</p>

<h1 align="center">LogiGian64</h1>

<p align="center">Crea macros, guárdalas en perfiles y asígnalas directamente sobre la imagen de tu ratón o teclado.</p>

<p align="center">
  <a href="https://github.com/Gian64BR/LogiGian64/releases/latest"><strong>Descargar</strong></a>
  · <a href="#instalación">Instalación</a>
  · <a href="#crear-y-asignar-una-macro">Guía rápida</a>
  · <a href="docs/media/logigian64-social.png">Imagen para compartir</a>
  · <a href="LICENSE">Licencia MIT</a>
</p>

<p align="center"><strong>Windows 10/11 x64</strong> · <strong>Linux x64</strong> (versión de prueba)</p>

<p align="center">
  <a href="docs/media/logigian64-asignaciones.png"><img src="docs/media/logigian64-asignaciones.png" width="960" alt="Pantalla de asignaciones de LogiGian64 con un Logitech G502 HERO y macros de ejemplo"></a>
  <br>
  <sub>Vista de asignaciones en Windows con un perfil de demostración.</sub>
</p>

## Instalación

### Windows

Descarga **LogiGian64-Setup.exe** desde [Releases](https://github.com/Gian64BR/LogiGian64/releases/latest) y sigue el asistente. Se instala para tu usuario, incluye desinstalador y permite crear un acceso directo.

También puedes descargar el ZIP portable, extraerlo y ejecutar `LogiGian64.exe`.
No requiere instalar Python en el equipo de destino.

Versión de prueba para Windows 10/11 x64. El instalador no tiene firma digital;
Windows puede mostrar un aviso de editor desconocido. Comprueba los archivos con
`Get-FileHash .\LogiGian64-Setup.exe -Algorithm SHA256` y el archivo SHA256SUMS.txt de la Release.

### Linux (versión de prueba)

Windows y Linux comparten la versión **0.3.5** y se distribuyen en
[una sola Release](https://github.com/Gian64BR/LogiGian64/releases/latest).
Descarga el `.exe` para Windows, el `.deb` x64 para Ubuntu 24.04/Mint 22 o el
archivo `Linux-source.tar.gz` para instalar desde fuentes en Debian y otras versiones.
Consulta [instalación, permisos y limitaciones de Linux](linux/README-LINUX.md).
El código Linux está en `linux/`; Windows conserva su implementación nativa.
macOS todavía no está implementado.

Las próximas actualizaciones mantendrán una versión y una Release para ambas
plataformas. Consulta [cómo preparar una publicación conjunta](RELEASING.md).

## Crear y asignar una macro

1. Selecciona tu periférico en **Dispositivos**.
2. Pulsa **Crear nueva macro**, escribe su nombre y elige el modo.
3. Añade teclas, botones, rueda, retardos, texto/emojis, aplicaciones o acciones
   multimedia con **+**. La grabación se añade a la sección actual; F8 la termina.
4. Puedes elegir retardo estándar de 50 ms, tiempos por paso, color y mostrar u
   ocultar las liberaciones. **Editar tiempos / pasos** abre la tabla detallada.
5. Guarda, vuelve a Asignaciones y arrastra la macro al objetivo del periférico.
6. Pulsa y suelta físicamente el botón o tecla solicitado para identificarlo y
   guarda la asignación. No se adivina el botón a partir de acciones de otro software.

## Modos de ejecución

| Modo | Al pulsar | Al soltar |
|---|---|---|
| Sin repetición | Ejecuta una vez inmediatamente | Permite terminar esa ejecución |
| Repetir durante pulsación | Inicia el bucle | Lo interrumpe, incluidas las esperas, y libera entradas pendientes |
| Alternante | Primera pulsación inicia; siguiente pulsación detiene | No detiene el bucle |
| Secuencia | Ejecuta Al pulsar y después repite Durante pulsación | Interrumpe la fase central y ejecuta Al soltar |

En Secuencia se editan las tres secciones por separado. Se puede, por ejemplo,
pulsar Ctrl en la primera sección, repetir clics en la segunda y soltar Ctrl en
la tercera. Si se suelta rápidamente, la parte Al pulsar también se puede
interrumpir; solo se liberan salidas que realmente llegaron a pulsarse.

**Ctrl+Alt+F12** detiene las macros, pausa asignaciones y desconecta/restaura el
control directo. F9 ya se puede utilizar como acción o activador.
Para comprobar el modo mientras se mantiene pulsado se debe usar el activador
físico asignado.

## G502 HERO: botones físicos G1–G11

El adaptador directo está limitado a **Logitech G502 HERO 046D:C08B**. Consulta
HID++ en el propio dispositivo; no depende de la base de datos de G HUB.

Desde 0.2.13 el control de botones del G502 se inicia automáticamente al abrir LogiGian64, también en la bandeja y sin seleccionar el dispositivo. Si G HUB está abierto, el inicio automático se cancela sin cerrarlo ni mostrar diálogos. Puedes usar **Activar botones G** para reintentar manualmente. En ese caso se muestra una confirmación
para cerrar su interfaz, bandeja y agente. Guarda antes las ediciones pendientes
en G HUB. No se modifica su configuración ni se detiene el actualizador.

Nexus guarda el modo y mapa actuales, inicia el canal de botones físicos y reserva
los botones asignados en un mapa temporal del modo host. La calibración confirma
el control físico al pulsarlo. Al quitar asignaciones, desconectar el control o
salir se restaura la configuración anterior. No se escribe flash ni memoria de
perfiles integrados. Si G HUB reaparece, el adaptador se detiene para evitar
controladores simultáneos.

El adaptador requiere validación física de extremo a extremo con tus botones;
la detección de 11 botones y las consultas de modo/mapa se verificaron en este
G502, y las transiciones/restauraciones se probaron con transporte controlado.
No se afirma que las escrituras de mapa y todos los botones se hayan probado
físicamente todavía. Si una restauración falla, se conserva la sesión para
reintentar; no se informa de restauración exitosa sin confirmación.

## Otros periféricos y límites

- Windows Raw Input permite detectar teclados y ratones sin depender de la marca.
- En dispositivos genéricos, las macros responden al activador, pero conservan
  también su acción original. La supresión física requiere un adaptador del modelo.
- Los botones que no se exponen a Windows necesitan un adaptador como el del G502.
- DPI físico disponible para G502 HERO 046D:C08B con control directo activo y
  confirmación de lectura. RGB por zonas también disponible en este modelo. Polling y escritura en memoria
  integrada no están implementados. Otros modelos mantienen niveles de referencia.
- Los perfiles se seleccionan manualmente. Nexus debe permanecer abierto o en la
  bandeja. Windows puede bloquear SendInput hacia aplicaciones con más privilegios.
- Los juegos que ignoren entrada sintética no están verificados.

Datos: `%LOCALAPPDATA%\NexusHub\profiles.json`. El formato 0.2 conserva una copia
v1 antes de guardar el nuevo esquema. La biblioteca permite importar/exportar JSON.
No se capturan ni guardan teclas fuera del modo de grabación activado por el usuario.

## Imágenes

En un equipo con G HUB instalado, Nexus puede leer sus imágenes locales de
referencia para mostrar el G502 frontal/lateral. Las imágenes opcionales de G HUB siguen siendo propiedad de su titular. Desde 0.2.12 se incluyen vistas oficiales del producto como alternativa independiente de G HUB, con su procedencia en THIRD_PARTY_NOTICES.md.

## Desarrollo

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
python -m unittest discover -s tests -v
.\build.ps1
```

Código original MIT. Dependencias: Qt/PySide6, Python y HIDAPI. El motor de modos
está en `nexus/macro_engine.py`; los perfiles en `nexus/core.py`; el adaptador
HID++ en `nexus/g502.py`; el espacio de trabajo en `nexus/studio.py` y
`nexus/studio_widgets.py`. Consulta `VALIDATION.md` y `THIRD_PARTY_NOTICES.md`.

## Menú de cada botón

Pulsa el círculo o su nombre para abrir **Usar predeterminada**, **Desactivar**
o **Asignar macro**. Desactivar quita inmediatamente la macro de ese botón y
lo deja únicamente con el círculo, sin línea ni texto; se guarda por perfil.
No requiere activar Botones G ni calibración. La acción nativa de un ratón HID
genérico continúa disponible. En el G502 conectado directamente, los controles
ya identificados también se suprimen en el mapa temporal mientras Nexus está activo.

Usar predeterminada elimina la personalización de Nexus y devuelve el botón al
mapa original capturado al conectar; no restablece perfiles de fábrica de G HUB.

## KNUP KP-V84

El mouse identificado por el usuario como KNUP KP-V84 (USB 30FA:0400) tiene
ilustraciones propias superior y lateral basadas en sus referencias. Se incluyen
en el ejecutable y los paquetes. VISTA 1 muestra los clics principal, secundario
y central; VISTA 2 muestra Atrás y Adelante. No se declara soporte de control
DPI, iluminación o supresión física para este mouse HID genérico.

## Grabación y guardado

Guardar confirma la macro y vuelve a Asignaciones. El retardo estándar aplica
el valor visible (50 ms inicialmente) a cada acción y lo muestra en la tabla;
las pausas explícitas conservan su duración. Desmarcarlo permite editar tiempos
individuales. Se graban combinaciones de teclado, clic izquierdo/derecho,
central, laterales y rueda, también dentro de Nexus. El control de inicio/fin
de grabación queda excluido; F8 finaliza y Ctrl+Alt+F12 detiene las macros.

Para asignar una macro a Central, Lateral 4 o Lateral 5 de un ratón HID genérico,
pulsa y suelta el botón solicitado. En estos ratones, Atrás y Adelante conservan
su acción original.

En ASTER, abre **Detectar dispositivos**, selecciona el ratón y el teclado del
puesto y elige **Asignar a este puesto**. Si Raw Input no identifica el ratón
genérico seleccionado, sus botones central y laterales se pueden aprender mediante
la entrada compartida del puesto. Mueve el puntero o pulsa una tecla para que
LogiGian64 pueda detectar las entradas que ASTER comunica al usarlas por primera vez.

## Biblioteca y navegación

Clic derecho sobre una macro abre Editar, Renombrar y Eliminar. La lista muestra
sus nombres sin prefijo M. Los iconos de navegación lateral muestran fondo celeste
solamente en la sección seleccionada.

## Mantener pulsado

Quinta opción al crear una macro. Graba o añade las teclas y clics que quieres
mantener (pueden ser varios a la vez). La primera pulsación del activador envía
una sola pulsación de cada salida y las deja mantenidas, incluso al soltar el
activador. La siguiente pulsación las libera. No hay bucle ni temporizador; se
ignoran retardos y liberaciones grabadas. Admite teclas y botones del mouse.
Detener, pausar asignaciones, cerrar Nexus o sustituir la macro libera las
salidas pendientes. La prueba manual sigue siendo finita.


## Configuración e inicio con Windows

El engranaje inferior izquierdo permite activar o desactivar **Iniciar con Windows**.
Las instalaciones nuevas lo activan por defecto para el usuario actual; las
actualizaciones conservan la elección anterior. La desinstalación elimina la entrada.
Al iniciar sesión, se ejecuta directamente en la bandeja sin mostrar la ventana.
Abrir manualmente sigue mostrando la interfaz. Doble clic en el icono de la
bandeja también permite abrirla.
El menú también permite pausar asignaciones, detener macros y restaurar el control,
abrir la carpeta de perfiles y minimizar a la bandeja.

## Sensibilidad y bandeja (0.2.7)

La pantalla Sensibilidad permite arrastrar cinco niveles o editar sus valores.
En el **G502 HERO 046D:C08B**, pulsa **Activar control y aplicar DPI**. Una vez
conectado, seleccionar o mover un punto cambia el DPI físico mediante HID++
0x2201. El valor solo se informa como aplicado cuando el sensor lo confirma por
lectura. Se respetan el rango y los pasos comunicados por el dispositivo. Al
salir o desconectar el control directo se restaura el DPI anterior. No se escribe
la memoria integrada. En otros modelos los niveles siguen siendo de referencia.
La velocidad global de Windows es un control independiente.

Para asignar una macro, créala, añade o graba acciones y guarda. Si pulsas un
objetivo con la biblioteca vacía, se abre la creación de macro. Al guardar se
retoma la asignación. En el G502 se conecta el control directo antes de identificar
el botón: pulsa y suelta el botón físico y guarda la asignación. Si G HUB está
abierto, el programa pide confirmación antes de cerrarlo. Las macros de G HUB
no se importan automáticamente.

La X oculta la ventana sin detener las macros. Doble clic en el icono de la
bandeja vuelve a abrirla. Para terminar el programa, elige **Salir** en su menú.

## Protección permanente de los clics principales (0.2.7)

Clic izquierdo y derecho (G1/G2) están protegidos. No se pueden asignar a macros
ni desactivar, tampoco al calibrar otro objetivo. Los perfiles antiguos y los
importados omiten sus asignaciones o desactivaciones sin borrar las macros.
El controlador del G502 mantiene sus entradas nativas 1 y 2, incluso si recibe
una solicitud antigua para suprimirlas. Los demás botones continúan disponibles.

## Iluminación RGB por zonas (0.2.7)

En el G502 HERO, abre Iluminación y activa **Control de LogiGian64**. Elige
Principal o Logotipo y ajusta apagado, color fijo, respiración o ciclo de colores,
color, período (1000–20000 ms) y brillo (0–100%). La vista del ratón se anima
y las zonas se pueden sincronizar con el mismo efecto. Los ajustes se guardan
por dispositivo. El color hexadecimal y la paleta permiten elegir el tono.

Los cambios reales se envían por HID++ 0x8070 y se confirman por lectura. Son
volátiles: al desactivar el control o salir se restauran los efectos anteriores.
La iluminación no modifica el DPI, los botones ni la memoria integrada. Otros
modelos disponen de vista previa hasta que tengan un adaptador RGB compatible.
Las imágenes opcionales de G HUB se leen localmente y no se distribuyen.

El inicio automático con Windows siempre se ejecuta solo en la bandeja; abrir
la aplicación manualmente muestra la ventana.

## Detección e identificación de modelos (0.2.7)

La página de dispositivos muestra periféricos físicos y agrupa sus interfaces
por Container ID. Las interfaces virtuales de G HUB/Logitech se reconocen por
su ascendencia PnP y no se muestran como teclados o ratones físicos. No se
deshabilitan sus controladores. El diagnóstico --diagnose conserva una lista
separada de interfaces virtuales excluidas. Los dispositivos de procedencia
desconocida se mantienen visibles.

En Configurar, pulsa **Identificar modelo** para guardar fabricante y modelo de
una unidad que comunique un nombre genérico. Los datos se guardan localmente en
%LOCALAPPDATA%\NexusHub\device-identities.json y se comprueban junto con el tipo
y VID/PID. No se aplican a otros equipos o unidades con los mismos IDs USB.
Si Windows cambia el Container ID (por ejemplo, al mover un dispositivo sin
serie USB a otro puerto), puede ser necesario identificar esa unidad de nuevo.
El nombre no habilita funciones RGB o de firmware que el modelo no soporte.

## Foto del KUMARA y macros F1–F12 (0.2.7)

Las unidades identificadas como Redragon KUMARA K552RGB-1 muestran la fotografía
original aportada por el usuario en su tarjeta y en Asignaciones. La imagen se
conserva sin modificar; la vista encuadra el cuerpo del teclado. Otros teclados
con el mismo VID/PID no reciben automáticamente esa foto ni ese modelo.

Crea o guarda una macro y arrástrala sobre F1–F12, o pulsa una de esas teclas en
la foto. Selecciona la macro y guarda: las teclas de función tienen códigos
conocidos y no requieren calibración. La asignación solo responde al teclado
seleccionado. El resto de teclas no admite asignaciones ni desactivaciones.
Las macros pueden seguir grabando y reproduciendo todas las teclas como acciones.

Windows conserva la función original de F1–F12; este adaptador no suprime esa
función. Por ejemplo, F5 puede actualizar una página además de ejecutar la macro.
F8 detiene la grabación mientras se graba y funciona como activador fuera de ella.
Ctrl+Alt+F12 continúa reservado para la parada de emergencia; F12 sin modificadores
se puede asignar normalmente. Usar predeterminada quita la macro de la tecla.

## Desactivar una macro de teclado (0.2.9)

Haz clic derecho sobre F1–F12 y elige **Desactivar macro**. También puedes
seleccionar la asignación en la lista del panel izquierdo y pulsar el botón
**Desactivar macro**. La asignación y sus pasos se conservan; el botón cambia
a **Activar macro** para recuperarla. Si esa tecla estaba ejecutando una macro,
se interrumpe y se liberan sus salidas mantenidas, sin detener una macro de otra
tecla. La tecla física continúa con su función original.

La lista marca las asignaciones desactivadas y la foto mantiene sus objetivos
disponibles para reactivarlos. Quitar asignación sigue siendo una acción distinta.
Se incluye la fotografía actualizada que aportó el usuario.

Identificar modelo permite recordar el nombre al cambiar de puerto USB en este
equipo. Solo se reutiliza una identificación confirmada cuando hay una única
unidad coincidente y no existen modelos ambiguos. No se cambia el identificador
de asignaciones ni se presupone el modelo en otros equipos.

## Corrección 0.2.9

El perfil Redragon K552RGB-1 y su fotografía se incluyen para el descriptor genérico 0C45:5004. No requieren identificación local previa. Los nombres identificados manualmente tienen prioridad; Identificar modelo permite corregir equipos que compartan ese identificador USB.

## Mejoras 0.2.10

- Indicadores verdes de conexión para ratón y teclado, con texto gris.
- Tarjetas de perfiles redondeadas, selección turquesa y botones de renombrar y eliminar dentro de cada tarjeta. Eliminar conserva la confirmación y la protección del último perfil.
- Consulta de botones por dispositivo mediante Raw Input de Windows. Los ratones genéricos muestran los botones informados; si el dato no está disponible, no se inventan botones laterales. Algunos controladores pueden informar capacidades distintas de los botones físicos y los botones especiales de modelos compatibles requieren su adaptador.
- Imagen genérica del ratón con fondo transparente para dispositivos sin imagen de modelo; las imágenes de modelos reconocidos conservan prioridad. La imagen es representativa, no prueba de que existan todos los botones dibujados.
- Se rechaza asignar macros a botones no disponibles en un ratón genérico con capacidad conocida. Clic izquierdo y derecho permanecen protegidos.

## Optimización 0.2.11

Menos trabajo al procesar entrada del mouse, actualizar el editor y dibujar la vista RGB. Las secuencias sin acciones durante la pulsación esperan sin consultas periódicas. Se mantienen el diseño, las funciones y los perfiles. 90 pruebas automatizadas aprobadas; detalles y límites en PERFORMANCE.md.

## Corrección 0.2.12

El G502 HERO conserva una imagen del modelo aunque G HUB se haya desinstalado o sus archivos no estén disponibles al iniciar Windows. Se incluyen vistas superior y lateral, con sus puntos de asignación adaptados. La tarjeta muestra 11 controles físicos; el dato HID de Windows se conserva en el diagnóstico. 94 pruebas aprobadas.

## Botones G automáticos (0.2.13)

El G502 HERO activa su control directo al iniciar la aplicación y al conectar el mouse, sin pulsar Activar botones G. Usa las asignaciones del perfil activo. Desconectar manualmente o usar Ctrl+Alt+F12 suspende el inicio automático hasta una nueva activación manual o el próximo inicio de la aplicación. Los errores no abren ventanas al arrancar y no provocan reintentos continuos. La detección de G HUB sigue evitando controladores simultáneos.

## Reconexión, cierre y sensibilidad por perfil (0.2.14)

- Desconectar y reconectar el G502 recupera el control sin confundir la extracción USB con una desconexión manual. Los mensajes tardíos de una conexión anterior no desactivan la nueva.
- Los niveles, el DPI elegido y la velocidad del puntero de Windows se guardan dentro de cada perfil y se recuperan al abrir la aplicación o cambiar de perfil. Las preferencias anteriores se migran; duplicar o exportar un perfil conserva su sensibilidad.
- Al salir se restaura el estado anterior del sensor; al abrir se aplica de nuevo el valor del perfil activo. La selección guardada no se sustituye por la lectura inicial del sensor.
- Salir desde la bandeja termina la aplicación tanto con la ventana abierta como oculta. Una restauración USB fallida ya no bloquea indefinidamente el cierre; se conserva un diagnóstico local sin afirmar que la restauración se confirmó.

111 pruebas automatizadas aprobadas, incluidas pruebas de cierre en procesos separados.

## Editor de macros 0.2.15 (prueba local)

Retardos separados entre acciones y tabla Pulsar / Retardo / Soltar; selección resaltada y borrado con Suprimir en la línea de tiempo o la tabla. Aplicar actualiza la vista desde la tabla. El menú + conserva las acciones y el diálogo Acción de retardo pide solo milisegundos. El tiempo de una acción de texto controla la pausa entre letras. Se retiran los botones duplicados Añadir, Prueba única y Detener del editor; Guardar, Restablecer y la parada de emergencia siguen disponibles.

## Prueba local 0.2.16

Edición de acciones de texto con doble clic o clic derecho → Editar, conservando su retardo. Las macros nuevas empiezan en rojo; su color individual aparece en sus nombres. Las vistas laterales de los mouse se muestran verticales con sus objetivos ajustados.

## Prueba local 0.2.28

Nombres de macros blancos por defecto, con color externo solo cuando se personaliza dentro de esa macro. Mouse centrado sobre el texto y los botones Vista 1 / Vista 2, conservando la separación vertical.

## Frecuencia de respuesta del G502 HERO

En Sensibilidad, selecciona los Hz comunicados por el mouse. La aplicación envía la frecuencia y espera su confirmación. Se guarda por perfil y se recupera al abrir o reconectar. Al cerrar el control se restaura la frecuencia anterior de la sesión. No cambia el DPI ni la velocidad del puntero de Windows.
