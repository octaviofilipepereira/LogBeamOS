<!--
  Code & Powered by: Octávio Filipe Pereira Gonçalves / CT7BFV
  © 2026 Octávio Filipe Pereira Gonçalves — Todos os direitos reservados
  Licença GPL v3 (https://www.gnu.org/licenses/gpl-3.0.pt-br.html | https://www.gnu.org/licenses/gpl-3.0.html.en)
-->

# Manual do LogBeamOS

*Distribuição Linux para radioamadores*

Este é o manual que acompanha o LogBeamOS (LogBeamOS Update 26.12-3).

**Português** · [English](manual-en.md) · [Español](manual-es.md) · [Français](manual-fr.md)

- [1. Primeiros passos](#1-primeiros-passos)
- [2. Ligar o rádio](#2-ligar-o-rádio)
- [3. Que programa para quê](#3-que-programa-para-quê)
- [4. Instalar e remover programas](#4-instalar-e-remover-programas)
- [5. Actualizar](#5-actualizar)
- [6. O mesmo ambiente no PC e na pen (LogBeamOS Mobility)](#6-o-mesmo-ambiente-no-pc-e-na-pen-logbeamos-mobility)
- [7. EchoLink (LogBeamLink)](#7-echolink-logbeamlink)
- [8. Ao lado do Windows](#8-instalar-ao-lado-do-windows)
- [9. Problemas comuns](#9-problemas-comuns)
- [10. Relatar um problema](#10-relatar-um-problema)

## 1. Primeiros passos

- O LogBeamOS arranca da pen sem instalar nada no computador. No primeiro arranque é perguntado se quer um utilizador e uma password próprios; sem eles, a sessão abre sozinha.
- O que fizer na pen (definições, registos, ficheiros) fica guardado nela e continua lá no arranque seguinte.
- No ambiente de trabalho: a pasta **Programas Radioamador** (todos os programas), **Rádio e Equipamento**, **Actualizar LogBeamOS**, **Gestor de Programas LogBeamOS**, **LogBeamOS Mobility**, **LogBeam Uplink** e este manual. Os programas estão também no menu, no grupo *Rádio Amador*.
- Para desligar: menu → botão vermelho. Não retire a pen com o LogBeamOS ligado.

## 2. Ligar o rádio

1. **Ligue o rádio por USB.** Na maior parte dos rádios não é preciso instalar nenhum controlador: o Linux já o tem.
2. **Abra o Rádio e Equipamento.** Aparecem o rádio, a porta do CAT, a placa de som do rádio e a COM correspondente para o N1MM+ e o Log4OM.
3. **Testar CAT:** escolha o modelo; com a velocidade *Automática*, é procurada a velocidade a que o rádio responde. O teste só lê a frequência: nunca transmite.
4. **Configurar os programas…:** escolha o rádio na lista e carregue em *Configurar*. O WSJT-X, o JTDX, o Fldigi, o Not1MM e o Direwolf ficam a usar o rádio ao mesmo tempo, com o som do rádio e o PTT pelo CAT. Antes de mudar, é guardada uma cópia da configuração de cada programa.
5. **N1MM+ e Log4OM:** no mesmo ecrã, escolha como cada um usa o rádio. *Só o N1MM+ (ou o Log4OM) usa o rádio*: o programa fala directamente com o rádio; enquanto estiver aberto, os outros programas ficam sem CAT e, quando fecha, voltam a tê-lo. *Usa o rádio com os outros programas*: todos usam o rádio ao mesmo tempo; o N1MM+ passa a ver um «Kenwood TS-2000» e as funções próprias do seu rádio podem não funcionar. A escolha pode ser mudada quando quiser, voltando a *Configurar os programas…*. O Log4OM tem de ser aberto uma vez antes de poder ser configurado.

> A velocidade do CAT tem de ser a mesma no menu do rádio (por exemplo, *CAT RATE* nos Yaesu).

## 3. Que programa para quê

| Para… | Programa |
|---|---|
| FT8, FT4, WSPR | WSJT-X ou JTDX · com FT2: Decodium · mapa das estações ouvidas: GridTracker2 |
| Mensagens por teclado em sinal fraco | JS8Call |
| RTTY, PSK, Olivia e outros modos digitais | Fldigi (com Flrig, Flmsg e Flamp) |
| Concursos | N1MM+ (o do Windows, através do Wine) ou Not1MM |
| Registo de contactos (logbook) | Log4OM (através do Wine), CQRLOG ou KLog · envio para o logbeam.org: LogBeam Uplink · envio para o Wavelog: WaveLogGate |
| Confirmações no Logbook of The World (LoTW) | TQSL, da ARRL: assina os QSOs e envia-os para o LoTW |
| APRS | Direwolf (o modem pela placa de som) e Xastir (o mapa); o Xastir abre o Direwolf sozinho e liga-se a ele |
| Winlink (correio por rádio) | Pat |
| Satélites | Gpredict (previsões e seguimento) · imagens de satélites meteorológicos: SatDump |
| Receptores SDR | Gqrx ou SDR++ · experiências: GNU Radio |
| Voz digital e imagem | FreeDV · SSTV: QSSTV |
| Rádios Icom e Kenwood à distância | wfview |
| Programação de rádios DMR | qdmr |
| DMR sem rádio (BrandMeister) | VoxDMR (opcional: instala-se pelo *Gestor de Programas LogBeamOS*; pede o ID DMR e a password de hotspot do BrandMeister) |
| EchoLink | LogBeamLink, sem abrir portas no router com o proxy automático: ver [7. EchoLink (LogBeamLink)](#7-echolink-logbeamlink) · Qtel (a pedido) |
| WIRES-X (Yaesu) | WIRES-X, através do Wine. Não vem com o LogBeamOS: descarregue-o no site WIRES-X da Yaesu (é preciso entrar com o seu ID), abra o *WIRES-X* e indique o ficheiro .zip descarregado. Depois é indicada a porta COM da HRI-200 ou do rádio (modo PDN), para escolher no ecrã *COM port setting* do WIRES-X. |
| Simulação de antenas | xnec2c |
| Análise de espectro e análises académicas do espectro radioeléctrico | 4ham Spectrum Analysis |

> O qdmr, o SatDump, o Not1MM, o Gqrx, o GNU Radio, o GridTracker2, o Decodium, o wfview e o Qtel instalam-se quando se pedem: o ícone está lá e, na primeira vez, é perguntado se quer instalar o programa (é preciso ligação à Internet). Ver [4. Instalar e remover programas](#4-instalar-e-remover-programas).

> No Xastir, antes de transmitir: indique o seu indicativo (o Xastir pergunta-o na primeira vez), mude o *MYCALL* no ficheiro `direwolf.conf` da pasta pessoal e ligue a transmissão em *Interfaces*. Por omissão, o Xastir só recebe.

## 4. Instalar e remover programas

- O **Gestor de Programas LogBeamOS** procura, instala e remove programas: os programas de rádio e todo o outro software.
- Na página de entrada estão os **Programas Radioamador**, por grupos (modos digitais, logs e concursos, SDR, satélites, APRS e Winlink, voz digital, rádio e utilitários), cada um com o seu estado. Em *Outros programas de rádio* estão os restantes programas de rádio do Ubuntu.
- Mais abaixo estão as outras categorias: Internet, som e vídeo, gráficos, escritório, jogos, Flatpak, programas instalados, e outras. A procura, no topo, encontra qualquer programa pelo nome ou pela descrição.
- Cada programa tem a sua página, com a descrição, a versão, a origem, o espaço que ocupa e os botões *Instalar*, *Remover* e *Abrir*.
- Ao lado do nome, uma etiqueta diz de onde vem cada programa: *Pacote do sistema (.deb)* ou *Flatpak* e, nos programas de rádio, também *LogBeam (GitHub)* (os programas do próprio LogBeam), *Binário (GitHub)*, *Python (pipx)* ou *Windows (Wine)*. Quando o mesmo programa existe nas duas formas, a procura mostra as duas.
- **Programas a pedido:** o qdmr, o SatDump, o Not1MM, o Gqrx, o GNU Radio, o GridTracker2, o Decodium, o wfview e o Qtel não vêm instalados, para a imagem ser mais pequena, mas o ícone está no menu e na pasta **Programas Radioamador**. Ao carregar nele, é perguntado se quer instalá-lo. O botão *Instalar tudo* instala-os todos de uma só vez, para ficarem disponíveis mesmo sem ligação à Internet.
- Ao remover um programa de rádio, o atalho sai do menu e da pasta (os programas a pedido mantêm o ícone). No 4ham, os dados e as definições ficam guardados em `/var/lib/logbeamos/guardado`.
- O N1MM+, o Log4OM e o WIRES-X (programas do Windows, através do Wine) também se removem aqui. Para os instalar de novo, o instalador descarrega-se do site oficial e o Gestor instala-o no Wine.
- No menu, *Desinstalar* num programa de rádio abre o Gestor na página desse programa. As ferramentas do LogBeamOS (Actualizar, Rádio e Equipamento, este manual, TQSL, LogBeamLink) fazem parte do sistema e não se removem.
- Na pen, um programa instalado ocupa a parte da pen reservada aos dados; removê-lo depois não liberta o espaço dos programas que vinham na imagem.

### Fontes de Software

- *Fontes de Software*, no menu da barra do título do Gestor (o botão com três traços, à direita) ou nas *Definições do sistema* (*Repositórios*), mostra de onde vêm os programas do sistema (pacotes .deb).
- A base do sistema vem do servidor do LogBeamOS, em logbeam.org, que a recebe todos os dias da origem e a assina com chave própria. Aparece na lista como *LogBeamOS — base do sistema*.
- As fontes que vêm com o LogBeamOS só se desligam e voltam a ligar, no interruptor de cada uma. Desligada a fonte, os programas que vêm dela deixam de receber actualizações.
- *Nova fonte…* junta uma fonte de outro fornecedor: o nome, a linha da fonte que o fornecedor indica (por exemplo `deb https://packages.microsoft.com/repos/code stable main`) e o endereço https:// ou o ficheiro da chave de assinatura. Para um PPA do Ubuntu basta escrever `ppa:utilizador/nome`: a chave é obtida automaticamente.
- As fontes juntadas pelo utilizador ou por outros programas podem ser apagadas: a chave de assinatura é apagada com elas, se nenhuma outra fonte a usar. O botão *Chave…* substitui a chave de uma fonte (por exemplo, quando a actualização diz que a chave falta).
- O botão *Actualizar Fontes de Software*, sempre à vista na barra do título do Gestor, actualiza as listas de pacotes e a lista de programas do Gestor. O LogBeamOS faz o mesmo automaticamente uma vez por dia, meia hora depois de ligar o computador (nunca numa ligação de dados móveis). Uma fonte que falhe aparece a vermelho, com o motivo.

### O Snap permanece desactivado no LogBeamOS

O LogBeamOS não inclui o Snap, o sistema de distribuição de software da Canonical, e impede que o gestor de pacotes apt o instale de forma indirecta. Trata-se de uma opção deliberada do projecto, e não de uma limitação técnica, fundamentada nos princípios que orientam o LogBeamOS: previsibilidade, transparência e adequação ao uso em radioamadorismo.

#### Fundamentos da decisão

**Um único mecanismo de actualização.** No LogBeamOS, todas as actualizações do sistema e dos programas passam pelo Actualizar LogBeamOS, que apresenta previamente o que irá ser alterado e aguarda a confirmação do utilizador. O serviço `snapd`, pelo contrário, descarrega e instala novas versões de forma autónoma, em segundo plano, sem qualquer intervenção. A coexistência dos dois mecanismos retiraria ao utilizador o controlo sobre o seu próprio sistema.

**Uma loja fechada e exclusiva.** O servidor da Snap Store é software proprietário e apenas a Canonical o pode operar; não é possível manter um repositório próprio nem auditar o que nele é publicado. O LogBeamOS privilegia o Flatpak, cuja loja de referência, o Flathub, é de código aberto e admite repositórios independentes, à semelhança do repositório apt do próprio LogBeamOS.

**Instalações não solicitadas.** Quando o `snapd` está presente, determinados pacotes `.deb` do Ubuntu, nomeadamente o Chromium, o Firefox e o Thunderbird, instalam, sem o declarar, a respectiva versão em Snap. No LogBeamOS, o Firefox e o Thunderbird são fornecidos em formato `.deb`, a partir do repositório do sistema.

**Compatibilidade com o equipamento de rádio.** Os Snaps são executados num isolamento mais restritivo do que o dos Flatpaks: o acesso às portas série USB, de que depende o controlo CAT dos transceptores, exige interfaces que, num computador comum, não se encontram disponíveis. Um programa de rádio distribuído em Snap poderá, por isso, não comunicar com o rádio. Nos Flatpaks incluídos no LogBeamOS, as permissões necessárias estão previamente configuradas.

**Desempenho e integração.** Cada Snap constitui um sistema de ficheiros montado em separado, com arranque mais lento, conservação de versões anteriores em disco e uma integração imperfeita com o tema, os ícones e os tipos de letra do ambiente de trabalho.

**Coerência com as ferramentas do LogBeamOS.** O Gestor de Programas, o Actualizar LogBeamOS e o LogBeamOS Mobility não contemplam o formato Snap.

Os programas disponíveis em Snap encontram-se, na sua generalidade, acessíveis no LogBeamOS através do Gestor de Programas, em Flatpak ou em `.deb`.

#### Activação por iniciativa do utilizador

O utilizador que, ainda assim, pretenda recorrer ao Snap pode activá-lo: para tal, deverá remover o ficheiro `/etc/apt/preferences.d/nosnap.pref` e instalar o pacote `snapd`. A partir desse momento, o `snapd` passará a actualizar-se a si próprio e aos Snaps instalados, à margem do Actualizar LogBeamOS. O projecto LogBeamOS não garante o funcionamento dos programas instalados por esta via nem presta apoio a problemas dela decorrentes: a responsabilidade pela activação, e pelas suas consequências, cabe inteiramente a quem a efectua.

## 5. Actualizar

- O **Actualizar LogBeamOS** mostra os programas de rádio e o sistema operativo, com a versão instalada, a disponível e o tamanho a descarregar.
- O **LogBeamOS Update** (este Actualizar, o **Rádio e Equipamento** e este manual), o **LogBeamLink** e o **LogBeam Uplink** também se actualizam aqui. Vêm do repositório do LogBeamOS em logbeam.org, que é assinado. A versão do LogBeamOS e a do LogBeamOS Update aparecem no topo da janela.
- Também actualiza as aplicações Flatpak e as extensões do Cinnamon. No LogBeamOS instalado no disco, retira os kernels antigos: ficam o que está em uso e o mais recente.
- Cada versão nova do LogBeamOS chega também por aqui, sem ser preciso reinstalar. Só o que faz parte do arranque da pen exige gravá-la de novo. As novidades de cada versão estão em [logbeam.org/logbeamos/novidades](https://logbeam.org/logbeamos/novidades/).
- A lista tem dois grupos: *Programas de rádio* e *Sistema operativo* (os pacotes do sistema, o Flatpak e as extensões do Cinnamon). Marque o que quer actualizar; os *Pacotes do sistema* abrem-se na seta e cada pacote também se escolhe. Atalhos: *Rádio*, *Sistema*, *Tudo*, *Nada*.
- Carregue em *Actualizar os marcados*. Durante a actualização é mostrado o que está a ser descarregado, os MB, a velocidade e o tempo que falta.
- Se for instalado um novo kernel do Linux, no fim é dito qual é: reinicie o computador assim que possível.
- Depois de uma actualização do LogBeamOS, abre uma janela com o que há de novo e o que foi corrigido. Se não a viu, abre na entrada seguinte na sessão.
- O N1MM+, o Log4OM e o GridTracker2 actualizam-se sozinhos.
- Na pen não é pedida password; no LogBeamOS instalado, é pedida a do utilizador.
- Dez minutos depois de entrar na sessão, se houver actualizações, aparece um aviso. Enquanto a sessão estiver aberta, o aviso repete-se uma vez por dia (nunca numa ligação de dados móveis).

## 6. O mesmo ambiente no PC e na pen (LogBeamOS Mobility)

Quem tem o LogBeamOS instalado no PC de casa e leva a pen do LogBeamOS para fora (em portátil, numa activação, no radioclube) passa a ter nos dois o mesmo ambiente: as definições dos programas, os logbooks e os documentos.

O que se faz fora chega ao PC no regresso, e o que muda no PC vai para a pen antes de sair.

**Onde funciona:** no LogBeamOS instalado no PC, com a pen do LogBeamOS ligada. Se se arrancar pela pen, não sincroniza e pede para arrancar o LogBeamOS instalado no PC.

**Como funciona:** a janela mostra a lista dos programas, cada um com o que mudou desde a última sincronização: no PC, na pen ou nos dois dispositivos. Marcam-se os programas a sincronizar (por exemplo, o N1MM+ sim e o WSJT-X não), e a escolha fica guardada para a vez seguinte. Se o mesmo ficheiro mudou no PC e na pen, escolhe-se qual fica, e o outro é guardado numa cópia de segurança.

**Os QSOs não se perdem:** no WSJT-X, JTDX, JS8Call, Fldigi, N1MM+, Log4OM, Not1MM, CQRLOG e KLog, os logbooks não são copiados um por cima do outro, juntam-se. Os QSOs novos de cada dispositivo passam para o outro, e um QSO apagado num dispositivo é apagado também no outro.

### Ao sincronizar

- O LogBeamOS Mobility só reconhece pens do LogBeamOS. Uma pen que nunca arrancou tem de arrancar uma vez antes, para criar a parte onde guarda os dados.
- No LogBeamOS instalado, a partição dos dados da pen não abre sozinha quando se liga a pen: só o LogBeamOS Mobility a abre.
- Os programas têm de estar fechados no PC, incluindo o LogBeam Uplink.
- Ao carregar em *Continuar*, é pedida a password do utilizador do PC; se os dados da pen estiverem protegidos por password, é pedida também a da pen.
- Na coluna *Definições e dados*, cada linha diz *Iguais*, *Mudou no PC*, *Mudou na pen* ou *Mudou nos dois dispositivos*. Marque os programas que quer sincronizar e carregue em *Sincronizar*.
- Durante a sincronização, a barra mostra o programa (por exemplo, *2 de 5*), os MB já copiados, a percentagem e o tempo que falta, aproximado.
- Quando o mesmo ficheiro mudou nos dois dispositivos, a linha aparece desmarcada: escolha *Fica o do PC* ou *Fica o da pen*.
- Antes de substituir ou apagar um ficheiro, é guardada uma cópia em `~/.local/share/logbeamos/mobility/backups`, no dispositivo onde o ficheiro é substituído ou apagado. Ficam as cópias das 5 últimas sincronizações.
- A primeira sincronização emparelha o PC e a pen. Se a pen nunca tiver sido sincronizada com o PC, ou tiver sido sincronizada com outro PC, é pedida confirmação.
- Os nomes de utilizador do PC e da pen podem ser diferentes: os caminhos das pastas são acertados ao copiar.
- No PC, uma ligação simbólica para uma pasta (por exemplo, noutro disco) é seguida, e o que está nessa pasta é sincronizado. As outras ligações simbólicas que apontam para fora da pasta pessoal não são sincronizadas: ficam só no dispositivo onde estão.
- O Firefox e o TQSL (que tem o certificado e a chave do LoTW) vêm desmarcados: marque-os se os quiser levar na pen.
- Ao abrir a pen, a janela vê sozinha o que a pen tem para actualizar e diz-o numa linha: *A pen tem actualizações: …* ou *A pen está actualizada*. Se a pen tiver um LogBeamOS Update mais antigo do que o PC, a janela avisa: carregue em *Actualizar a pen* antes de sincronizar. Escolha o que actualizar: *LogBeamOS e programas de rádio* (minutos) e, se quiser, também o *Sistema operativo* (numa pen pode demorar mais de uma hora). A pen é actualizada pela Internet do PC (o kernel e o arranque da pen não mudam). Só funciona numa pen já sincronizada com o PC; não a retire até ao fim.
- No fim, a pen é desligada: espere pela mensagem *Pode retirar a pen* antes de a retirar.

## 7. EchoLink (LogBeamLink)

O **LogBeamLink** é o cliente EchoLink® do LogBeamOS: liga-se a estações, repetidores, links e conferências EchoLink pela Internet, com o microfone e o altifalante do computador.

1. É preciso um indicativo validado na rede EchoLink, em [echolink.org](https://www.echolink.org).
2. Abra o **LogBeamLink** na pasta **Programas Radioamador** ou no menu, no grupo *Rádio Amador*. No primeiro arranque abrem as *Definições*: no separador *Estação*, indique o indicativo pessoal (sem -L nem -R), a password do EchoLink, o nome e a localização. A password vai cifrada para o directório do EchoLink, nunca em claro.
3. No separador *Ligação à Internet*, escolha *Directa* se as portas UDP 5198 e 5199 estiverem abertas no router; caso contrário, ou com Starlink ou rede móvel, escolha *Proxy automático*.
4. Faça duplo clique numa estação da lista, ou indique o número do nó e carregue em *Ligar*. Para falar, use o botão *PTT* ou a barra de espaços.

- Tem favoritos, alarmes quando uma estação entra, histórico (com exportação para ADIF), agenda de redes, países por continente e no mapa, gravação e redução de ruído do som recebido.
- Faz parte do LogBeamOS e actualiza-se pelo *Actualizar LogBeamOS*, como os outros programas de rádio. O manual completo está em [logbeam.org/logbeamlink/manual](https://logbeam.org/logbeamlink/manual/).
- O **Qtel**, o cliente EchoLink das versões anteriores, passa a ser um programa a pedido. Se nunca foi usado (sem indicativo nas definições do Qtel), é removido ao actualizar para esta versão; o ícone fica e, ao carregar nele, é perguntado se quer instalá-lo.

> EchoLink® é uma marca registada da Synergenix Interactive, LLC. O LogBeamLink não tem ligação à Synergenix nem é aprovado por ela.

## 8. Instalar ao lado do Windows

### Antes, no Windows

1. **Copie os seus dados.**
2. **Corra o "Preparar o Windows.cmd"** com o botão direito → *Executar como administrador*. Está na raiz da ISO: no Windows, faça duplo clique no ficheiro ISO para a abrir. Desliga o arranque rápido e, se o disco C: estiver encriptado, começa a desencriptação; antes de instalar, espere que a percentagem encriptada chegue a 0 %. Também se pode fazer à mão: *Antes de instalar*.

### Instalar

3. Arranque pela pen e abra *Instalar LogBeamOS*. No tipo de instalação, escolha instalar ao lado do Windows e arraste a divisória para dar ao LogBeamOS pelo menos 50 GB; o instalador não aceita menos.
4. Depois, ao ligar o computador, aparece durante 10 segundos um menu com o LogBeamOS e o Windows. É lembrada a última escolha.

### Retirar o LogBeamOS

5. No Windows, numa consola de administrador: `bcdedit /set {fwbootmgr} displayorder {bootmgr} /addfirst`. O computador passa a arrancar directamente no Windows.
6. Gestão de Discos: apague as partições do LogBeamOS (as que estão a seguir ao C: e não têm letra; nunca a partição EFI nem a de recuperação). Depois, botão direito no C: → *Expandir volume*.
7. Opcional, para apagar também o arranque do LogBeamOS, na mesma consola:
   - `bcdedit /enum firmware` mostra as entradas de arranque; apague as que têm `\EFI\ubuntu` no caminho com `bcdedit /delete {identificador}`;
   - `mountvol S: /S` e `rmdir /S /Q S:\EFI\ubuntu`;
   - se existir `S:\EFI\Boot\fbx64.efi`, o instalador trocou o arranque de recurso do disco: `copy /Y S:\EFI\Microsoft\Boot\bootmgfw.efi S:\EFI\Boot\bootx64.efi` e `del S:\EFI\Boot\fbx64.efi S:\EFI\Boot\mmx64.efi`;
   - no fim, `mountvol S: /D`.

## 9. Problemas comuns

**A pen não arranca: "Unable to find a medium containing a live file system"**  
Retire a pen, espere 5 segundos, volte a ligá-la e arranque de novo.

**O Windows pede para formatar a pen**  
Cancele sempre. É a parte da pen onde ficam os seus dados do LogBeamOS, que o Windows não sabe ler.

**Um programa ficou preso**  
Abra o Monitor do sistema (ícone na barra), separador *Processos*, botão direito no programa → *Terminar*.

**O ambiente de trabalho foi abaixo ("modo de recurso")**  
Carregue em Ctrl+Alt+Esc para o reiniciar, ou termine a sessão e volte a entrar.

**O rádio não responde ao CAT**  
No Rádio e Equipamento, confirme o modelo e use a velocidade *Automática*; confirme que o CAT está ligado no menu do rádio e feche os programas que estejam a usar a porta.

**N1MM+: "The given port name is invalid… not a serial port" ou "Radio … is not responding"**  
A porta COM escolhida no N1MM+ não é a do cabo do rádio. No Rádio e Equipamento, carregue em *Configurar os programas…* e escolha como o N1MM+ usa o rádio: a porta certa é escrita no N1MM+. A COM de cada cabo aparece no Rádio e Equipamento ("no N1MM+ e no Log4OM: COM…").

**O LogBeam Uplink avisa "a porta 2333 está ocupada por outro programa"**  
Normalmente é o WaveLogGate, que também recebe QSOs nessa porta. O LogBeamOS passa o WaveLogGate para a porta 2335 ao entrar na sessão; se a voltou a pôr em 2333, mude-a no WaveLogGate: *Configuration* → *Advanced* → *UDP Port* 2335 → *Save*. Depois feche e abra o LogBeam Uplink. Se algum programa enviava QSOs para o WaveLogGate, mude nele a porta de destino para 2335.

**WaveLogGate: "HTTPS/WSS require a trusted certificate"**  
O LogBeamOS põe o certificado do WaveLogGate no Firefox sozinho, sem password, logo que o WaveLogGate o cria: não é preciso carregar em *Install Certificate*. Se o aviso continuar, feche o WaveLogGate e abra-o de novo.

**Sem som do rádio no WSJT-X ou no Direwolf**  
No Rádio e Equipamento → *Configurar os programas…*, escolha o som do rádio.

**O Direwolf fecha-se logo**  
A janela fica aberta com a explicação. A configuração está no ficheiro `direwolf.conf` da pasta pessoal.

## 10. Relatar um problema

Quando alguma coisa falhar, um relato com estes três passos chega para se perceber o que aconteceu.

1. **Anote o que aconteceu:** o que estava a fazer, o que esperava e o que apareceu. Se houver uma mensagem de erro, copie o texto ou fotografe o ecrã (tecla *PrtSc*).
2. **Crie o relatório de diagnóstico** logo a seguir à falha, antes de reiniciar: no menu, *Relatório de diagnóstico*; ou, num terminal, `logbeamos-diagnostico`. Fica um ficheiro de texto no ambiente de trabalho. Se o computador bloqueou e teve de ser reiniciado, use `logbeamos-diagnostico --anterior`, que junta também os erros do arranque anterior.
3. **Envie o relato** com o ficheiro em anexo: em [github.com/octaviofilipepereira/LogBeamOS](https://github.com/octaviofilipepereira/LogBeamOS/issues/new/choose), separador *Issues* (é precisa uma conta do GitHub, gratuita).

> O relatório não contém passwords nem chaves, e o nome do utilizador, o nome do computador e os endereços de rede são retirados. Contém as versões, o modelo do computador, os aparelhos USB ligados, a configuração do rádio em cada programa e os avisos e erros do sistema. Pode lê-lo antes de o enviar.
