<!--
  Code & Powered by: Octávio Filipe Pereira Gonçalves / CT7BFV
  © 2026 Octávio Filipe Pereira Gonçalves — Todos os direitos reservados
  Licença GPL v3 (https://www.gnu.org/licenses/gpl-3.0.pt-br.html | https://www.gnu.org/licenses/gpl-3.0.html.en)
-->

# LogBeamOS Manual

*Linux distribution for radio amateurs*

This is the manual that comes with LogBeamOS (LogBeamOS Update 26.12-2).

[Português](manual-pt.md) · **English** · [Español](manual-es.md) · [Français](manual-fr.md)

- [1. First steps](#1-first-steps)
- [2. Connecting the radio](#2-connecting-the-radio)
- [3. Which program for what](#3-which-program-for-what)
- [4. Installing and removing programs](#4-installing-and-removing-programs)
- [5. Updating](#5-updating)
- [6. The same environment on the PC and on the USB drive (LogBeamOS Mobility)](#6-the-same-environment-on-the-pc-and-on-the-usb-drive-logbeamos-mobility)
- [7. EchoLink (LogBeamLink)](#7-echolink-logbeamlink)
- [8. Alongside Windows](#8-installing-alongside-windows)
- [9. Common problems](#9-common-problems)
- [10. Reporting a problem](#10-reporting-a-problem)

## 1. First steps

- LogBeamOS starts from the USB drive without installing anything on the computer. On the first start you are asked whether you want your own user and password; without them, the session opens by itself.
- What you do on the USB drive (settings, logs, files) is kept on it and is still there the next time you start.
- On the desktop: the **Ham Radio Programs** folder (every program), **Radio and Equipment**, **Update LogBeamOS**, **LogBeamOS Software Manager**, **LogBeamOS Mobility**, **LogBeam Uplink** and this manual. The programs are also in the menu, in the *Hamradio* group.
- To switch off: menu → red button. Do not remove the USB drive while LogBeamOS is running.

## 2. Connecting the radio

1. **Connect the radio by USB.** For most radios there is no driver to install: Linux already has it.
2. **Open Radio and Equipment.** It shows the radio, the CAT port, the radio's sound card and the matching COM port for N1MM+ and Log4OM.
3. **Test CAT:** choose the model; with the speed set to *Automatic*, it looks for the speed the radio answers at. The test only reads the frequency: it never transmits.
4. **Set up the programs…:** choose the radio from the list and press *Set up*. WSJT-X, JTDX, Fldigi, Not1MM and Direwolf then use the radio at the same time, with the radio's sound and PTT by CAT. A copy of each program's settings is kept before changing them.
5. **N1MM+ and Log4OM:** on the same screen, choose how each one uses the radio. *Only N1MM+ (or Log4OM) uses the radio*: the program talks directly to the radio; while it is open, the other programs have no CAT and, when it closes, they get it back. *Uses the radio together with the other programs*: all of them use the radio at the same time; N1MM+ sees a “Kenwood TS-2000” and functions specific to your radio may not work. You can change the choice whenever you want, in *Set up the programs…*. Log4OM has to be opened once before it can be set up.

> The CAT speed must be the same in the radio's menu (for example, *CAT RATE* on Yaesu radios).

## 3. Which program for what

| For… | Program |
|---|---|
| FT8, FT4, WSPR | WSJT-X or JTDX · with FT2: Decodium · map of the stations heard: GridTracker2 |
| Weak-signal keyboard messaging | JS8Call |
| RTTY, PSK, Olivia and other digital modes | Fldigi (with Flrig, Flmsg and Flamp) |
| Contests | N1MM+ (the Windows one, through Wine) or Not1MM |
| Logbook | Log4OM (through Wine), CQRLOG or KLog · upload to logbeam.org: LogBeam Uplink · upload to Wavelog: WaveLogGate |
| Logbook of The World (LoTW) confirmations | TQSL, from the ARRL: signs your QSOs and uploads them to LoTW |
| APRS | Direwolf (the sound card modem) and Xastir (the map); Xastir starts Direwolf by itself and connects to it |
| Winlink (e-mail over radio) | Pat |
| Satellites | Gpredict (predictions and tracking) · weather satellite images: SatDump |
| SDR receivers | Gqrx or SDR++ · experiments: GNU Radio |
| Digital voice and pictures | FreeDV · SSTV: QSSTV |
| Remote Icom and Kenwood radios | wfview |
| Programming DMR radios | qdmr |
| DMR without a radio (BrandMeister) | VoxDMR (optional: installed by the *LogBeamOS Software Manager*; asks for your DMR ID and BrandMeister hotspot password) |
| EchoLink | LogBeamLink, with no ports to open on the router with the automatic proxy: see [7. EchoLink (LogBeamLink)](#7-echolink-logbeamlink) · Qtel (on demand) |
| WIRES-X (Yaesu) | WIRES-X, through Wine. It does not come with LogBeamOS: download it from the Yaesu WIRES-X website (you need to log in with your ID), open *WIRES-X* and select the downloaded .zip file. The COM port of the HRI-200 or of the radio (PDN mode) is then shown, to choose on the WIRES-X *COM port setting* screen. |
| Antenna modelling | xnec2c |
| Spectrum analysis and academic analysis of the radio spectrum | 4ham Spectrum Analysis |

> qdmr, SatDump, Not1MM, Gqrx, GNU Radio, GridTracker2, Decodium, wfview and Qtel are installed when you ask for them: the icon is there and, the first time, you are asked whether to install the program (an Internet connection is needed). See [4. Installing and removing programs](#4-installing-and-removing-programs).

> In Xastir, before transmitting: enter your callsign (Xastir asks for it the first time), change *MYCALL* in the `direwolf.conf` file in your home folder and turn transmitting on under *Interfaces*. By default, Xastir only receives.

## 4. Installing and removing programs

- The **LogBeamOS Software Manager** searches for, installs and removes programs: the radio programs and all the other software.
- The home page shows the **Ham Radio Programs**, in groups (digital modes, logging and contests, SDR, satellites, APRS and Winlink, digital voice, radio and utilities), each with its state. *Other radio programs* holds the remaining radio programs of Ubuntu.
- Further down are the other categories: Internet, sound and video, graphics, office, games, Flatpak, installed programs and more. The search, at the top, finds any program by its name or description.
- Each program has its own page, with its description, version, source, the space it takes and the *Install*, *Remove* and *Open* buttons.
- Next to the name, a label says where each program comes from: *System package (.deb)* or *Flatpak* and, for the radio programs, also *LogBeam (GitHub)* (LogBeam's own programs), *Binary (GitHub)*, *Python (pipx)* or *Windows (Wine)*. When the same program exists in both forms, the search shows both.
- **On-demand programs:** qdmr, SatDump, Not1MM, Gqrx, GNU Radio, GridTracker2, Decodium, wfview and Qtel are not installed, so that the image is smaller, but their icon is in the menu and in the **Ham Radio Programs** folder. Clicking it asks whether to install the program. The *Install all* button installs all of them at once, so that they are available even without an Internet connection.
- When a radio program is removed, its launcher leaves the menu and the folder (the on-demand programs keep their icon). For 4ham, the data and settings are kept in `/var/lib/logbeamos/guardado`.
- N1MM+, Log4OM and WIRES-X (Windows programs, through Wine) are removed here too. To install them again, the installer is downloaded from the official website and the manager installs it into Wine.
- In the menu, *Uninstall* on a radio program opens the manager on that program's page. The LogBeamOS tools (Update, Radio and Equipment, this manual, TQSL, LogBeamLink) are part of the system and cannot be removed.
- On the USB drive, an installed program takes space on the part of the drive kept for your data; removing it later does not free the space of the programs that came in the image.

### Software Sources

- *Software Sources*, in the menu of the manager's title bar (the button with three lines, on the right) or in *System Settings* (*Software Sources*), shows where the system programs (.deb packages) come from.
- The base of the system comes from the LogBeamOS server, at logbeam.org, which receives it every day from its origin and signs it with its own key. It is shown in the list as *LogBeamOS — system base*.
- The sources that come with LogBeamOS can only be switched off and on again, with the switch of each one. While a source is off, the programs that come from it receive no updates.
- *New source…* adds a source of another supplier: the name, the source line the supplier gives (for example `deb https://packages.microsoft.com/repos/code stable main`) and the https:// address or the file of the signing key. For an Ubuntu PPA, `ppa:user/name` is enough: the key is fetched automatically.
- The sources added by the user or by other programs can be deleted: their signing key is deleted with them, if no other source uses it. The *Key…* button replaces the key of a source (for example, when the update says that the key is missing).
- The *Update Software Sources* button, always in sight in the manager's title bar, updates the package lists and the list of programs of the manager. LogBeamOS does the same automatically once a day, half an hour after the computer starts (never on a mobile data connection). A source that fails is shown in red, with the reason.

### Snap remains disabled in LogBeamOS

LogBeamOS does not include Snap, Canonical’s software distribution system, and prevents the apt package manager from installing it indirectly. This is a deliberate choice of the project, not a technical limitation, grounded in the principles that guide LogBeamOS: predictability, transparency and suitability for amateur radio use.

#### Grounds for the decision

**A single update mechanism.** In LogBeamOS, every update of the system and of the programs goes through Update LogBeamOS, which first presents what is about to be changed and waits for the user’s confirmation. The `snapd` service, by contrast, downloads and installs new versions autonomously, in the background, without any intervention. The coexistence of the two mechanisms would deprive users of control over their own system.

**A closed and exclusive store.** The Snap Store server is proprietary software and only Canonical can operate it; it is not possible to maintain an independent repository or to audit what is published there. LogBeamOS favours Flatpak, whose reference store, Flathub, is open source and admits independent repositories, much like the apt repository of LogBeamOS itself.

**Unrequested installations.** When `snapd` is present, certain Ubuntu `.deb` packages, namely Chromium, Firefox and Thunderbird, install the corresponding Snap version without declaring it. In LogBeamOS, Firefox and Thunderbird are supplied as `.deb` packages, from the system repository.

**Compatibility with radio equipment.** Snaps run under a stricter confinement than Flatpaks: access to the USB serial ports, on which CAT control of transceivers depends, requires interfaces that are not available on an ordinary computer. A radio program distributed as a Snap may therefore fail to communicate with the radio. In the Flatpaks included in LogBeamOS, the necessary permissions are configured in advance.

**Performance and integration.** Each Snap is a separately mounted file system, with a slower start, retention of previous versions on disk and imperfect integration with the theme, icons and fonts of the desktop.

**Consistency with the LogBeamOS tools.** The Software Manager, Update LogBeamOS and LogBeamOS Mobility do not support the Snap format.

The programs available as Snaps are, as a general rule, accessible in LogBeamOS through the Software Manager, as Flatpak or `.deb`.

#### Enabling it on the user’s own initiative

A user who nevertheless wishes to use Snap can enable it: to do so, remove the file `/etc/apt/preferences.d/nosnap.pref` and install the `snapd` package. From that moment on, `snapd` will update itself and the installed Snaps outside Update LogBeamOS. The LogBeamOS project does not guarantee the operation of programs installed in this way, nor does it provide support for problems arising from it: responsibility for enabling it, and for its consequences, rests entirely with whoever does so.

## 5. Updating

- **Update LogBeamOS** lists the radio programs and the operating system, with the installed version, the available one and the download size.
- **LogBeamOS Update** (this updater, **Radio and Equipment** and this manual), **LogBeamLink** and **LogBeam Uplink** are also updated here. They come from the LogBeamOS repository at logbeam.org, which is signed. The LogBeamOS version and the LogBeamOS Update version are shown at the top of the window.
- It also updates Flatpak applications and Cinnamon extensions. On a LogBeamOS installed on disk, it removes the old kernels: the one in use and the most recent one stay.
- Each new version of LogBeamOS also arrives here, with no need to reinstall. Only what belongs to the start-up of the USB drive requires writing the drive again. What each version brings is listed at [logbeam.org/logbeamos/novidades](https://logbeam.org/logbeamos/novidades/?hl=en).
- The list has two groups: *Radio programs* and *Operating system* (the system packages, Flatpak and the Cinnamon extensions). Tick what you want to update; *System packages* opens with the arrow and each package can be chosen too. Shortcuts: *Radio*, *System*, *All*, *None*.
- Press *Update selected*. While updating, it shows what is being downloaded, the MB, the speed and the time left.
- If a new Linux kernel is installed, the end of the update says which one: restart the computer as soon as possible.
- After a LogBeamOS update, a window opens with what is new and what was corrected. If you did not see it, it opens at the next login.
- N1MM+, Log4OM and GridTracker2 update themselves.
- On the USB drive no password is asked; on an installed LogBeamOS, the user's password is asked.
- Ten minutes after logging in, a notice appears if there are updates. While the session stays open, the notice comes back once a day (never on a mobile data connection).

## 6. The same environment on the PC and on the USB drive (LogBeamOS Mobility)

If you have LogBeamOS installed on your home PC and take the LogBeamOS USB drive away (operating portable, on an activation, at the radio club), you now have the same environment on both: the programs' settings, the logbooks and the documents.

What you do away reaches the PC when you return, and what changes on the PC goes to the drive before you leave.

**Where it works:** on the LogBeamOS installed on the PC, with the LogBeamOS USB drive connected. Started from the drive, it does not synchronise and asks you to start the LogBeamOS installed on the PC.

**How it works:** the window lists the programs, each with what changed since the last synchronisation: on the PC, on the drive or on both devices. You tick the programs to synchronise (for example, N1MM+ yes and WSJT-X no), and the choice is remembered for next time. If the same file changed on the PC and on the drive, you choose which one stays, and the other is kept in a backup.

**No QSO is lost:** in WSJT-X, JTDX, JS8Call, Fldigi, N1MM+, Log4OM, Not1MM, CQRLOG and KLog, the logbooks are not copied over each other: they are joined. The new QSOs of each device go to the other, and a QSO deleted on one device is deleted on the other too.

### When synchronising

- LogBeamOS Mobility only recognises LogBeamOS USB drives. A drive that never started must start once first, to create the part where it keeps its data.
- On the installed LogBeamOS, the drive's data partition does not open by itself when the drive is connected: only LogBeamOS Mobility opens it.
- The programs must be closed on the PC, LogBeam Uplink included.
- When you click *Continue*, the password of the PC's user is asked; if the drive's data is protected by a password, the drive's one is asked too.
- In the *Settings and data* column, each line says *Same*, *Changed on the PC*, *Changed on the drive* or *Changed on both devices*. Tick the programs to synchronise and click *Synchronise*.
- While synchronising, the bar shows the program (for example, *2 of 5*), the MB already copied, the percentage and the approximate time left.
- When the same file changed on both devices, the line starts unticked: choose *Keep the PC's* or *Keep the drive's*.
- Before a file is replaced or deleted, a copy is kept in `~/.local/share/logbeamos/mobility/backups`, on the device where the file is replaced or deleted. The copies of the last 5 synchronisations are kept.
- The first synchronisation pairs the PC and the drive. If the drive was never synchronised with the PC, or was synchronised with another PC, a confirmation is asked.
- The user names of the PC and of the drive may differ: the folder paths are adjusted when copying.
- On the PC, a symbolic link to a folder (on another disk, for example) is followed, and what is in that folder is synchronised. Other symbolic links that point outside the home folder are not synchronised: they stay only on the device where they are.
- Firefox and TQSL (which holds the LoTW certificate and key) start unticked: tick them to take them on the drive.
- When the drive is opened, the window checks by itself what the drive has to update and says so in one line: *The drive has updates: …* or *The drive is up to date*. If the drive has an older LogBeamOS Update than the PC, the window says so: click *Update the drive* before synchronising. Choose what to update: *LogBeamOS and radio programs* (minutes) and, if you want, also the *Operating system* (on a USB drive it can take more than an hour). The drive is updated through the PC's Internet connection (the drive's kernel and start-up do not change). It works only on a drive already synchronised with the PC; do not remove it until the end.
- At the end, the drive is powered off: wait for the message *You can remove the USB drive* before removing it.

## 7. EchoLink (LogBeamLink)

**LogBeamLink** is the EchoLink® client of LogBeamOS: it connects to EchoLink stations, repeaters, links and conferences over the Internet, with the computer's microphone and speaker.

1. You need a callsign validated on the EchoLink network, at [echolink.org](https://www.echolink.org).
2. Open **LogBeamLink** from the **Ham Radio Programs** folder or from the menu, in the *Ham Radio* group. On first start, *Settings* opens: on the *Station* tab, enter your personal callsign (no -L or -R), your EchoLink password, your name and your location. The password goes to the EchoLink directory encrypted, never in clear text.
3. On the *Internet connection* tab, choose *Direct* if UDP ports 5198 and 5199 are open on the router; otherwise, or with Starlink or mobile internet, choose *Automatic proxy*.
4. Double-click a station in the list, or enter a node number and press *Connect*. To talk, use the *PTT* button or the Space bar.

- It has favourites, alarms when a station comes on, a history (with export to ADIF), an agenda of nets, the countries by continent and on a map, recording and noise reduction of the received sound.
- It is part of LogBeamOS and is updated by *Update LogBeamOS*, like the other radio programs. The full manual is at [logbeam.org/logbeamlink/manual](https://logbeam.org/logbeamlink/manual/?hl=en).
- **Qtel**, the EchoLink client of the earlier versions, becomes an on-demand program. If it was never used (no callsign in the Qtel settings), it is removed when updating to this version; the icon stays and, when you click it, you are asked whether to install it.

> EchoLink® is a registered trademark of Synergenix Interactive, LLC. LogBeamLink is not affiliated with or endorsed by Synergenix.

## 8. Installing alongside Windows

### First, in Windows

1. **Back up your data.**
2. **Run "Preparar o Windows.cmd"** with right-click → *Run as administrator*. It is at the root of the ISO: in Windows, double-click the ISO file to open it. It turns off fast startup and, if drive C: is encrypted, starts decrypting it; before installing, wait until the percentage encrypted reaches 0 %. It can also be done by hand: *Before installing*.

### Installing

3. Start from the USB drive and open *Install LogBeamOS*. For the installation type, choose to install alongside Windows and drag the divider to give LogBeamOS at least 50 GB; the installer does not accept less.
4. Afterwards, when the computer starts, a menu with LogBeamOS and Windows is shown for 10 seconds. The last choice is remembered.

### Removing LogBeamOS

5. In Windows, in an administrator console: `bcdedit /set {fwbootmgr} displayorder {bootmgr} /addfirst`. The computer then starts straight into Windows.
6. Disk Management: delete the LogBeamOS partitions (the ones after C: without a drive letter; never the EFI or recovery partition). Then right-click C: → *Extend Volume*.
7. Optional, to also delete LogBeamOS's boot files, in the same console:
   - `bcdedit /enum firmware` lists the boot entries; delete the ones with `\EFI\ubuntu` in the path with `bcdedit /delete {identifier}`;
   - `mountvol S: /S` and `rmdir /S /Q S:\EFI\ubuntu`;
   - if `S:\EFI\Boot\fbx64.efi` exists, the installer replaced the disk's fallback boot file: `copy /Y S:\EFI\Microsoft\Boot\bootmgfw.efi S:\EFI\Boot\bootx64.efi` and `del S:\EFI\Boot\fbx64.efi S:\EFI\Boot\mmx64.efi`;
   - finally, `mountvol S: /D`.

## 9. Common problems

**The USB drive does not start: "Unable to find a medium containing a live file system"**  
Remove the USB drive, wait 5 seconds, plug it back in and start again.

**Windows asks to format the USB drive**  
Always cancel. It is the part of the USB drive where your LogBeamOS data is kept, which Windows cannot read.

**A program is stuck**  
Open the System Monitor (icon on the panel), *Processes* tab, right-click the program → *End*.

**The desktop crashed ("fallback mode")**  
Press Ctrl+Alt+Esc to restart it, or log out and log back in.

**The radio does not answer CAT**  
In Radio and Equipment, check the model and use the *Automatic* speed; check that CAT is enabled in the radio's menu and close the programs using the port.

**N1MM+: "The given port name is invalid… not a serial port" or "Radio … is not responding"**  
The COM port chosen in N1MM+ is not the radio cable. In Radio and Equipment, click *Set up the programs…* and choose how N1MM+ uses the radio: the right port is written into N1MM+. The COM of each cable is shown in Radio and Equipment ("in N1MM+ and Log4OM: COM…").

**LogBeam Uplink warns "port 2333 is in use by another program"**  
It is usually WaveLogGate, which also receives QSOs on that port. LogBeamOS moves WaveLogGate to port 2335 when the session starts; if it was set back to 2333, change it in WaveLogGate: *Configuration* → *Advanced* → *UDP Port* 2335 → *Save*. Then close and open LogBeam Uplink. If a program was sending QSOs to WaveLogGate, change its destination port to 2335 as well.

**WaveLogGate: "HTTPS/WSS require a trusted certificate"**  
LogBeamOS puts the WaveLogGate certificate into Firefox by itself, without a password, as soon as WaveLogGate creates it: there is no need to click *Install Certificate*. If the warning stays, close WaveLogGate and open it again.

**No radio sound in WSJT-X or Direwolf**  
In Radio and Equipment → *Set up the programs…*, choose the radio sound.

**Direwolf closes straight away**  
The window stays open with the explanation. The settings are in the `direwolf.conf` file in your home folder.

## 10. Reporting a problem

When something fails, a report made with these three steps is enough to understand what happened.

1. **Write down what happened:** what you were doing, what you expected and what showed up. If there is an error message, copy its text or take a picture of the screen (*PrtSc* key).
2. **Create the diagnostic report** right after the failure, before restarting: in the menu, *Diagnostic report*; or, in a terminal, `logbeamos-diagnostic`. It leaves a text file on the desktop. If the computer froze and had to be restarted, use `logbeamos-diagnostic --previous`, which also gathers the errors of the previous start.
3. **Send the report** with the file attached: at [github.com/octaviofilipepereira/LogBeamOS](https://github.com/octaviofilipepereira/LogBeamOS/issues/new/choose), *Issues* tab (a GitHub account is needed; it is free).

> The report holds no passwords or keys, and the user name, the computer name and network addresses are taken out. It holds the versions, the computer model, the USB devices connected, how the radio is set up in each program and the warnings and errors of the system. You can read it before sending it.
