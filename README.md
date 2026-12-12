<p align="center"><img src="usr/share/logbeamos/manual/logbeam.png" width="96" alt="LogBeamOS"></p>

<h1 align="center">LogBeamOS</h1>

<p align="center">
  <a href="https://logbeam.org"><img alt="logbeam.org" src="https://img.shields.io/badge/site-logbeam.org-2f81f7"></a>
  <img alt="Ubuntu 24.04 LTS" src="https://img.shields.io/badge/based%20on-Ubuntu%2024.04%20LTS-e95420">
  <a href="https://www.gnu.org/licenses/gpl-3.0.html"><img alt="GPL v3 licence" src="https://img.shields.io/badge/licence-GPL%20v3-blue"></a>
</p>

<p align="center"><a href="#english">English</a> · <a href="#português">Português</a> · <a href="#español">Español</a> · <a href="#français">Français</a></p>

---

## English

**LogBeamOS, the Linux operating system for radio amateurs.**

LogBeamOS is an operating system for radio amateurs, based on Ubuntu 24.04 LTS. It starts from a USB drive, keeping your data, or installs alongside Windows, with the amateur radio programs already installed: native Linux programs and, through Wine, N1MM Logger+ and Log4OM.

Those programs belong to their authors and come from the usual places: the Ubuntu repositories, the authors' own releases and Flathub. **This repository contains only what was written for LogBeamOS**: LogBeamOS Update, below. LogBeam Uplink, which sends QSOs to [LogBeam](https://logbeam.org), has its own repository: [LogBeam-Uplink](https://github.com/octaviofilipepereira/LogBeam-Uplink).

### Download

The ISO image, its SHA-256 fingerprint and the instructions for writing the USB drive and installing alongside Windows are on the LogBeamOS page: **[logbeam.org/logbeamos](https://logbeam.org/logbeamos/?hl=en)**.

- Current version: **LogBeamOS 1.0.0-10**, of 12/12/2026
- SHA-256: `6e56401ee93b438b822709d7a90bd225e38ae2e6471188176ee1a9c83b9a9f38`
- What's new in each version: [logbeam.org/logbeamos/novidades](https://logbeam.org/logbeamos/novidades/?hl=en)
- To install on the disk: at least 50 GB free. The system takes about 16 GB once installed, because it already includes N1MM+ and Log4OM with everything they need to run on Linux; the rest is room for updates and for your logs. In the installer, drag the divider to give LogBeamOS at least 50 GB: it suggests less.

### LogBeamOS Update

| Tool | What it does |
|---|---|
| **Update LogBeamOS** | One window to update the amateur radio programs and the operating system. It shows the installed version, the available one and the download size, and updates only what is ticked, with the progress in MB, speed and time left. It covers the system packages, the programs published on GitHub (WSJT-X, JS8Call, wfview, SatDump, SDR++, Decodium, qdmr and others), Not1MM, and LogBeamOS Update itself. Ten minutes after login, a notice appears if there are updates. |
| **LogBeamOS Software Manager** | Searches for, installs and removes programs: the amateur radio programs first, in groups, each with its page (description, version, source, space), and all the other software in categories (apt and Flatpak). Some radio programs are installed on demand: their icon is there and asks to install them, and an "Install all" button installs them all at once, so that they are available even without an Internet connection. The menu's "Uninstall" on a radio program opens its page; the LogBeamOS tools cannot be removed. Windows programs (N1MM+, Log4OM, WIRES-X) are removed and installed again here too. Its "Software Sources" show where the system programs come from: sources can be added, switched off, switched on again and deleted. |
| **Radio and Equipment** | Detects radios, CAT cables, sound cards and SDR receivers. It shares the radio among the programs through Hamlib's `rigctld`, with automatic speed detection, and configures WSJT-X, JTDX, Decodium, Fldigi, Not1MM, Direwolf, N1MM+ and Log4OM to use it; N1MM+ and Log4OM either share the radio or have it to themselves, as the user chooses. It keeps WaveLogGate on a port of its own, with its certificate trusted by Firefox. |
| **LogBeamOS Mobility** | The same LogBeamOS at home and away: keeps the programs' settings, the logbooks and the documents the same on the LogBeamOS installed on the PC and on the LogBeamOS USB drive, and joins the QSOs. See [LogBeamOS Mobility](#logbeamos-mobility-the-same-logbeamos-at-home-and-away) below. |
| **LogBeamOS manual** | First steps, connecting the radio, which program for what, updating, installing alongside Windows and removing LogBeamOS. Its own window, in the language of the session. It can also be read here: [manual in English](docs/manual/manual-en.md), and on the website: [logbeam.org/logbeamos/manual](https://logbeam.org/logbeamos/manual/). |
| **Diagnostic report** | Gathers in one text file what is needed to report a problem: versions, computer, USB and serial devices, the radio settings of each program, and the warnings and errors of the system. No passwords or keys; the user name, the computer name and the network addresses are taken out. In the menu, or `logbeamos-diagnostic` in a terminal. |
| **Launchers** | N1MM Logger+ and Log4OM through Wine, using the radio the way the user chose; WIRES-X, installed from the Yaesu file, with the COM port of the radio; Direwolf with a configuration created if missing; Xastir connected to Direwolf. |

Every window is in Portuguese, English, Spanish and French.

LogBeamOS also takes **muffin**, the Cinnamon window manager, from its apt repository, with a one-line correction that keeps Cinnamon from crashing when N1MM+ or Log4OM is closed and opened again: see [fontes/muffin](fontes/muffin/).

It also takes **xdg-desktop-portal-gtk** from there, with a correction that opens the windows of Flatpak programs (open and save files, print) on the screen of the program, also with Chrome Remote Desktop installed: see [fontes/xdg-desktop-portal-gtk](fontes/xdg-desktop-portal-gtk/).

For WIRES-X alone, LogBeamOS brings two DLLs of Wine 11.0 with a correction each: `wininet.dll`, without which WIRES-X stayed OFFLINE under Wine, and `msgsm32.acm`, without which WIRES-X closed on the first voice frame of a radio in PDN mode. Both errors were found and reported by Bráulio Sousa, CT7APZ: see [fontes/wires-x](fontes/wires-x/).

### LogBeamOS Mobility: the same LogBeamOS at home and away

If you have LogBeamOS installed on your home PC and take the LogBeamOS USB drive away (operating portable, on an activation, at the radio club), you now have the same environment on both: the programs' settings, the logbooks and the documents.

What you do away reaches the PC when you return, and what changes on the PC goes to the drive before you leave.

**Where it works:** on the LogBeamOS installed on the PC, with the LogBeamOS USB drive connected. Started from the drive, it does not synchronise and asks you to start the LogBeamOS installed on the PC.

**How it works:** the window lists the programs, each with what changed since the last synchronisation: on the PC, on the drive or on both devices. You tick the programs to synchronise (for example, N1MM+ yes and WSJT-X no), and the choice is remembered for next time. If the same file changed on the PC and on the drive, you choose which one stays, and the other is kept in a backup.

**No QSO is lost:** in WSJT-X, JTDX, JS8Call, Fldigi, N1MM+, Log4OM, Not1MM, CQRLOG and KLog, the logbooks are not copied over each other: they are joined. The new QSOs of each device go to the other, and a QSO deleted on one device is deleted on the other too.

### Installing and updating

Together they are **LogBeamOS Update**, the part of LogBeamOS that arrives through **Update LogBeamOS**; its version is shown at the top of that window and in the "System Information" screen. They come with LogBeamOS. They are distributed by the LogBeamOS apt repository, at `https://logbeam.org/apt`, which also carries LogBeam Uplink. On LogBeamOS, they are updated by **Update LogBeamOS**, like any other program.

The repository index is signed. Key fingerprint:

```
A6D0 1419 9FF3 D8B0 4D6D  000A 9621 41CF 2D04 1E07
```

Since LogBeamOS Update 1.0.0-9, the base of the system also comes from the LogBeamOS server, at `https://logbeam.org/apt/base`: a copy of the origin repository, renewed every day and signed with a key of its own. It is shown in the "Software Sources" of the Software Manager as *LogBeamOS — system base*. Key fingerprint:

```
FFDC 8E2A E697 48E3 60F1  9413 5CC0 8324 056C 8685
```

To add the repository by hand on Ubuntu 24.04 or a distribution based on it:

```sh
sudo curl -fsSL -o /usr/share/keyrings/logbeamos.gpg https://logbeam.org/apt/logbeamos.gpg
printf 'Types: deb\nURIs: https://logbeam.org/apt/\nSuites: ./\nSigned-By: /usr/share/keyrings/logbeamos.gpg\n' \
  | sudo tee /etc/apt/sources.list.d/logbeamos.sources
sudo apt update
sudo apt install logbeamos-ferramentas
```

LogBeamOS Update was made for LogBeamOS. On another system, the parts that depend on the programs LogBeamOS installs (WSJT-X in `/opt/ham`, N1MM+ in Wine, and so on) will not work.


### Amateur radio programs in LogBeamOS

Each program belongs to its authors and keeps its own licence. LogBeamOS installs them unchanged.

Since LogBeamOS 1.0.0, qdmr, SatDump, Not1MM, Gqrx, GNU Radio, GridTracker2, Decodium, wfview and VoxDMR are installed on demand, by the LogBeamOS Software Manager, so that the image is smaller: their icons are there from the start.

| Program | What for | Licence | Official page |
|---|---|---|---|
| WSJT-X | FT8, FT4, WSPR and other weak-signal modes | GPL-3.0 | [wsjt.sourceforge.io](https://wsjt.sourceforge.io) |
| JTDX | FT8 and FT4 | GPL-3.0 | [www.jtdx.tech](https://www.jtdx.tech) |
| JS8Call | Keyboard messaging with weak signals | GPL-3.0 | [github.com/JS8Call-improved/JS8Call-improved](https://github.com/JS8Call-improved/JS8Call-improved) |
| Decodium | FT8, FT4 and FT2 | GPL-3.0 | [www.ft2.it](https://www.ft2.it) |
| Fldigi, Flmsg, Flamp, Flarq | Digital modes and messages | GPL-3.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| FreeDV | Digital voice | LGPL-2.1 | [freedv.org](https://freedv.org) |
| QSSTV | SSTV | GPL-3.0 | [www.qsl.net/on4qz](https://www.qsl.net/on4qz/) |
| N1MM Logger+ | Contest logging (through Wine) | Free of charge, not open source | [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com) |
| Log4OM 2 | Logbook (through Wine) | Free of charge, not open source | [www.log4om.com](https://www.log4om.com) |
| Not1MM | Contest logging | GPL-3.0 | [github.com/mbridak/not1mm](https://github.com/mbridak/not1mm) |
| Tlf | Contest logging in the terminal | GPL-2.0 | [tlf.github.io](https://tlf.github.io) |
| CQRLOG | Logbook | GPL-2.0 | [www.cqrlog.com](https://www.cqrlog.com) |
| KLog | Logbook | GPL-3.0 | [github.com/ea4k/klog](https://github.com/ea4k/klog) |
| GridTracker2 | Map of the stations heard | BSD-3-Clause | [gridtracker.org](https://gridtracker.org) |
| WaveLogGate | Sends the QSOs and the radio frequency to Wavelog | MIT | [github.com/wavelog/WaveLogGate](https://github.com/wavelog/WaveLogGate) |
| LogBeam Uplink | Sends the QSOs to LogBeam | GPL-3.0 | [logbeam.org/uplink](https://logbeam.org/uplink/) |
| Hamlib | Radio control (CAT) | LGPL-2.1 / GPL-2.0 | [hamlib.github.io](https://hamlib.github.io) |
| flrig | Radio control | GPL-2.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| wfview | Control of Icom and Kenwood radios | GPL-3.0 | [wfview.org](https://wfview.org) |
| Gqrx | SDR receiver | GPL-3.0 | [www.gqrx.dk](https://www.gqrx.dk) |
| SDR++ | SDR receiver | GPL-3.0 | [www.sdrpp.org](https://www.sdrpp.org) |
| SatDump | Satellite reception | GPL-3.0 | [github.com/SatDump/SatDump](https://github.com/SatDump/SatDump) |
| GNU Radio | Signal processing | GPL-3.0 | [www.gnuradio.org](https://www.gnuradio.org) |
| 4ham Spectrum Analysis | Spectrum analysis | AGPL-3.0 | [github.com/octaviofilipepereira/4ham-spectrum-analysis](https://github.com/octaviofilipepereira/4ham-spectrum-analysis) |
| Direwolf | APRS and packet modem | GPL-2.0 | [github.com/wb2osz/direwolf](https://github.com/wb2osz/direwolf) |
| Xastir | APRS map | GPL-2.0 | [github.com/Xastir/Xastir](https://github.com/Xastir/Xastir) |
| Pat | Winlink e-mail over radio | MIT | [getpat.io](https://getpat.io) |
| Gpredict | Satellite tracking | GPL-2.0 | [oz9aec.dk/gpredict](https://oz9aec.dk/gpredict/) |
| qdmr | Programming DMR radios | GPL-3.0 | [dm3mat.de/software/qdmr](https://dm3mat.de/software/qdmr/) |
| Qtel | EchoLink | GPL-2.0 | [www.svxlink.org](https://www.svxlink.org) |
| xnec2c | Antenna modelling | GPL-3.0 | [www.xnec2c.org](https://www.xnec2c.org) |

### Programs that are not open source

LogBeamOS includes two programs that are free of charge but are not open source. They belong to their authors and are included unchanged:

- **N1MM Logger+**: [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com)
- **Log4OM 2**: [www.log4om.com](https://www.log4om.com)

**VoxDMR** (DMR on BrandMeister without a radio) is not in the image: Update LogBeamOS installs it only if you ask for it. It is free of charge and does not publish a licence: [voxdmr.com](https://www.voxdmr.com).

### Contributing and security

To report a problem: **Issues → New issue → Problem report**, with the diagnostic report attached ([how to report a problem](https://logbeam.org/logbeamos/relatar/?hl=en)). Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Security flaws are reported privately: see [SECURITY.md](SECURITY.md).

### Licence

LogBeamOS Update is free software, distributed under the [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html). The full text is in the [LICENSE](LICENSE) file.

### Disclaimer

- LogBeamOS Update is distributed without any warranty, under the GPL v3 (sections 15 and 16). The author is not liable for any damage or loss arising from its use, whether in the official release or in a modified version.
- Whoever modifies and distributes a version is solely responsible for it.
- Official releases are only those distributed by the repository at `https://logbeam.org/apt`, signed with the key above.

### Author

Octávio Filipe Pereira Gonçalves, CT7BFV · [logbeam.org](https://logbeam.org)

### Contributors and testers

- CR7BQY
- CT7APZ

---

## Português

**LogBeamOS, o sistema operativo Linux para radioamadores.**

O LogBeamOS é um sistema operativo para radioamadores, baseado no Ubuntu 24.04 LTS. Arranca de uma pen, guardando os dados, ou instala-se ao lado do Windows, já com os programas de radioamador instalados: programas nativos de Linux e, através do Wine, o N1MM Logger+ e o Log4OM.

Esses programas são dos respectivos autores e vêm dos sítios habituais: os repositórios do Ubuntu, as publicações dos próprios autores e o Flathub. **Este repositório tem só o que foi escrito para o LogBeamOS**: o LogBeamOS Update, abaixo. O LogBeam Uplink, que envia os QSOs para o [LogBeam](https://logbeam.org), tem repositório próprio: [LogBeam-Uplink](https://github.com/octaviofilipepereira/LogBeam-Uplink).

### Descarregar

A imagem ISO, a impressão digital SHA-256 e as instruções para gravar a pen e instalar ao lado do Windows estão na página do LogBeamOS: **[logbeam.org/logbeamos](https://logbeam.org/logbeamos/)**.

- Versão actual: **LogBeamOS 1.0.0-10**, de 12/12/2026
- SHA-256: `6e56401ee93b438b822709d7a90bd225e38ae2e6471188176ee1a9c83b9a9f38`
- Novidades de cada versão: [logbeam.org/logbeamos/novidades](https://logbeam.org/logbeamos/novidades/)
- Para instalar no disco: pelo menos 50 GB livres. O sistema ocupa cerca de 16 GB depois de instalado, porque já traz o N1MM+ e o Log4OM com tudo o que precisam para correr no Linux; o resto é o espaço para as actualizações e para os seus registos. No instalador, arraste a divisória para dar ao LogBeamOS pelo menos 50 GB: ele propõe menos.

### Capturas de ecrã

Carregue numa imagem para a ver em tamanho real.

<table>
<tr><td width="50%"><a href="docs/capturas/pt/01-ambiente.jpg"><img src="docs/capturas/pt/01-ambiente-p.jpg" alt="Ambiente de trabalho"></a><br>Ambiente de trabalho</td><td width="50%"><a href="docs/capturas/pt/02-n1mm.jpg"><img src="docs/capturas/pt/02-n1mm-p.jpg" alt="N1MM Logger+ (através do Wine)"></a><br>N1MM Logger+ (através do Wine)</td></tr>
<tr><td width="50%"><a href="docs/capturas/pt/09-log4om.jpg"><img src="docs/capturas/pt/09-log4om-p.jpg" alt="Log4OM 2 (através do Wine)"></a><br>Log4OM 2 (através do Wine)</td><td width="50%"><a href="docs/capturas/pt/10-not1mm.jpg"><img src="docs/capturas/pt/10-not1mm-p.jpg" alt="Not1MM (concursos, nativo de Linux)"></a><br>Not1MM (concursos, nativo de Linux)</td></tr>
<tr><td width="50%"><a href="docs/capturas/pt/03-nativos.jpg"><img src="docs/capturas/pt/03-nativos-p.jpg" alt="WSJT-X, Fldigi e JS8Call"></a><br>WSJT-X, Fldigi e JS8Call</td><td width="50%"><a href="docs/capturas/pt/04-echolink-dmr.jpg"><img src="docs/capturas/pt/04-echolink-dmr-p.jpg" alt="EchoLink (Qtel) e DMR (qdmr)"></a><br>EchoLink (Qtel) e DMR (qdmr)</td></tr>
<tr><td width="50%"><a href="docs/capturas/pt/05-sdr-satelites.jpg"><img src="docs/capturas/pt/05-sdr-satelites-p.jpg" alt="SDR++, SatDump e Gpredict"></a><br>SDR++, SatDump e Gpredict</td><td width="50%"><a href="docs/capturas/pt/06-equipamento.jpg"><img src="docs/capturas/pt/06-equipamento-p.jpg" alt="Rádio e Equipamento (Yaesu FT-991A)"></a><br>Rádio e Equipamento (Yaesu FT-991A)</td></tr>
<tr><td width="50%"><a href="docs/capturas/pt/07-actualizar.jpg"><img src="docs/capturas/pt/07-actualizar-p.jpg" alt="Actualizar LogBeamOS"></a><br>Actualizar LogBeamOS</td><td width="50%"><a href="docs/capturas/pt/08-instalador.jpg"><img src="docs/capturas/pt/08-instalador-p.jpg" alt="Instalar ao lado do Windows"></a><br>Instalar ao lado do Windows</td></tr>
</table>

### LogBeamOS Update

| Ferramenta | O que faz |
|---|---|
| **Actualizar LogBeamOS** | Uma janela para actualizar os programas de radioamador e o sistema operativo. Mostra a versão instalada, a disponível e o tamanho a descarregar, e actualiza só o que estiver marcado, com o progresso em MB, a velocidade e o tempo que falta. Abrange os pacotes do sistema, os programas publicados no GitHub (WSJT-X, JS8Call, wfview, SatDump, SDR++, Decodium, qdmr e outros), o Not1MM e o próprio LogBeamOS Update. Dez minutos depois de entrar na sessão, aparece um aviso se houver actualizações. |
| **Gestor de Programas LogBeamOS** | Procura, instala e remove programas: primeiro os programas de radioamador, por grupos, cada um com a sua página (descrição, versão, origem, espaço), e todo o outro software por categorias (apt e Flatpak). Alguns programas de rádio instalam-se quando se pedem: o ícone está lá e pergunta se é para instalar, e o botão «Instalar tudo» instala-os de uma só vez, para ficarem disponíveis mesmo sem ligação à Internet. O «Desinstalar» do menu num programa de rádio abre a página dele; as ferramentas do LogBeamOS não se removem. Os programas do Windows (N1MM+, Log4OM, WIRES-X) também se removem e voltam a instalar aqui. As «Fontes de Software» mostram de onde vêm os programas do sistema: as fontes podem ser juntadas, desligadas, ligadas de novo e apagadas. |
| **Rádio e Equipamento** | Detecta rádios, cabos de CAT, placas de som e receptores SDR. Partilha o rádio entre os programas através do `rigctld` do Hamlib, com detecção automática da velocidade, e configura o WSJT-X, o JTDX, o Decodium, o Fldigi, o Not1MM, o Direwolf, o N1MM+ e o Log4OM para o usarem; o N1MM+ e o Log4OM partilham o rádio ou ficam com ele só para si, como o utilizador escolher. Mantém o WaveLogGate numa porta própria, com o certificado aceite pelo Firefox. |
| **LogBeamOS Mobility** | O mesmo LogBeamOS em casa e fora de casa: mantém iguais as definições dos programas, os logbooks e os documentos do LogBeamOS instalado no PC e da pen do LogBeamOS, e junta os QSOs. Ver [LogBeamOS Mobility](#logbeamos-mobility-o-mesmo-logbeamos-em-casa-e-fora-de-casa), abaixo. |
| **Manual do LogBeamOS** | Primeiros passos, ligar o rádio, que programa para quê, actualizar, instalar ao lado do Windows e retirar o LogBeamOS. Em janela própria, na língua da sessão. Também se pode ler aqui: [manual em português](docs/manual/manual-pt.md), e no site: [logbeam.org/logbeamos/manual](https://logbeam.org/logbeamos/manual/). |
| **Relatório de diagnóstico** | Junta num ficheiro de texto o que é preciso para relatar um problema: versões, computador, aparelhos USB e série, a configuração do rádio em cada programa, e os avisos e erros do sistema. Sem passwords nem chaves; o nome do utilizador, o do computador e os endereços de rede são retirados. No menu, ou `logbeamos-diagnostico` num terminal. |
| **Lançadores** | O N1MM Logger+ e o Log4OM através do Wine, a usar o rádio como o utilizador escolheu; o WIRES-X, instalado a partir do ficheiro da Yaesu, com a porta COM do rádio; o Direwolf, com uma configuração criada se faltar; o Xastir, ligado ao Direwolf. |

Todas as janelas estão em português, inglês, espanhol e francês.

O LogBeamOS vai também buscar o **muffin**, o gestor de janelas do Cinnamon, ao seu repositório apt, com uma correcção de uma linha que impede o Cinnamon de ir abaixo ao fechar e voltar a abrir o N1MM+ ou o Log4OM: ver [fontes/muffin](fontes/muffin/).

Vai também buscar ali o **xdg-desktop-portal-gtk**, com uma correcção que abre as janelas dos programas Flatpak (abrir e guardar ficheiros, imprimir) no ecrã do programa, também com o Chrome Remote Desktop instalado: ver [fontes/xdg-desktop-portal-gtk](fontes/xdg-desktop-portal-gtk/).

Só para o WIRES-X, o LogBeamOS traz duas DLLs do Wine 11.0, cada uma com uma correcção: a `wininet.dll`, sem a qual o WIRES-X ficava OFFLINE no Wine, e a `msgsm32.acm`, sem a qual o WIRES-X fechava na primeira trama de voz de um rádio em modo PDN. Os dois erros foram descobertos e relatados por Bráulio Sousa, CT7APZ: ver [fontes/wires-x](fontes/wires-x/).

### LogBeamOS Mobility: o mesmo LogBeamOS em casa e fora de casa

Quem tem o LogBeamOS instalado no PC de casa e leva a pen do LogBeamOS para fora (em portátil, numa activação, no radioclube) passa a ter nos dois o mesmo ambiente: as definições dos programas, os logbooks e os documentos.

O que se faz fora chega ao PC no regresso, e o que muda no PC vai para a pen antes de sair.

**Onde funciona:** no LogBeamOS instalado no PC, com a pen do LogBeamOS ligada. Se se arrancar pela pen, não sincroniza e pede para arrancar o LogBeamOS instalado no PC.

**Como funciona:** a janela mostra a lista dos programas, cada um com o que mudou desde a última sincronização: no PC, na pen ou nos dois dispositivos. Marcam-se os programas a sincronizar (por exemplo, o N1MM+ sim e o WSJT-X não), e a escolha fica guardada para a vez seguinte. Se o mesmo ficheiro mudou no PC e na pen, escolhe-se qual fica, e o outro é guardado numa cópia de segurança.

**Os QSOs não se perdem:** no WSJT-X, JTDX, JS8Call, Fldigi, N1MM+, Log4OM, Not1MM, CQRLOG e KLog, os logbooks não são copiados um por cima do outro, juntam-se. Os QSOs novos de cada dispositivo passam para o outro, e um QSO apagado num dispositivo é apagado também no outro.

### Instalar e actualizar

Em conjunto são o **LogBeamOS Update**, a parte do LogBeamOS que chega pelo **Actualizar LogBeamOS**; a sua versão aparece no topo dessa janela e no ecrã «Informações do sistema». Vêm com o LogBeamOS. São distribuídas pelo repositório apt do LogBeamOS, em `https://logbeam.org/apt`, que traz também o LogBeam Uplink. No LogBeamOS, actualizam-se pelo **Actualizar LogBeamOS**, como qualquer outro programa.

O índice do repositório é assinado. Impressão digital da chave:

```
A6D0 1419 9FF3 D8B0 4D6D  000A 9621 41CF 2D04 1E07
```

Desde o LogBeamOS Update 1.0.0-9, a base do sistema também vem do servidor do LogBeamOS, em `https://logbeam.org/apt/base`: uma cópia do repositório de origem, renovada todos os dias e assinada com chave própria. Aparece nas «Fontes de Software» do Gestor de Programas como *LogBeamOS — base do sistema*. Impressão digital da chave:

```
FFDC 8E2A E697 48E3 60F1  9413 5CC0 8324 056C 8685
```

Para juntar o repositório à mão no Ubuntu 24.04 ou numa distribuição baseada nele:

```sh
sudo curl -fsSL -o /usr/share/keyrings/logbeamos.gpg https://logbeam.org/apt/logbeamos.gpg
printf 'Types: deb\nURIs: https://logbeam.org/apt/\nSuites: ./\nSigned-By: /usr/share/keyrings/logbeamos.gpg\n' \
  | sudo tee /etc/apt/sources.list.d/logbeamos.sources
sudo apt update
sudo apt install logbeamos-ferramentas
```

O LogBeamOS Update foi feito para o LogBeamOS. Noutro sistema, as partes que dependem dos programas que o LogBeamOS instala (o WSJT-X em `/opt/ham`, o N1MM+ no Wine, etc.) não funcionam.


### Programas de radioamador do LogBeamOS

Cada programa é dos respectivos autores e mantém a sua própria licença. O LogBeamOS instala-os sem alterações.

Desde o LogBeamOS 1.0.0, o qdmr, o SatDump, o Not1MM, o Gqrx, o GNU Radio, o GridTracker2, o Decodium, o wfview e o VoxDMR instalam-se quando se pedem, pelo Gestor de Programas LogBeamOS, para a imagem ser mais pequena: os ícones estão lá desde o início.

| Programa | Para quê | Licença | Página oficial |
|---|---|---|---|
| WSJT-X | FT8, FT4, WSPR e outros modos de sinal fraco | GPL-3.0 | [wsjt.sourceforge.io](https://wsjt.sourceforge.io) |
| JTDX | FT8 e FT4 | GPL-3.0 | [www.jtdx.tech](https://www.jtdx.tech) |
| JS8Call | Mensagens por teclado em sinal fraco | GPL-3.0 | [github.com/JS8Call-improved/JS8Call-improved](https://github.com/JS8Call-improved/JS8Call-improved) |
| Decodium | FT8, FT4 e FT2 | GPL-3.0 | [www.ft2.it](https://www.ft2.it) |
| Fldigi, Flmsg, Flamp, Flarq | Modos digitais e mensagens | GPL-3.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| FreeDV | Voz digital | LGPL-2.1 | [freedv.org](https://freedv.org) |
| QSSTV | SSTV | GPL-3.0 | [www.qsl.net/on4qz](https://www.qsl.net/on4qz/) |
| N1MM Logger+ | Registo de concursos (através do Wine) | Gratuito, de código fechado | [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com) |
| Log4OM 2 | Registo de contactos (através do Wine) | Gratuito, de código fechado | [www.log4om.com](https://www.log4om.com) |
| Not1MM | Registo de concursos | GPL-3.0 | [github.com/mbridak/not1mm](https://github.com/mbridak/not1mm) |
| Tlf | Registo de concursos no terminal | GPL-2.0 | [tlf.github.io](https://tlf.github.io) |
| CQRLOG | Registo de contactos | GPL-2.0 | [www.cqrlog.com](https://www.cqrlog.com) |
| KLog | Registo de contactos | GPL-3.0 | [github.com/ea4k/klog](https://github.com/ea4k/klog) |
| GridTracker2 | Mapa das estações ouvidas | BSD-3-Clause | [gridtracker.org](https://gridtracker.org) |
| WaveLogGate | Envia os QSOs e a frequência do rádio para o Wavelog | MIT | [github.com/wavelog/WaveLogGate](https://github.com/wavelog/WaveLogGate) |
| LogBeam Uplink | Envia os QSOs para o LogBeam | GPL-3.0 | [logbeam.org/uplink](https://logbeam.org/uplink/) |
| Hamlib | Controlo do rádio (CAT) | LGPL-2.1 / GPL-2.0 | [hamlib.github.io](https://hamlib.github.io) |
| flrig | Controlo do rádio | GPL-2.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| wfview | Controlo de rádios Icom e Kenwood | GPL-3.0 | [wfview.org](https://wfview.org) |
| Gqrx | Receptor SDR | GPL-3.0 | [www.gqrx.dk](https://www.gqrx.dk) |
| SDR++ | Receptor SDR | GPL-3.0 | [www.sdrpp.org](https://www.sdrpp.org) |
| SatDump | Recepção de satélites | GPL-3.0 | [github.com/SatDump/SatDump](https://github.com/SatDump/SatDump) |
| GNU Radio | Processamento de sinal | GPL-3.0 | [www.gnuradio.org](https://www.gnuradio.org) |
| 4ham Spectrum Analysis | Análise de espectro | AGPL-3.0 | [github.com/octaviofilipepereira/4ham-spectrum-analysis](https://github.com/octaviofilipepereira/4ham-spectrum-analysis) |
| Direwolf | Modem de APRS e packet | GPL-2.0 | [github.com/wb2osz/direwolf](https://github.com/wb2osz/direwolf) |
| Xastir | Mapa de APRS | GPL-2.0 | [github.com/Xastir/Xastir](https://github.com/Xastir/Xastir) |
| Pat | Correio Winlink por rádio | MIT | [getpat.io](https://getpat.io) |
| Gpredict | Seguimento de satélites | GPL-2.0 | [oz9aec.dk/gpredict](https://oz9aec.dk/gpredict/) |
| qdmr | Programação de rádios DMR | GPL-3.0 | [dm3mat.de/software/qdmr](https://dm3mat.de/software/qdmr/) |
| Qtel | EchoLink | GPL-2.0 | [www.svxlink.org](https://www.svxlink.org) |
| xnec2c | Modelação de antenas | GPL-3.0 | [www.xnec2c.org](https://www.xnec2c.org) |

### Programas que não são de código aberto

O LogBeamOS inclui dois programas que são gratuitos, mas não são de código aberto. São dos respectivos autores e vêm sem alterações:

- **N1MM Logger+**: [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com)
- **Log4OM 2**: [www.log4om.com](https://www.log4om.com)

O **VoxDMR** (DMR do BrandMeister sem rádio) não vem na imagem: o Actualizar LogBeamOS só o instala se o utilizador o pedir. É gratuito e não publica licença: [voxdmr.com](https://www.voxdmr.com).

### Contribuir e segurança

Para relatar um problema: **Issues → New issue → Problem report**, com o relatório de diagnóstico em anexo ([como relatar um problema](https://logbeam.org/logbeamos/relatar/)). As contribuições são bem-vindas: ver o [CONTRIBUTING.md](CONTRIBUTING.md). As falhas de segurança comunicam-se em privado: ver o [SECURITY.md](SECURITY.md).

### Licença

O LogBeamOS Update é software livre, distribuído com a [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html). O texto completo está no ficheiro [LICENSE](LICENSE).

### Exclusão de responsabilidade

- O LogBeamOS Update é distribuído sem qualquer garantia, nos termos da GPL v3 (secções 15 e 16). O autor não é responsável por danos ou perdas resultantes do seu uso, seja na versão oficial, seja numa versão modificada.
- Quem modificar e distribuir uma versão é o único responsável por ela.
- As versões oficiais são só as distribuídas pelo repositório em `https://logbeam.org/apt`, assinadas com a chave acima.

### Autor

Octávio Filipe Pereira Gonçalves, CT7BFV · [logbeam.org](https://logbeam.org)

### Colaboradores e testers

- CR7BQY
- CT7APZ

---

## Español

**LogBeamOS, el sistema operativo Linux para radioaficionados.**

LogBeamOS es un sistema operativo para radioaficionados basado en Ubuntu 24.04 LTS. Arranca desde una memoria USB, guardando los datos, o se instala junto a Windows, con los programas de radioaficionado ya instalados: programas nativos de Linux y, a través de Wine, N1MM Logger+ y Log4OM.

Esos programas son de sus autores y vienen de los sitios habituales: los repositorios de Ubuntu, las publicaciones de los propios autores y Flathub. **Este repositorio contiene solo lo que se escribió para LogBeamOS**: LogBeamOS Update, más abajo. LogBeam Uplink, que envía los QSO a [LogBeam](https://logbeam.org), tiene su propio repositorio: [LogBeam-Uplink](https://github.com/octaviofilipepereira/LogBeam-Uplink).

### Descargar

La imagen ISO, su huella digital SHA-256 y las instrucciones para grabar la memoria USB e instalar junto a Windows están en la página de LogBeamOS: **[logbeam.org/logbeamos](https://logbeam.org/logbeamos/?hl=es)**.

- Versión actual: **LogBeamOS 1.0.0-10**, del 12/12/2026
- SHA-256: `6e56401ee93b438b822709d7a90bd225e38ae2e6471188176ee1a9c83b9a9f38`
- Novedades de cada versión: [logbeam.org/logbeamos/novidades](https://logbeam.org/logbeamos/novidades/?hl=es)
- Para instalar en el disco: al menos 50 GB libres. El sistema ocupa unos 16 GB una vez instalado, porque ya incluye N1MM+ y Log4OM con todo lo que necesitan para funcionar en Linux; el resto es el espacio para las actualizaciones y para sus registros. En el instalador, arrastre el divisor para dar a LogBeamOS al menos 50 GB: propone menos.

### LogBeamOS Update

| Herramienta | Qué hace |
|---|---|
| **Actualizar LogBeamOS** | Una ventana para actualizar los programas de radioaficionado y el sistema operativo. Muestra la versión instalada, la disponible y el tamaño a descargar, y actualiza solo lo que esté marcado, con el progreso en MB, la velocidad y el tiempo restante. Abarca los paquetes del sistema, los programas publicados en GitHub (WSJT-X, JS8Call, wfview, SatDump, SDR++, Decodium, qdmr y otros), Not1MM y el propio LogBeamOS Update. Diez minutos después de iniciar la sesión, aparece un aviso si hay actualizaciones. |
| **Gestor de Programas LogBeamOS** | Busca, instala y elimina programas: primero los programas de radioaficionado, por grupos, cada uno con su página (descripción, versión, origen, espacio), y todo el demás software por categorías (apt y Flatpak). Algunos programas de radio se instalan cuando se piden: el icono está ahí y pregunta si instalarlo, y el botón «Instalar todo» los instala de una sola vez, para que estén disponibles incluso sin conexión a Internet. «Desinstalar» del menú en un programa de radio abre su página; las herramientas de LogBeamOS no se eliminan. Los programas de Windows (N1MM+, Log4OM, WIRES-X) también se eliminan y se vuelven a instalar aquí. Sus «Fuentes de Software» muestran de dónde vienen los programas del sistema: las fuentes se pueden añadir, desactivar, volver a activar y eliminar. |
| **Radio y Equipo** | Detecta radios, cables CAT, tarjetas de sonido y receptores SDR. Comparte la radio entre los programas a través de `rigctld` de Hamlib, con detección automática de la velocidad, y configura WSJT-X, JTDX, Decodium, Fldigi, Not1MM, Direwolf, N1MM+ y Log4OM para que la usen; N1MM+ y Log4OM comparten la radio o la usan solos, como elija el usuario. Mantiene WaveLogGate en un puerto propio, con su certificado aceptado por Firefox. |
| **LogBeamOS Mobility** | El mismo LogBeamOS en casa y fuera de casa: mantiene iguales los ajustes de los programas, los libros de guardia y los documentos del LogBeamOS instalado en el PC y de la memoria USB de LogBeamOS, y une los QSOs. Ver [LogBeamOS Mobility](#logbeamos-mobility-el-mismo-logbeamos-en-casa-y-fuera-de-casa), más abajo. |
| **Manual de LogBeamOS** | Primeros pasos, conectar la radio, qué programa para qué, actualizar, instalar junto a Windows y quitar LogBeamOS. En su propia ventana, en el idioma de la sesión. También se puede leer aquí: [manual en español](docs/manual/manual-es.md), y en el sitio web: [logbeam.org/logbeamos/manual](https://logbeam.org/logbeamos/manual/). |
| **Informe de diagnóstico** | Reúne en un archivo de texto lo necesario para informar de un problema: versiones, ordenador, dispositivos USB y serie, la configuración de la radio en cada programa, y los avisos y errores del sistema. Sin contraseñas ni claves; se eliminan el nombre del usuario, el del ordenador y las direcciones de red. En el menú, o `logbeamos-diagnostico` en un terminal. |
| **Lanzadores** | N1MM Logger+ y Log4OM a través de Wine, usando la radio como eligió el usuario; WIRES-X, instalado a partir del archivo de Yaesu, con el puerto COM de la radio; Direwolf, con una configuración creada si falta; Xastir, conectado a Direwolf. |

Todas las ventanas están en portugués, inglés, español y francés.

LogBeamOS toma además **muffin**, el gestor de ventanas de Cinnamon, de su repositorio apt, con una corrección de una línea que impide que Cinnamon se caiga al cerrar y volver a abrir N1MM+ o Log4OM: ver [fontes/muffin](fontes/muffin/).

También toma de allí **xdg-desktop-portal-gtk**, con una corrección que abre las ventanas de los programas Flatpak (abrir y guardar archivos, imprimir) en la pantalla del programa, también con Chrome Remote Desktop instalado: ver [fontes/xdg-desktop-portal-gtk](fontes/xdg-desktop-portal-gtk/).

Solo para WIRES-X, LogBeamOS trae dos DLL de Wine 11.0, cada una con una corrección: la `wininet.dll`, sin la cual WIRES-X se quedaba OFFLINE en Wine, y la `msgsm32.acm`, sin la cual WIRES-X se cerraba con la primera trama de voz de una radio en modo PDN. Los dos errores los descubrió y comunicó Bráulio Sousa, CT7APZ: ver [fontes/wires-x](fontes/wires-x/).

### LogBeamOS Mobility: el mismo LogBeamOS en casa y fuera de casa

Quien tiene LogBeamOS instalado en el PC de casa y se lleva fuera la memoria USB de LogBeamOS (en portátil, en una activación, en el radioclub) tiene ahora en los dos el mismo entorno: los ajustes de los programas, los libros de guardia y los documentos.

Lo que se hace fuera llega al PC al volver, y lo que cambia en el PC pasa a la memoria antes de salir.

**Dónde funciona:** en el LogBeamOS instalado en el PC, con la memoria USB de LogBeamOS conectada. Si se arranca desde la memoria, no sincroniza y pide arrancar el LogBeamOS instalado en el PC.

**Cómo funciona:** la ventana muestra la lista de los programas, cada uno con lo que cambió desde la última sincronización: en el PC, en la memoria o en los dos dispositivos. Se marcan los programas que se quieren sincronizar (por ejemplo, N1MM+ sí y WSJT-X no), y la elección se recuerda para la próxima vez. Si el mismo archivo cambió en el PC y en la memoria, se elige cuál se queda, y el otro se guarda en una copia de seguridad.

**Los QSOs no se pierden:** en WSJT-X, JTDX, JS8Call, Fldigi, N1MM+, Log4OM, Not1MM, CQRLOG y KLog, los libros de guardia no se copian uno encima del otro: se unen. Los QSOs nuevos de cada dispositivo pasan al otro, y un QSO borrado en un dispositivo se borra también en el otro.

### Instalar y actualizar

En conjunto son **LogBeamOS Update**, la parte de LogBeamOS que llega con **Actualizar LogBeamOS**; su versión aparece en la parte superior de esa ventana y en la pantalla «Información del sistema». Vienen con LogBeamOS. Se distribuyen desde el repositorio apt de LogBeamOS, en `https://logbeam.org/apt`, que también trae LogBeam Uplink. En LogBeamOS se actualizan con **Actualizar LogBeamOS**, como cualquier otro programa.

El índice del repositorio está firmado. Huella de la clave:

```
A6D0 1419 9FF3 D8B0 4D6D  000A 9621 41CF 2D04 1E07
```

Desde LogBeamOS Update 1.0.0-9, la base del sistema también viene del servidor de LogBeamOS, en `https://logbeam.org/apt/base`: una copia del repositorio de origen, renovada cada día y firmada con clave propia. Aparece en las «Fuentes de Software» del Gestor de Programas como *LogBeamOS — base del sistema*. Huella de la clave:

```
FFDC 8E2A E697 48E3 60F1  9413 5CC0 8324 056C 8685
```

Para añadir el repositorio a mano en Ubuntu 24.04 o en una distribución basada en él:

```sh
sudo curl -fsSL -o /usr/share/keyrings/logbeamos.gpg https://logbeam.org/apt/logbeamos.gpg
printf 'Types: deb\nURIs: https://logbeam.org/apt/\nSuites: ./\nSigned-By: /usr/share/keyrings/logbeamos.gpg\n' \
  | sudo tee /etc/apt/sources.list.d/logbeamos.sources
sudo apt update
sudo apt install logbeamos-ferramentas
```

LogBeamOS Update se hizo para LogBeamOS. En otro sistema, las partes que dependen de los programas que instala LogBeamOS (WSJT-X en `/opt/ham`, N1MM+ en Wine, etc.) no funcionan.


### Programas de radioaficionado de LogBeamOS

Cada programa es de sus autores y mantiene su propia licencia. LogBeamOS los instala sin cambios.

Desde LogBeamOS 1.0.0, qdmr, SatDump, Not1MM, Gqrx, GNU Radio, GridTracker2, Decodium, wfview y VoxDMR se instalan cuando se piden, con el Gestor de Programas LogBeamOS, para que la imagen sea más pequeña: sus iconos están ahí desde el principio.

| Programa | Para qué | Licencia | Página oficial |
|---|---|---|---|
| WSJT-X | FT8, FT4, WSPR y otros modos de señal débil | GPL-3.0 | [wsjt.sourceforge.io](https://wsjt.sourceforge.io) |
| JTDX | FT8 y FT4 | GPL-3.0 | [www.jtdx.tech](https://www.jtdx.tech) |
| JS8Call | Mensajes por teclado con señal débil | GPL-3.0 | [github.com/JS8Call-improved/JS8Call-improved](https://github.com/JS8Call-improved/JS8Call-improved) |
| Decodium | FT8, FT4 y FT2 | GPL-3.0 | [www.ft2.it](https://www.ft2.it) |
| Fldigi, Flmsg, Flamp, Flarq | Modos digitales y mensajes | GPL-3.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| FreeDV | Voz digital | LGPL-2.1 | [freedv.org](https://freedv.org) |
| QSSTV | SSTV | GPL-3.0 | [www.qsl.net/on4qz](https://www.qsl.net/on4qz/) |
| N1MM Logger+ | Registro de concursos (a través de Wine) | Gratuito, de código cerrado | [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com) |
| Log4OM 2 | Registro de contactos (a través de Wine) | Gratuito, de código cerrado | [www.log4om.com](https://www.log4om.com) |
| Not1MM | Registro de concursos | GPL-3.0 | [github.com/mbridak/not1mm](https://github.com/mbridak/not1mm) |
| Tlf | Registro de concursos en el terminal | GPL-2.0 | [tlf.github.io](https://tlf.github.io) |
| CQRLOG | Registro de contactos | GPL-2.0 | [www.cqrlog.com](https://www.cqrlog.com) |
| KLog | Registro de contactos | GPL-3.0 | [github.com/ea4k/klog](https://github.com/ea4k/klog) |
| GridTracker2 | Mapa de las estaciones oídas | BSD-3-Clause | [gridtracker.org](https://gridtracker.org) |
| WaveLogGate | Envía los QSO y la frecuencia de la radio a Wavelog | MIT | [github.com/wavelog/WaveLogGate](https://github.com/wavelog/WaveLogGate) |
| LogBeam Uplink | Envía los QSO a LogBeam | GPL-3.0 | [logbeam.org/uplink](https://logbeam.org/uplink/) |
| Hamlib | Control de la radio (CAT) | LGPL-2.1 / GPL-2.0 | [hamlib.github.io](https://hamlib.github.io) |
| flrig | Control de la radio | GPL-2.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| wfview | Control de radios Icom y Kenwood | GPL-3.0 | [wfview.org](https://wfview.org) |
| Gqrx | Receptor SDR | GPL-3.0 | [www.gqrx.dk](https://www.gqrx.dk) |
| SDR++ | Receptor SDR | GPL-3.0 | [www.sdrpp.org](https://www.sdrpp.org) |
| SatDump | Recepción de satélites | GPL-3.0 | [github.com/SatDump/SatDump](https://github.com/SatDump/SatDump) |
| GNU Radio | Procesamiento de señal | GPL-3.0 | [www.gnuradio.org](https://www.gnuradio.org) |
| 4ham Spectrum Analysis | Análisis de espectro | AGPL-3.0 | [github.com/octaviofilipepereira/4ham-spectrum-analysis](https://github.com/octaviofilipepereira/4ham-spectrum-analysis) |
| Direwolf | Módem de APRS y packet | GPL-2.0 | [github.com/wb2osz/direwolf](https://github.com/wb2osz/direwolf) |
| Xastir | Mapa de APRS | GPL-2.0 | [github.com/Xastir/Xastir](https://github.com/Xastir/Xastir) |
| Pat | Correo Winlink por radio | MIT | [getpat.io](https://getpat.io) |
| Gpredict | Seguimiento de satélites | GPL-2.0 | [oz9aec.dk/gpredict](https://oz9aec.dk/gpredict/) |
| qdmr | Programación de radios DMR | GPL-3.0 | [dm3mat.de/software/qdmr](https://dm3mat.de/software/qdmr/) |
| Qtel | EchoLink | GPL-2.0 | [www.svxlink.org](https://www.svxlink.org) |
| xnec2c | Modelado de antenas | GPL-3.0 | [www.xnec2c.org](https://www.xnec2c.org) |

### Programas que no son de código abierto

LogBeamOS incluye dos programas que son gratuitos, pero no son de código abierto. Son de sus autores y se incluyen sin cambios:

- **N1MM Logger+**: [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com)
- **Log4OM 2**: [www.log4om.com](https://www.log4om.com)

**VoxDMR** (DMR de BrandMeister sin radio) no está en la imagen: Actualizar LogBeamOS solo lo instala si el usuario lo pide. Es gratuito y no publica licencia: [voxdmr.com](https://www.voxdmr.com).

### Contribuir y seguridad

Para informar de un problema: **Issues → New issue → Problem report**, con el informe de diagnóstico adjunto ([cómo informar de un problema](https://logbeam.org/logbeamos/relatar/?hl=es)). Las contribuciones son bienvenidas: ver [CONTRIBUTING.md](CONTRIBUTING.md). Los fallos de seguridad se comunican en privado: ver [SECURITY.md](SECURITY.md).

### Licencia

LogBeamOS Update es software libre, distribuido con la [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html). El texto completo está en el archivo [LICENSE](LICENSE).

### Exención de responsabilidad

- LogBeamOS Update se distribuye sin ninguna garantía, según la GPL v3 (secciones 15 y 16). El autor no es responsable de daños o pérdidas derivados de su uso, ya sea en la versión oficial o en una versión modificada.
- Quien modifique y distribuya una versión es el único responsable de ella.
- Las versiones oficiales son solo las distribuidas por el repositorio en `https://logbeam.org/apt`, firmadas con la clave de arriba.

### Autor

Octávio Filipe Pereira Gonçalves, CT7BFV · [logbeam.org](https://logbeam.org)

### Colaboradores y testers

- CR7BQY
- CT7APZ

---

## Français

**LogBeamOS, le système d'exploitation Linux pour radioamateurs.**

LogBeamOS est un système d'exploitation pour radioamateurs basé sur Ubuntu 24.04 LTS. Il démarre depuis une clé USB, en gardant les données, ou s'installe à côté de Windows, avec les logiciels de radioamateur déjà installés : des logiciels natifs Linux et, via Wine, N1MM Logger+ et Log4OM.

Ces logiciels appartiennent à leurs auteurs et viennent des sources habituelles : les dépôts d'Ubuntu, les publications des auteurs eux-mêmes et Flathub. **Ce dépôt ne contient que ce qui a été écrit pour LogBeamOS** : LogBeamOS Update, ci-dessous. LogBeam Uplink, qui envoie les QSO à [LogBeam](https://logbeam.org), a son propre dépôt : [LogBeam-Uplink](https://github.com/octaviofilipepereira/LogBeam-Uplink).

### Télécharger

L'image ISO, son empreinte SHA-256 et les instructions pour préparer la clé USB et installer à côté de Windows sont sur la page de LogBeamOS : **[logbeam.org/logbeamos](https://logbeam.org/logbeamos/?hl=fr)**.

- Version actuelle : **LogBeamOS 1.0.0-10**, du 12/12/2026
- SHA-256 : `6e56401ee93b438b822709d7a90bd225e38ae2e6471188176ee1a9c83b9a9f38`
- Nouveautés de chaque version : [logbeam.org/logbeamos/novidades](https://logbeam.org/logbeamos/novidades/?hl=fr)
- Pour installer sur le disque : au moins 50 Go libres. Le système occupe environ 16 Go une fois installé, car il inclut déjà N1MM+ et Log4OM avec tout ce qu'il leur faut pour fonctionner sous Linux ; le reste sert aux mises à jour et à vos journaux. Dans l'installateur, faites glisser le séparateur pour donner au moins 50 Go à LogBeamOS : il en propose moins.

### LogBeamOS Update

| Outil | Ce qu'il fait |
|---|---|
| **Mettre à jour LogBeamOS** | Une fenêtre pour mettre à jour les logiciels de radioamateur et le système d'exploitation. Elle affiche la version installée, la version disponible et la taille à télécharger, et ne met à jour que ce qui est coché, avec la progression en Mo, la vitesse et le temps restant. Elle couvre les paquets du système, les logiciels publiés sur GitHub (WSJT-X, JS8Call, wfview, SatDump, SDR++, Decodium, qdmr et d'autres), Not1MM et LogBeamOS Update lui-même. Dix minutes après l'ouverture de la session, un avis apparaît s'il y a des mises à jour. |
| **Gestionnaire de logiciels LogBeamOS** | Recherche, installe et supprime des logiciels : d'abord les logiciels radioamateur, par groupes, chacun avec sa page (description, version, source, espace), puis tous les autres logiciels par catégories (apt et Flatpak). Certains logiciels radio s'installent à la demande : leur icône est là et propose de les installer, et le bouton « Tout installer » les installe d'un coup, pour qu'ils soient disponibles même sans connexion à Internet. « Désinstaller » dans le menu, sur un logiciel radio, ouvre sa page ; les outils de LogBeamOS ne peuvent pas être supprimés. Les logiciels Windows (N1MM+, Log4OM, WIRES-X) se suppriment et se réinstallent aussi ici. Ses « Sources de logiciels » montrent d'où viennent les logiciels du système : on peut y ajouter des sources, les désactiver, les réactiver et les supprimer. |
| **Radio et Matériel** | Détecte les radios, les câbles CAT, les cartes son et les récepteurs SDR. Partage la radio entre les logiciels via `rigctld` de Hamlib, avec détection automatique de la vitesse, et configure WSJT-X, JTDX, Decodium, Fldigi, Not1MM, Direwolf, N1MM+ et Log4OM pour l'utiliser ; N1MM+ et Log4OM partagent la radio ou l'utilisent seuls, au choix de l'utilisateur. Il garde WaveLogGate sur un port à lui, avec son certificat accepté par Firefox. |
| **LogBeamOS Mobility** | Le même LogBeamOS à la maison et en déplacement : garde identiques les réglages des logiciels, les carnets de trafic et les documents du LogBeamOS installé sur le PC et de la clé USB LogBeamOS, et réunit les QSO. Voir [LogBeamOS Mobility](#logbeamos-mobility--le-même-logbeamos-à-la-maison-et-en-déplacement) plus bas. |
| **Manuel de LogBeamOS** | Premiers pas, brancher la radio, quel logiciel pour quoi, mettre à jour, installer à côté de Windows et retirer LogBeamOS. Dans sa propre fenêtre, dans la langue de la session. Il peut aussi être lu ici : [manuel en français](docs/manual/manual-fr.md), et sur le site : [logbeam.org/logbeamos/manual](https://logbeam.org/logbeamos/manual/). |
| **Rapport de diagnostic** | Rassemble dans un fichier texte ce qu'il faut pour signaler un problème : versions, ordinateur, périphériques USB et série, le réglage de la radio dans chaque logiciel, et les avertissements et erreurs du système. Ni mots de passe ni clés ; le nom de l'utilisateur, celui de l'ordinateur et les adresses réseau en sont retirés. Dans le menu, ou `logbeamos-diagnostic` dans un terminal. |
| **Lanceurs** | N1MM Logger+ et Log4OM via Wine, utilisant la radio comme l'utilisateur l'a choisi ; WIRES-X, installé à partir du fichier de Yaesu, avec le port COM de la radio ; Direwolf, avec une configuration créée si elle manque ; Xastir, relié à Direwolf. |

Toutes les fenêtres sont en portugais, anglais, espagnol et français.

LogBeamOS prend aussi **muffin**, le gestionnaire de fenêtres de Cinnamon, dans son dépôt apt, avec une correction d'une ligne qui empêche Cinnamon de planter à la fermeture puis à la réouverture de N1MM+ ou de Log4OM : voir [fontes/muffin](fontes/muffin/).

Il y prend aussi **xdg-desktop-portal-gtk**, avec une correction qui ouvre les fenêtres des logiciels Flatpak (ouvrir et enregistrer des fichiers, imprimer) sur l'écran du logiciel, même avec Chrome Remote Desktop installé : voir [fontes/xdg-desktop-portal-gtk](fontes/xdg-desktop-portal-gtk/).

Pour WIRES-X seulement, LogBeamOS apporte deux DLL de Wine 11.0, chacune avec une correction : la `wininet.dll`, sans laquelle WIRES-X restait OFFLINE sous Wine, et la `msgsm32.acm`, sans laquelle WIRES-X se fermait à la première trame vocale d'une radio en mode PDN. Les deux erreurs ont été découvertes et signalées par Bráulio Sousa, CT7APZ : voir [fontes/wires-x](fontes/wires-x/).

### LogBeamOS Mobility : le même LogBeamOS à la maison et en déplacement

Si LogBeamOS est installé sur le PC de la maison et que la clé USB LogBeamOS part en déplacement (en portable, en activation, au radio-club), les deux ont désormais le même environnement : les réglages des logiciels, les carnets de trafic et les documents.

Ce qui est fait en déplacement arrive sur le PC au retour, et ce qui change sur le PC passe sur la clé avant le départ.

**Où il fonctionne :** sur le LogBeamOS installé sur le PC, avec la clé USB LogBeamOS branchée. Démarré depuis la clé, il ne synchronise pas et demande de démarrer le LogBeamOS installé sur le PC.

**Comment il fonctionne :** la fenêtre affiche la liste des logiciels, chacun avec ce qui a changé depuis la dernière synchronisation : sur le PC, sur la clé ou sur les deux appareils. On coche les logiciels à synchroniser (par exemple, N1MM+ oui et WSJT-X non), et le choix est retenu pour la fois suivante. Si le même fichier a changé sur le PC et sur la clé, on choisit celui qui reste, et l'autre est conservé dans une copie de sécurité.

**Aucun QSO n'est perdu :** dans WSJT-X, JTDX, JS8Call, Fldigi, N1MM+, Log4OM, Not1MM, CQRLOG et KLog, les carnets de trafic ne sont pas copiés l'un sur l'autre : ils sont réunis. Les nouveaux QSO de chaque appareil passent sur l'autre, et un QSO supprimé sur un appareil est aussi supprimé sur l'autre.

### Installer et mettre à jour

Ensemble, ils forment **LogBeamOS Update**, la partie de LogBeamOS qui arrive par **Mettre à jour LogBeamOS** ; sa version est affichée en haut de cette fenêtre et dans l'écran « Renseignements sur le système ». Ils sont fournis avec LogBeamOS. Ils sont distribués par le dépôt apt de LogBeamOS, à `https://logbeam.org/apt`, qui contient aussi LogBeam Uplink. Sur LogBeamOS, ils se mettent à jour avec **Mettre à jour LogBeamOS**, comme n'importe quel autre logiciel.

L'index du dépôt est signé. Empreinte de la clé :

```
A6D0 1419 9FF3 D8B0 4D6D  000A 9621 41CF 2D04 1E07
```

Depuis LogBeamOS Update 1.0.0-9, la base du système vient elle aussi du serveur de LogBeamOS, à `https://logbeam.org/apt/base` : une copie du dépôt d'origine, renouvelée chaque jour et signée avec sa propre clé. Elle apparaît dans les « Sources de logiciels » du Gestionnaire de logiciels sous le nom *LogBeamOS — base du système*. Empreinte de la clé :

```
FFDC 8E2A E697 48E3 60F1  9413 5CC0 8324 056C 8685
```

Pour ajouter le dépôt à la main sur Ubuntu 24.04 ou une distribution basée sur elle :

```sh
sudo curl -fsSL -o /usr/share/keyrings/logbeamos.gpg https://logbeam.org/apt/logbeamos.gpg
printf 'Types: deb\nURIs: https://logbeam.org/apt/\nSuites: ./\nSigned-By: /usr/share/keyrings/logbeamos.gpg\n' \
  | sudo tee /etc/apt/sources.list.d/logbeamos.sources
sudo apt update
sudo apt install logbeamos-ferramentas
```

LogBeamOS Update a été fait pour LogBeamOS. Sur un autre système, les parties qui dépendent des logiciels que LogBeamOS installe (WSJT-X dans `/opt/ham`, N1MM+ dans Wine, etc.) ne fonctionnent pas.


### Logiciels de radioamateur de LogBeamOS

Chaque logiciel appartient à ses auteurs et garde sa propre licence. LogBeamOS les installe sans modification.

Depuis LogBeamOS 1.0.0, qdmr, SatDump, Not1MM, Gqrx, GNU Radio, GridTracker2, Decodium, wfview et VoxDMR s'installent à la demande, par le Gestionnaire de logiciels LogBeamOS, pour que l'image soit plus petite : leurs icônes sont là dès le départ.

| Logiciel | Pour quoi | Licence | Page officielle |
|---|---|---|---|
| WSJT-X | FT8, FT4, WSPR et autres modes à signal faible | GPL-3.0 | [wsjt.sourceforge.io](https://wsjt.sourceforge.io) |
| JTDX | FT8 et FT4 | GPL-3.0 | [www.jtdx.tech](https://www.jtdx.tech) |
| JS8Call | Messages au clavier à signal faible | GPL-3.0 | [github.com/JS8Call-improved/JS8Call-improved](https://github.com/JS8Call-improved/JS8Call-improved) |
| Decodium | FT8, FT4 et FT2 | GPL-3.0 | [www.ft2.it](https://www.ft2.it) |
| Fldigi, Flmsg, Flamp, Flarq | Modes numériques et messages | GPL-3.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| FreeDV | Voix numérique | LGPL-2.1 | [freedv.org](https://freedv.org) |
| QSSTV | SSTV | GPL-3.0 | [www.qsl.net/on4qz](https://www.qsl.net/on4qz/) |
| N1MM Logger+ | Carnet de concours (via Wine) | Gratuit, code source fermé | [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com) |
| Log4OM 2 | Carnet de trafic (via Wine) | Gratuit, code source fermé | [www.log4om.com](https://www.log4om.com) |
| Not1MM | Carnet de concours | GPL-3.0 | [github.com/mbridak/not1mm](https://github.com/mbridak/not1mm) |
| Tlf | Carnet de concours dans le terminal | GPL-2.0 | [tlf.github.io](https://tlf.github.io) |
| CQRLOG | Carnet de trafic | GPL-2.0 | [www.cqrlog.com](https://www.cqrlog.com) |
| KLog | Carnet de trafic | GPL-3.0 | [github.com/ea4k/klog](https://github.com/ea4k/klog) |
| GridTracker2 | Carte des stations entendues | BSD-3-Clause | [gridtracker.org](https://gridtracker.org) |
| WaveLogGate | Envoie les QSO et la fréquence de la radio à Wavelog | MIT | [github.com/wavelog/WaveLogGate](https://github.com/wavelog/WaveLogGate) |
| LogBeam Uplink | Envoie les QSO à LogBeam | GPL-3.0 | [logbeam.org/uplink](https://logbeam.org/uplink/) |
| Hamlib | Contrôle de la radio (CAT) | LGPL-2.1 / GPL-2.0 | [hamlib.github.io](https://hamlib.github.io) |
| flrig | Contrôle de la radio | GPL-2.0 | [www.w1hkj.org](https://www.w1hkj.org) |
| wfview | Contrôle des radios Icom et Kenwood | GPL-3.0 | [wfview.org](https://wfview.org) |
| Gqrx | Récepteur SDR | GPL-3.0 | [www.gqrx.dk](https://www.gqrx.dk) |
| SDR++ | Récepteur SDR | GPL-3.0 | [www.sdrpp.org](https://www.sdrpp.org) |
| SatDump | Réception de satellites | GPL-3.0 | [github.com/SatDump/SatDump](https://github.com/SatDump/SatDump) |
| GNU Radio | Traitement du signal | GPL-3.0 | [www.gnuradio.org](https://www.gnuradio.org) |
| 4ham Spectrum Analysis | Analyse de spectre | AGPL-3.0 | [github.com/octaviofilipepereira/4ham-spectrum-analysis](https://github.com/octaviofilipepereira/4ham-spectrum-analysis) |
| Direwolf | Modem APRS et packet | GPL-2.0 | [github.com/wb2osz/direwolf](https://github.com/wb2osz/direwolf) |
| Xastir | Carte APRS | GPL-2.0 | [github.com/Xastir/Xastir](https://github.com/Xastir/Xastir) |
| Pat | Courrier Winlink par radio | MIT | [getpat.io](https://getpat.io) |
| Gpredict | Suivi de satellites | GPL-2.0 | [oz9aec.dk/gpredict](https://oz9aec.dk/gpredict/) |
| qdmr | Programmation des radios DMR | GPL-3.0 | [dm3mat.de/software/qdmr](https://dm3mat.de/software/qdmr/) |
| Qtel | EchoLink | GPL-2.0 | [www.svxlink.org](https://www.svxlink.org) |
| xnec2c | Modélisation d'antennes | GPL-3.0 | [www.xnec2c.org](https://www.xnec2c.org) |

### Logiciels qui ne sont pas à code source ouvert

LogBeamOS contient deux logiciels gratuits, mais qui ne sont pas à code source ouvert. Ils appartiennent à leurs auteurs et sont inclus sans modification :

- **N1MM Logger+**: [n1mmwp.hamdocs.com](https://n1mmwp.hamdocs.com)
- **Log4OM 2**: [www.log4om.com](https://www.log4om.com)

**VoxDMR** (DMR de BrandMeister sans radio) n'est pas dans l'image : Mettre à jour LogBeamOS ne l'installe que si l'utilisateur le demande. Il est gratuit et ne publie pas de licence : [voxdmr.com](https://www.voxdmr.com).

### Contribuer et sécurité

Pour signaler un problème : **Issues → New issue → Problem report**, avec le rapport de diagnostic en pièce jointe ([comment signaler un problème](https://logbeam.org/logbeamos/relatar/?hl=fr)). Les contributions sont les bienvenues : voir [CONTRIBUTING.md](CONTRIBUTING.md). Les failles de sécurité se signalent en privé : voir [SECURITY.md](SECURITY.md).

### Licence

LogBeamOS Update est un logiciel libre, distribué sous la [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html). Le texte complet se trouve dans le fichier [LICENSE](LICENSE).

### Exclusion de responsabilité

- LogBeamOS Update est distribué sans aucune garantie, selon la GPL v3 (articles 15 et 16). L'auteur n'est pas responsable des dommages ou pertes résultant de son utilisation, que ce soit dans la version officielle ou dans une version modifiée.
- Quiconque modifie et distribue une version en est seul responsable.
- Les versions officielles sont uniquement celles distribuées par le dépôt à `https://logbeam.org/apt`, signées avec la clé ci-dessus.

### Auteur

Octávio Filipe Pereira Gonçalves, CT7BFV · [logbeam.org](https://logbeam.org)

### Contributeurs et testeurs

- CR7BQY
- CT7APZ
