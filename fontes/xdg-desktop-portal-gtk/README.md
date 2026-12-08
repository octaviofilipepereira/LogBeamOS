# xdg-desktop-portal-gtk · LogBeamOS

[English](#english) · [Português](#português) · [Español](#español) · [Français](#français)

---

## English

LogBeamOS takes **xdg-desktop-portal-gtk**, the program that shows the windows of the desktop portal to Flatpak programs (open and save files, print, choose the program a file is opened with), from its own apt repository (`https://logbeam.org/apt`), with a correction. Without it, on a computer with Chrome Remote Desktop installed, those windows could stop appearing. Chrome Remote Desktop keeps a second, hidden X session of the same user (`:20`); both sessions share the user's D-Bus and so the same portal, and the portal opened every window on the screen it had started on. When it started in the hidden session, the windows asked for in the local session opened there, out of sight ("Failed to create foreign window for XID"), until the service was restarted. The correction was made for LogBeamOS by Octávio Filipe Pereira Gonçalves, CT7BFV; the error was found and reported by Bráulio Sousa, CT7APZ.

With [logbeamos-dialog-on-the-program-screen.patch](logbeamos-dialog-on-the-program-screen.patch), each window opens on the X screen where the program that asked for it owns the parent window (or, without a parent window, owns a window). The program is found from the request (its D-Bus name, then its process and cgroup; the D-Bus proxy of a Flatpak program is in the program's own cgroup), and the owner of a window through the X-Resource extension. Without a match, the screen of `$DISPLAY` is used, as before.

- Version: `1.15.1-1build2+logbeamos1`, made from the Ubuntu 24.04 source of xdg-desktop-portal-gtk `1.15.1-1build2` with this patch only.
- Source package: `xdg-desktop-portal-gtk_1.15.1-1build2+logbeamos1.dsc` and `.debian.tar.xz`, with `xdg-desktop-portal-gtk_1.15.1.orig.tar.xz`, in the apt repository (`deb-src [signed-by=/usr/share/keyrings/logbeamos.gpg] https://logbeam.org/apt/ ./`).
- The LogBeamOS tools pin xdg-desktop-portal-gtk to that repository (`etc/apt/preferences.d/logbeamos-xdg-desktop-portal-gtk`), so that an Ubuntu update does not bring the error back. A newer xdg-desktop-portal-gtk from Ubuntu waits until it is published here with the same correction.

## Português

O LogBeamOS vai buscar o **xdg-desktop-portal-gtk**, o programa que mostra as janelas do portal do ambiente de trabalho aos programas Flatpak (abrir e guardar ficheiros, imprimir, escolher o programa com que se abre um ficheiro), ao seu repositório apt (`https://logbeam.org/apt`), com uma correcção. Sem ela, num computador com o Chrome Remote Desktop instalado, essas janelas podiam deixar de aparecer. O Chrome Remote Desktop mantém uma segunda sessão X do mesmo utilizador, escondida (`:20`); as duas sessões partilham o D-Bus do utilizador e, por isso, o mesmo portal, e o portal abria todas as janelas no ecrã onde tinha arrancado. Quando arrancava na sessão escondida, as janelas pedidas na sessão local abriam lá, fora da vista («Failed to create foreign window for XID»), até se reiniciar o serviço. A correcção foi feita para o LogBeamOS por Octávio Filipe Pereira Gonçalves, CT7BFV; o erro foi descoberto e relatado por Bráulio Sousa, CT7APZ.

Com o [logbeamos-dialog-on-the-program-screen.patch](logbeamos-dialog-on-the-program-screen.patch), cada janela abre no ecrã X onde o programa que a pediu tem a janela-mãe (ou, sem janela-mãe, onde tem uma janela). O programa é encontrado a partir do pedido (o seu nome no D-Bus, depois o processo e o cgroup; o proxy de D-Bus de um programa Flatpak está no cgroup do próprio programa) e o dono de uma janela pela extensão X-Resource. Sem correspondência, é usado o ecrã do `$DISPLAY`, como antes.

- Versão: `1.15.1-1build2+logbeamos1`, feita a partir do código-fonte do xdg-desktop-portal-gtk `1.15.1-1build2` do Ubuntu 24.04, só com esta alteração.
- Pacote-fonte: `xdg-desktop-portal-gtk_1.15.1-1build2+logbeamos1.dsc` e `.debian.tar.xz`, com `xdg-desktop-portal-gtk_1.15.1.orig.tar.xz`, no repositório apt (`deb-src [signed-by=/usr/share/keyrings/logbeamos.gpg] https://logbeam.org/apt/ ./`).
- As ferramentas do LogBeamOS fixam o xdg-desktop-portal-gtk nesse repositório (`etc/apt/preferences.d/logbeamos-xdg-desktop-portal-gtk`), para que uma actualização do Ubuntu não traga o erro de volta. Um xdg-desktop-portal-gtk mais recente do Ubuntu fica à espera até ser publicado aqui com a mesma correcção.

## Español

LogBeamOS toma **xdg-desktop-portal-gtk**, el programa que muestra las ventanas del portal del escritorio a los programas Flatpak (abrir y guardar archivos, imprimir, elegir el programa con el que se abre un archivo), de su propio repositorio apt (`https://logbeam.org/apt`), con una corrección. Sin ella, en un ordenador con Chrome Remote Desktop instalado, esas ventanas podían dejar de aparecer. Chrome Remote Desktop mantiene una segunda sesión X del mismo usuario, oculta (`:20`); las dos sesiones comparten el D-Bus del usuario y, por eso, el mismo portal, y el portal abría todas las ventanas en la pantalla donde había arrancado. Cuando arrancaba en la sesión oculta, las ventanas pedidas en la sesión local se abrían allí, fuera de la vista («Failed to create foreign window for XID»), hasta reiniciar el servicio. La corrección la hizo para LogBeamOS Octávio Filipe Pereira Gonçalves, CT7BFV; el error lo descubrió y comunicó Bráulio Sousa, CT7APZ.

Con [logbeamos-dialog-on-the-program-screen.patch](logbeamos-dialog-on-the-program-screen.patch), cada ventana se abre en la pantalla X donde el programa que la pidió tiene la ventana madre (o, sin ventana madre, donde tiene una ventana). El programa se encuentra a partir de la petición (su nombre en D-Bus, después el proceso y el cgroup; el proxy de D-Bus de un programa Flatpak está en el cgroup del propio programa), y el dueño de una ventana con la extensión X-Resource. Sin coincidencia, se usa la pantalla de `$DISPLAY`, como antes.

- Versión: `1.15.1-1build2+logbeamos1`, hecha a partir del código fuente de xdg-desktop-portal-gtk `1.15.1-1build2` de Ubuntu 24.04, solo con este cambio.
- Paquete fuente: `xdg-desktop-portal-gtk_1.15.1-1build2+logbeamos1.dsc` y `.debian.tar.xz`, con `xdg-desktop-portal-gtk_1.15.1.orig.tar.xz`, en el repositorio apt (`deb-src [signed-by=/usr/share/keyrings/logbeamos.gpg] https://logbeam.org/apt/ ./`).
- Las herramientas de LogBeamOS fijan xdg-desktop-portal-gtk a ese repositorio (`etc/apt/preferences.d/logbeamos-xdg-desktop-portal-gtk`), para que una actualización de Ubuntu no vuelva a traer el error. Un xdg-desktop-portal-gtk más reciente de Ubuntu espera hasta publicarse aquí con la misma corrección.

## Français

LogBeamOS prend **xdg-desktop-portal-gtk**, le logiciel qui affiche les fenêtres du portail du bureau pour les logiciels Flatpak (ouvrir et enregistrer des fichiers, imprimer, choisir le logiciel avec lequel ouvrir un fichier), dans son propre dépôt apt (`https://logbeam.org/apt`), avec une correction. Sans elle, sur un ordinateur où Chrome Remote Desktop est installé, ces fenêtres pouvaient ne plus apparaître. Chrome Remote Desktop garde une deuxième session X du même utilisateur, cachée (`:20`) ; les deux sessions partagent le D-Bus de l'utilisateur, donc le même portail, et le portail ouvrait toutes les fenêtres sur l'écran où il avait démarré. Quand il démarrait dans la session cachée, les fenêtres demandées dans la session locale s'y ouvraient, hors de vue (« Failed to create foreign window for XID »), jusqu'au redémarrage du service. La correction a été faite pour LogBeamOS par Octávio Filipe Pereira Gonçalves, CT7BFV ; l'erreur a été découverte et signalée par Bráulio Sousa, CT7APZ.

Avec [logbeamos-dialog-on-the-program-screen.patch](logbeamos-dialog-on-the-program-screen.patch), chaque fenêtre s'ouvre sur l'écran X où le logiciel qui l'a demandée possède la fenêtre parente (ou, sans fenêtre parente, possède une fenêtre). Le logiciel est retrouvé à partir de la requête (son nom sur D-Bus, puis son processus et son cgroup ; le proxy D-Bus d'un logiciel Flatpak est dans le cgroup du logiciel lui-même), et le propriétaire d'une fenêtre grâce à l'extension X-Resource. Sans correspondance, l'écran de `$DISPLAY` est utilisé, comme avant.

- Version : `1.15.1-1build2+logbeamos1`, faite à partir du code source de xdg-desktop-portal-gtk `1.15.1-1build2` d'Ubuntu 24.04, avec ce seul changement.
- Paquet source : `xdg-desktop-portal-gtk_1.15.1-1build2+logbeamos1.dsc` et `.debian.tar.xz`, avec `xdg-desktop-portal-gtk_1.15.1.orig.tar.xz`, dans le dépôt apt (`deb-src [signed-by=/usr/share/keyrings/logbeamos.gpg] https://logbeam.org/apt/ ./`).
- Les outils de LogBeamOS épinglent xdg-desktop-portal-gtk à ce dépôt (`etc/apt/preferences.d/logbeamos-xdg-desktop-portal-gtk`), pour qu'une mise à jour d'Ubuntu ne ramène pas l'erreur. Un xdg-desktop-portal-gtk plus récent d'Ubuntu attend d'être publié ici avec la même correction.
