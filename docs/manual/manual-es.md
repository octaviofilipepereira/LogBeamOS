<!--
  Code & Powered by: Octávio Filipe Pereira Gonçalves / CT7BFV
  © 2026 Octávio Filipe Pereira Gonçalves — Todos os direitos reservados
  Licença GPL v3 (https://www.gnu.org/licenses/gpl-3.0.pt-br.html | https://www.gnu.org/licenses/gpl-3.0.html.en)
-->

# Manual de LogBeamOS

*Distribución Linux para radioaficionados*

Este es el manual que acompaña a LogBeamOS (LogBeamOS Update 26.12-2).

[Português](manual-pt.md) · [English](manual-en.md) · **Español** · [Français](manual-fr.md)

- [1. Primeros pasos](#1-primeros-pasos)
- [2. Conectar la radio](#2-conectar-la-radio)
- [3. Qué programa para qué](#3-qué-programa-para-qué)
- [4. Instalar y eliminar programas](#4-instalar-y-eliminar-programas)
- [5. Actualizar](#5-actualizar)
- [6. El mismo entorno en el PC y en la memoria USB (LogBeamOS Mobility)](#6-el-mismo-entorno-en-el-pc-y-en-la-memoria-usb-logbeamos-mobility)
- [7. EchoLink (LogBeamLink)](#7-echolink-logbeamlink)
- [8. Junto a Windows](#8-instalar-junto-a-windows)
- [9. Problemas frecuentes](#9-problemas-frecuentes)
- [10. Informar de un problema](#10-informar-de-un-problema)

## 1. Primeros pasos

- LogBeamOS arranca desde la memoria USB sin instalar nada en el ordenador. En el primer arranque se pregunta si quiere un usuario y una contraseña propios; sin ellos, la sesión se abre sola.
- Lo que haga en la memoria USB (ajustes, registros, archivos) queda guardado en ella y sigue allí en el arranque siguiente.
- En el escritorio: la carpeta **Programas de Radioaficionado** (todos los programas), **Radio y Equipo**, **Actualizar LogBeamOS**, **Gestor de Programas LogBeamOS**, **LogBeamOS Mobility**, **LogBeam Uplink** y este manual. Los programas también están en el menú, en el grupo *Radio-aficionados*.
- Para apagar: menú → botón rojo. No retire la memoria USB con LogBeamOS en marcha.

## 2. Conectar la radio

1. **Conecte la radio por USB.** En la mayoría de las radios no hace falta instalar ningún controlador: Linux ya lo tiene.
2. **Abra Radio y Equipo.** Aparecen la radio, el puerto CAT, la tarjeta de sonido de la radio y el COM correspondiente para N1MM+ y Log4OM.
3. **Probar CAT:** elija el modelo; con la velocidad *Automática*, se busca la velocidad a la que responde la radio. La prueba solo lee la frecuencia: nunca transmite.
4. **Configurar los programas…:** elija la radio en la lista y pulse *Configurar*. WSJT-X, JTDX, Fldigi, Not1MM y Direwolf pasan a usar la radio al mismo tiempo, con el sonido de la radio y el PTT por CAT. Antes de cambiar, se guarda una copia de la configuración de cada programa.
5. **N1MM+ y Log4OM:** en la misma pantalla, elija cómo usa la radio cada uno. *Solo N1MM+ (o Log4OM) usa la radio*: el programa habla directamente con la radio; mientras esté abierto, los demás programas no tienen CAT y, al cerrarlo, lo recuperan. *Usa la radio junto con los demás programas*: todos usan la radio al mismo tiempo; N1MM+ ve una «Kenwood TS-2000» y las funciones propias de su radio pueden no funcionar. Puede cambiar la elección cuando quiera, en *Configurar los programas…*. Log4OM debe abrirse una vez antes de poder configurarlo.

> La velocidad CAT tiene que ser la misma en el menú de la radio (por ejemplo, *CAT RATE* en las Yaesu).

## 3. Qué programa para qué

| Para… | Programa |
|---|---|
| FT8, FT4, WSPR | WSJT-X o JTDX · con FT2: Decodium · mapa de las estaciones oídas: GridTracker2 |
| Mensajes por teclado con señal débil | JS8Call |
| RTTY, PSK, Olivia y otros modos digitales | Fldigi (con Flrig, Flmsg y Flamp) |
| Concursos | N1MM+ (el de Windows, a través de Wine) o Not1MM |
| Libro de guardia (logbook) | Log4OM (a través de Wine), CQRLOG o KLog · envío a logbeam.org: LogBeam Uplink · envío a Wavelog: WaveLogGate |
| Confirmaciones en Logbook of The World (LoTW) | TQSL, de la ARRL: firma los QSO y los envía a LoTW |
| APRS | Direwolf (el módem por la tarjeta de sonido) y Xastir (el mapa); Xastir abre Direwolf solo y se conecta a él |
| Winlink (correo por radio) | Pat |
| Satélites | Gpredict (predicciones y seguimiento) · imágenes de satélites meteorológicos: SatDump |
| Receptores SDR | Gqrx o SDR++ · experimentos: GNU Radio |
| Voz digital e imagen | FreeDV · SSTV: QSSTV |
| Radios Icom y Kenwood a distancia | wfview |
| Programación de radios DMR | qdmr |
| DMR sin radio (BrandMeister) | VoxDMR (opcional: se instala con el *Gestor de Programas LogBeamOS*; pide su ID DMR y la contraseña de hotspot de BrandMeister) |
| EchoLink | LogBeamLink, sin abrir puertos en el router con el proxy automático: vea [7. EchoLink (LogBeamLink)](#7-echolink-logbeamlink) · Qtel (bajo demanda) |
| WIRES-X (Yaesu) | WIRES-X, a través de Wine. No viene con LogBeamOS: descárguelo en el sitio WIRES-X de Yaesu (hay que entrar con su ID), abra *WIRES-X* e indique el archivo .zip descargado. Después se indica el puerto COM de la HRI-200 o de la radio (modo PDN), para elegirlo en la pantalla *COM port setting* de WIRES-X. |
| Simulación de antenas | xnec2c |
| Análisis de espectro y análisis académicos del espectro radioeléctrico | 4ham Spectrum Analysis |

> qdmr, SatDump, Not1MM, Gqrx, GNU Radio, GridTracker2, Decodium, wfview y Qtel se instalan cuando se piden: el icono está ahí y, la primera vez, se pregunta si quiere instalar el programa (hace falta conexión a Internet). Vea [4. Instalar y eliminar programas](#4-instalar-y-eliminar-programas).

> En Xastir, antes de transmitir: indique su indicativo (Xastir lo pregunta la primera vez), cambie *MYCALL* en el archivo `direwolf.conf` de su carpeta personal y active la transmisión en *Interfaces*. Por defecto, Xastir solo recibe.

## 4. Instalar y eliminar programas

- El **Gestor de Programas LogBeamOS** busca, instala y elimina programas: los programas de radio y todo el demás software.
- En la página de inicio están los **Programas de Radioaficionado**, por grupos (modos digitales, registro y concursos, SDR, satélites, APRS y Winlink, voz digital, radio y utilidades), cada uno con su estado. En *Otros programas de radio* están los demás programas de radio de Ubuntu.
- Más abajo están las demás categorías: Internet, sonido y vídeo, gráficos, oficina, juegos, Flatpak, programas instalados y otras. La búsqueda, arriba, encuentra cualquier programa por su nombre o su descripción.
- Cada programa tiene su página, con la descripción, la versión, el origen, el espacio que ocupa y los botones *Instalar*, *Eliminar* y *Abrir*.
- Junto al nombre, una etiqueta indica de dónde viene cada programa: *Paquete del sistema (.deb)* o *Flatpak* y, en los programas de radio, también *LogBeam (GitHub)* (los programas del propio LogBeam), *Binario (GitHub)*, *Python (pipx)* o *Windows (Wine)*. Cuando el mismo programa existe en las dos formas, la búsqueda muestra las dos.
- **Programas bajo demanda:** qdmr, SatDump, Not1MM, Gqrx, GNU Radio, GridTracker2, Decodium, wfview y Qtel no vienen instalados, para que la imagen sea más pequeña, pero su icono está en el menú y en la carpeta **Programas de Radioaficionado**. Al pulsarlo, se pregunta si quiere instalarlo. El botón *Instalar todo* los instala todos de una sola vez, para que estén disponibles incluso sin conexión a Internet.
- Al eliminar un programa de radio, el acceso directo sale del menú y de la carpeta (los programas bajo demanda mantienen su icono). En 4ham, los datos y la configuración se guardan en `/var/lib/logbeamos/guardado`.
- N1MM+, Log4OM y WIRES-X (programas de Windows, mediante Wine) también se eliminan aquí. Para volver a instalarlos, el instalador se descarga del sitio web oficial y el gestor lo instala en Wine.
- En el menú, *Desinstalar* en un programa de radio abre el gestor en la página de ese programa. Las herramientas de LogBeamOS (Actualizar, Radio y Equipo, este manual, TQSL, LogBeamLink) forman parte del sistema y no se eliminan.
- En el USB, un programa instalado ocupa la parte del USB reservada a los datos; eliminarlo después no libera el espacio de los programas que venían en la imagen.

### Fuentes de Software

- *Fuentes de Software*, en el menú de la barra de título del gestor (el botón con tres rayas, a la derecha) o en la *Configuración del sistema* (*Orígenes del software*), muestra de dónde vienen los programas del sistema (paquetes .deb).
- La base del sistema viene del servidor de LogBeamOS, en logbeam.org, que la recibe cada día de su origen y la firma con clave propia. Aparece en la lista como *LogBeamOS — base del sistema*.
- Las fuentes que vienen con LogBeamOS solo se desactivan y se vuelven a activar, con el interruptor de cada una. Mientras una fuente está desactivada, los programas que vienen de ella no reciben actualizaciones.
- *Nueva fuente…* añade una fuente de otro proveedor: el nombre, la línea de la fuente que indica el proveedor (por ejemplo `deb https://packages.microsoft.com/repos/code stable main`) y la dirección https:// o el archivo de la clave de firma. Para un PPA de Ubuntu basta con escribir `ppa:usuario/nombre`: la clave se obtiene automáticamente.
- Las fuentes añadidas por el usuario o por otros programas se pueden eliminar: su clave de firma se elimina con ellas, si ninguna otra fuente la usa. El botón *Clave…* sustituye la clave de una fuente (por ejemplo, cuando la actualización indica que falta la clave).
- El botón *Actualizar Fuentes de Software*, siempre a la vista en la barra de título del gestor, actualiza las listas de paquetes y la lista de programas del gestor. LogBeamOS hace lo mismo automáticamente una vez al día, media hora después de encender el ordenador (nunca con una conexión de datos móviles). Una fuente que falle aparece en rojo, con el motivo.

### Snap permanece desactivado en LogBeamOS

LogBeamOS no incluye Snap, el sistema de distribución de software de Canonical, e impide que el gestor de paquetes apt lo instale de forma indirecta. Se trata de una opción deliberada del proyecto, y no de una limitación técnica, fundamentada en los principios que orientan LogBeamOS: previsibilidad, transparencia y adecuación al uso en radioafición.

#### Fundamentos de la decisión

**Un único mecanismo de actualización.** En LogBeamOS, todas las actualizaciones del sistema y de los programas pasan por Actualizar LogBeamOS, que presenta previamente lo que va a cambiar y espera la confirmación del usuario. El servicio `snapd`, por el contrario, descarga e instala nuevas versiones de forma autónoma, en segundo plano, sin ninguna intervención. La coexistencia de los dos mecanismos privaría al usuario del control sobre su propio sistema.

**Una tienda cerrada y exclusiva.** El servidor de la Snap Store es software propietario y solo Canonical puede operarlo; no es posible mantener un repositorio propio ni auditar lo que en ella se publica. LogBeamOS privilegia Flatpak, cuya tienda de referencia, Flathub, es de código abierto y admite repositorios independientes, al igual que el repositorio apt del propio LogBeamOS.

**Instalaciones no solicitadas.** Cuando `snapd` está presente, determinados paquetes `.deb` de Ubuntu, en particular Chromium, Firefox y Thunderbird, instalan, sin declararlo, la versión Snap correspondiente. En LogBeamOS, Firefox y Thunderbird se suministran en formato `.deb`, desde el repositorio del sistema.

**Compatibilidad con el equipo de radio.** Los Snaps se ejecutan en un aislamiento más restrictivo que el de los Flatpaks: el acceso a los puertos serie USB, del que depende el control CAT de los transceptores, exige interfaces que, en un ordenador común, no están disponibles. Un programa de radio distribuido en Snap podría, por ello, no comunicarse con la radio. En los Flatpaks incluidos en LogBeamOS, los permisos necesarios están configurados de antemano.

**Rendimiento e integración.** Cada Snap constituye un sistema de archivos montado por separado, con un arranque más lento, conservación de versiones anteriores en disco y una integración imperfecta con el tema, los iconos y los tipos de letra del escritorio.

**Coherencia con las herramientas de LogBeamOS.** El Gestor de Programas, Actualizar LogBeamOS y LogBeamOS Mobility no contemplan el formato Snap.

Los programas disponibles en Snap se encuentran, en general, accesibles en LogBeamOS a través del Gestor de Programas, en Flatpak o en `.deb`.

#### Activación por iniciativa del usuario

El usuario que, aun así, desee recurrir a Snap puede activarlo: para ello, deberá eliminar el archivo `/etc/apt/preferences.d/nosnap.pref` e instalar el paquete `snapd`. A partir de ese momento, `snapd` pasará a actualizarse a sí mismo y a los Snaps instalados, al margen de Actualizar LogBeamOS. El proyecto LogBeamOS no garantiza el funcionamiento de los programas instalados por esta vía ni presta soporte a los problemas que de ella se deriven: la responsabilidad de la activación, y de sus consecuencias, recae íntegramente en quien la efectúa.

## 5. Actualizar

- **Actualizar LogBeamOS** muestra los programas de radio y el sistema operativo, con la versión instalada, la disponible y el tamaño a descargar.
- **LogBeamOS Update** (este Actualizar, **Radio y Equipo** y este manual), **LogBeamLink** y **LogBeam Uplink** también se actualizan aquí. Vienen del repositorio de LogBeamOS en logbeam.org, que está firmado. La versión de LogBeamOS y la de LogBeamOS Update aparecen en la parte superior de la ventana.
- También actualiza las aplicaciones Flatpak y las extensiones de Cinnamon. En LogBeamOS instalado en el disco, elimina los kernels antiguos: quedan el que está en uso y el más reciente.
- Cada versión nueva de LogBeamOS llega también por aquí, sin necesidad de reinstalar. Solo lo que forma parte del arranque de la memoria USB exige grabarla de nuevo. Las novedades de cada versión están en [logbeam.org/logbeamos/novidades](https://logbeam.org/logbeamos/novidades/?hl=es).
- La lista tiene dos grupos: *Programas de radio* y *Sistema operativo* (los paquetes del sistema, Flatpak y las extensiones de Cinnamon). Marque lo que quiere actualizar; los *Paquetes del sistema* se abren con la flecha y cada paquete también se puede elegir. Atajos: *Radio*, *Sistema*, *Todo*, *Nada*.
- Pulse *Actualizar los marcados*. Durante la actualización se muestra lo que se está descargando, los MB, la velocidad y el tiempo que falta.
- Si se instala un nuevo kernel de Linux, al final se indica cuál es: reinicie el ordenador lo antes posible.
- Después de una actualización de LogBeamOS, se abre una ventana con las novedades y lo que se ha corregido. Si no la vio, se abre la próxima vez que entre en la sesión.
- N1MM+, Log4OM y GridTracker2 se actualizan solos.
- En la memoria USB no se pide contraseña; en LogBeamOS instalado, se pide la del usuario.
- Diez minutos después de entrar en la sesión, si hay actualizaciones, aparece un aviso. Mientras la sesión siga abierta, el aviso se repite una vez al día (nunca con una conexión de datos móviles).

## 6. El mismo entorno en el PC y en la memoria USB (LogBeamOS Mobility)

Quien tiene LogBeamOS instalado en el PC de casa y se lleva fuera la memoria USB de LogBeamOS (en portátil, en una activación, en el radioclub) tiene ahora en los dos el mismo entorno: los ajustes de los programas, los libros de guardia y los documentos.

Lo que se hace fuera llega al PC al volver, y lo que cambia en el PC pasa a la memoria antes de salir.

**Dónde funciona:** en el LogBeamOS instalado en el PC, con la memoria USB de LogBeamOS conectada. Si se arranca desde la memoria, no sincroniza y pide arrancar el LogBeamOS instalado en el PC.

**Cómo funciona:** la ventana muestra la lista de los programas, cada uno con lo que cambió desde la última sincronización: en el PC, en la memoria o en los dos dispositivos. Se marcan los programas que se quieren sincronizar (por ejemplo, N1MM+ sí y WSJT-X no), y la elección se recuerda para la próxima vez. Si el mismo archivo cambió en el PC y en la memoria, se elige cuál se queda, y el otro se guarda en una copia de seguridad.

**Los QSOs no se pierden:** en WSJT-X, JTDX, JS8Call, Fldigi, N1MM+, Log4OM, Not1MM, CQRLOG y KLog, los libros de guardia no se copian uno encima del otro: se unen. Los QSOs nuevos de cada dispositivo pasan al otro, y un QSO borrado en un dispositivo se borra también en el otro.

### Al sincronizar

- LogBeamOS Mobility solo reconoce memorias USB de LogBeamOS. Una memoria que nunca arrancó tiene que arrancar una vez antes, para crear la parte donde guarda los datos.
- En el LogBeamOS instalado, la partición de datos de la memoria no se abre sola al conectar la memoria: solo la abre LogBeamOS Mobility.
- Los programas tienen que estar cerrados en el PC, incluido LogBeam Uplink.
- Al pulsar *Continuar*, se pide la contraseña del usuario del PC; si los datos de la memoria están protegidos por contraseña, se pide también la de la memoria.
- En la columna *Ajustes y datos*, cada línea dice *Iguales*, *Cambió en el PC*, *Cambió en la memoria* o *Cambió en los dos dispositivos*. Marque los programas que quiere sincronizar y pulse *Sincronizar*.
- Durante la sincronización, la barra muestra el programa (por ejemplo, *2 de 5*), los MB ya copiados, el porcentaje y el tiempo que falta, aproximado.
- Cuando el mismo archivo cambió en los dos dispositivos, la línea aparece sin marcar: elija *Queda el del PC* o *Queda el de la memoria*.
- Antes de sustituir o borrar un archivo, se guarda una copia en `~/.local/share/logbeamos/mobility/backups`, en el dispositivo donde se sustituye o se borra el archivo. Se guardan las copias de las 5 últimas sincronizaciones.
- La primera sincronización empareja el PC y la memoria. Si la memoria nunca se sincronizó con el PC, o se sincronizó con otro PC, se pide confirmación.
- Los nombres de usuario del PC y de la memoria pueden ser distintos: las rutas de las carpetas se ajustan al copiar.
- En el PC, un enlace simbólico a una carpeta (por ejemplo, en otro disco) se sigue, y lo que hay en esa carpeta se sincroniza. Los demás enlaces simbólicos que apuntan fuera de la carpeta personal no se sincronizan: se quedan solo en el dispositivo donde están.
- Firefox y TQSL (que tiene el certificado y la clave de LoTW) aparecen sin marcar: márquelos si quiere llevarlos en la memoria.
- Al abrir la memoria, la ventana comprueba por sí sola qué tiene la memoria para actualizar y lo indica en una línea: *La memoria tiene actualizaciones: …* o *La memoria está actualizada*. Si la memoria tiene un LogBeamOS Update más antiguo que el PC, la ventana lo indica: pulse *Actualizar la memoria* antes de sincronizar. Elija qué actualizar: *LogBeamOS y programas de radio* (minutos) y, si quiere, también el *Sistema operativo* (en una memoria USB puede tardar más de una hora). La memoria se actualiza a través de la conexión a Internet del PC (el kernel y el arranque de la memoria no cambian). Solo funciona en una memoria ya sincronizada con el PC; no la retire hasta el final.
- Al final, la memoria se apaga: espere al mensaje *Puede retirar la memoria USB* antes de retirarla.

## 7. EchoLink (LogBeamLink)

**LogBeamLink** es el cliente EchoLink® de LogBeamOS: se conecta a estaciones, repetidores, enlaces y conferencias EchoLink por Internet, con el micrófono y el altavoz del ordenador.

1. Hace falta un indicativo validado en la red EchoLink, en [echolink.org](https://www.echolink.org).
2. Abra **LogBeamLink** desde la carpeta **Programas de Radioaficionado** o desde el menú, en el grupo *Radioaficionado*. En el primer arranque se abren los *Ajustes*: en la pestaña *Estación*, indique su indicativo personal (sin -L ni -R), su contraseña de EchoLink, su nombre y su ubicación. La contraseña va cifrada al directorio de EchoLink, nunca en claro.
3. En la pestaña *Conexión a Internet*, elija *Directa* si los puertos UDP 5198 y 5199 están abiertos en el router; si no, o con Starlink o internet móvil, elija *Proxy automático*.
4. Haga doble clic en una estación de la lista, o indique el número de nodo y pulse *Conectar*. Para hablar, use el botón *PTT* o la barra espaciadora.

- Tiene favoritos, alarmas cuando una estación entra, historial (con exportación a ADIF), agenda de redes, países por continente y en el mapa, grabación y reducción de ruido del sonido recibido.
- Forma parte de LogBeamOS y se actualiza con *Actualizar LogBeamOS*, como los demás programas de radio. El manual completo está en [logbeam.org/logbeamlink/manual](https://logbeam.org/logbeamlink/manual/?hl=es).
- **Qtel**, el cliente EchoLink de las versiones anteriores, pasa a ser un programa bajo demanda. Si nunca se ha usado (sin indicativo en los ajustes de Qtel), se elimina al actualizar a esta versión; el icono se queda y, al pulsarlo, se pregunta si quiere instalarlo.

> EchoLink® es una marca registrada de Synergenix Interactive, LLC. LogBeamLink no tiene relación con Synergenix ni está aprobado por ella.

## 8. Instalar junto a Windows

### Antes, en Windows

1. **Copie sus datos.**
2. **Ejecute "Preparar o Windows.cmd"** con el botón derecho → *Ejecutar como administrador*. Está en la raíz de la ISO: en Windows, haga doble clic en el archivo ISO para abrirla. Desactiva el inicio rápido y, si la unidad C: está cifrada, empieza a descifrarla; antes de instalar, espere a que el porcentaje cifrado llegue al 0 %. También se puede hacer a mano: *Antes de instalar*.

### Instalar

3. Arranque desde la memoria USB y abra *Instalar LogBeamOS*. En el tipo de instalación, elija instalar junto a Windows y arrastre el divisor para dar a LogBeamOS al menos 50 GB; el instalador no acepta menos.
4. Después, al encender el ordenador, aparece durante 10 segundos un menú con LogBeamOS y Windows. Se recuerda la última elección.

### Quitar LogBeamOS

5. En Windows, en una consola de administrador: `bcdedit /set {fwbootmgr} displayorder {bootmgr} /addfirst`. El ordenador pasa a arrancar directamente en Windows.
6. Administración de discos: elimine las particiones de LogBeamOS (las que están después de C: y no tienen letra; nunca la partición EFI ni la de recuperación). Después, botón derecho en C: → *Extender volumen*.
7. Opcional, para borrar también el arranque de LogBeamOS, en la misma consola:
   - `bcdedit /enum firmware` muestra las entradas de arranque; borre las que tienen `\EFI\ubuntu` en la ruta con `bcdedit /delete {identificador}`;
   - `mountvol S: /S` y `rmdir /S /Q S:\EFI\ubuntu`;
   - si existe `S:\EFI\Boot\fbx64.efi`, el instalador cambió el arranque de reserva del disco: `copy /Y S:\EFI\Microsoft\Boot\bootmgfw.efi S:\EFI\Boot\bootx64.efi` y `del S:\EFI\Boot\fbx64.efi S:\EFI\Boot\mmx64.efi`;
   - al final, `mountvol S: /D`.

## 9. Problemas frecuentes

**La memoria USB no arranca: "Unable to find a medium containing a live file system"**  
Retire la memoria USB, espere 5 segundos, vuelva a conectarla y arranque de nuevo.

**Windows pide formatear la memoria USB**  
Cancele siempre. Es la parte de la memoria USB donde se guardan sus datos de LogBeamOS, que Windows no sabe leer.

**Un programa se ha quedado colgado**  
Abra el Monitor del sistema (icono en la barra), pestaña *Procesos*, botón derecho en el programa → *Terminar*.

**El escritorio se ha caído ("modo de emergencia")**  
Pulse Ctrl+Alt+Esc para reiniciarlo, o cierre la sesión y vuelva a entrar.

**La radio no responde al CAT**  
En Radio y Equipo, compruebe el modelo y use la velocidad *Automática*; compruebe que el CAT está activado en el menú de la radio y cierre los programas que estén usando el puerto.

**N1MM+: "The given port name is invalid… not a serial port" o "Radio … is not responding"**  
El puerto COM elegido en N1MM+ no es el del cable de la radio. En Radio y Equipo, pulse *Configurar los programas…* y elija cómo usa N1MM+ la radio: el puerto correcto se escribe en N1MM+. El COM de cada cable aparece en Radio y Equipo ("en N1MM+ y Log4OM: COM…").

**LogBeam Uplink avisa "el puerto 2333 está ocupado por otro programa"**  
Normalmente es WaveLogGate, que también recibe QSOs en ese puerto. LogBeamOS pasa WaveLogGate al puerto 2335 al entrar en la sesión; si se volvió a poner en 2333, cámbielo en WaveLogGate: *Configuration* → *Advanced* → *UDP Port* 2335 → *Save*. Después cierre y abra LogBeam Uplink. Si algún programa enviaba QSOs a WaveLogGate, cambie también en él el puerto de destino a 2335.

**WaveLogGate: "HTTPS/WSS require a trusted certificate"**  
LogBeamOS pone por sí mismo el certificado de WaveLogGate en Firefox, sin contraseña, en cuanto WaveLogGate lo crea: no hace falta pulsar *Install Certificate*. Si el aviso continúa, cierre WaveLogGate y ábralo de nuevo.

**Sin sonido de la radio en WSJT-X o Direwolf**  
En Radio y Equipo → *Configurar los programas…*, elija el sonido de la radio.

**Direwolf se cierra enseguida**  
La ventana queda abierta con la explicación. La configuración está en el archivo `direwolf.conf` de su carpeta personal.

## 10. Informar de un problema

Cuando algo falle, un aviso hecho con estos tres pasos basta para entender lo que ocurrió.

1. **Anote lo que ocurrió:** qué estaba haciendo, qué esperaba y qué apareció. Si hay un mensaje de error, copie el texto o fotografíe la pantalla (tecla *ImprPant*).
2. **Cree el informe de diagnóstico** justo después del fallo, antes de reiniciar: en el menú, *Informe de diagnóstico*; o, en un terminal, `logbeamos-diagnostico`. Queda un archivo de texto en el escritorio. Si el ordenador se bloqueó y hubo que reiniciarlo, use `logbeamos-diagnostico --anterior`, que reúne también los errores del arranque anterior.
3. **Envíe el aviso** con el archivo adjunto: en [github.com/octaviofilipepereira/LogBeamOS](https://github.com/octaviofilipepereira/LogBeamOS/issues/new/choose), pestaña *Issues* (hace falta una cuenta de GitHub, gratuita).

> El informe no contiene contraseñas ni claves, y se retiran el nombre del usuario, el nombre del ordenador y las direcciones de red. Contiene las versiones, el modelo del ordenador, los dispositivos USB conectados, la configuración de la radio en cada programa y los avisos y errores del sistema. Puede leerlo antes de enviarlo.
