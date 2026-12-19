---
titel: Installation av Manjaro
kurs: extra
moment: manjaro-linux
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [manjaro, linux, installation, dual-boot, uefi, eduroam]
licens: CC-BY-NC-SA-4.0
---

# Installation av Manjaro

_Extra · Manjaro Linux · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Guiden visar hur du installerar Manjaro Linux bredvid Windows på skoldatorn, så att du kan välja operativsystem när datorn startar (dual boot). Stegen för BIOS gäller skolans Acer-datorer.

## Att tänka på

**Aktivera inte BitLocker i Windows!** När du ändrar inställningarna i BIOS kan Windows annars kräva BitLockers återställningsnyckel för att starta.[^bitlocker]

Syftet är i första hand att få igång en dator med de program du behöver i kurserna. Du behöver inte förstå alla steg i installationen. Det är ändå nyttigt att vara delaktig och få en första inblick i processen. Mycket av det som verkar obegripligt nu kommer du att förstå längre fram i utbildningen.

## Installera och konfigurera Windows

### Installera Windows

Hoppa över avsnittet om Windows redan är installerat.

När du startar datorn första gången börjar installationen av Windows. Alla steg beskrivs inte här.

- Välj personligt och privat bruk.
- Logga in med det konto som läraren anger och välj begränsad upplevelse. Nyare versioner av Windows 11 kräver internetanslutning och ett Microsoft-konto.[^lokalt-konto]
- Välj det nedersta alternativet vid samtliga val.
- När du ska skapa ett Acer-konto klickar du bara på **Nästa** utan att fylla i något.

### Förbered disken för Manjaro

1. Högerklicka på Start-knappen och välj **Diskhantering**.
2. Högerklicka på (C:) och välj **Krymp volym…**

   ![Diskhantering med snabbmenyn för enhet C: öppen och alternativet Krymp volym markerat.](../.img/manjaro-linux/installation-av-manjaro-krymp-volym.png)

3. Ange hur mycket utrymme Linux ska få. Det ska vara minst 60 GB, men 80 GB rekommenderas eftersom du också behöver utrymme i Windows för andra ämnen. Fältet **Diskutrymme som ska krympas** anges i MB, så räkna antal GB × 1024. 80 GB blir 80 × 1024 = 81920 MB.

   ![Dialogrutan Krymp C: med fältet Diskutrymme som ska krympas.](../.img/manjaro-linux/installation-av-manjaro-krymp-dialog.png)

   Efteråt finns ett område som är markerat **Inte allokerat**. På bilden har 128 GB krympts.

   ![Diskhantering där disken har ett oallokerat område på 128 GB mellan C: och återställningspartitionen.](../.img/manjaro-linux/installation-av-manjaro-oallokerat.png)

4. Tryck **Windows + R** och skriv `msconfig`. Klicka på **OK**.
5. Öppna fliken **Systemstart** och markera **Felsäker start**. Klicka på **OK**. Windows ska starta i felsäkert läge efter ändringarna i BIOS.[^felsaker]

   ![Systemkonfiguration med fliken Systemstart öppen och Felsäker start markerad.](../.img/manjaro-linux/installation-av-manjaro-felsaker-start.png)

6. Starta om datorn och håll ned **F2** för att öppna BIOS. I BIOS fungerar bara tangentbordet.
7. Gå till menyn **Security** med piltangenterna. Välj **Set Supervisor Password** och ange lösenordet `1234`. Det behövs för att fler inställningar ska gå att ändra.

   Går inställningarna nedan inte att ändra sparar du med **F10**. Datorn startar då om. Tryck **F2** upprepade gånger för att öppna BIOS igen.

8. Gå till menyn **Main** och ändra:
   - **F12 Boot Menu** till **Enabled**.
   - **Fast Boot** till **Disabled**.
   - **SATA Mode** till **AHCI**. Tryck **Ctrl + S** för att visa inställningen. Den finns bara på vissa datorer.
9. Gå till menyn **Boot** och ändra **Secure Boot** till **Disabled**.[^secure-boot]
10. Tryck **F10** för att spara och avsluta. Windows startar nu i felsäkert läge.
11. Tryck **Windows + R** och skriv `msconfig`. Klicka på **OK**. Öppna fliken **Systemstart** och avmarkera **Felsäker start**.

## Installera Manjaro

Du behöver ett USB-minne med Manjaro. Hur du skapar ett finns under [Läs mer](README.md#läs-mer).

1. Sätt i USB-minnet.
2. Starta om datorn och håll ned **F12** för att öppna startmenyn.
3. Välj USB-minnet, **USB HDD: …**
4. Anslut till wifi.
5. Starta installationen. De första stegen är självklara fram till **Partitioner**.
6. Välj **Manuell partitionering**.

   ![Installationsprogrammets steg Partitioner med Manuell partitionering vald.](../.img/manjaro-linux/installation-av-manjaro-manuell-partitionering.png)

### EFI-partitionen

1. Markera EFI-partitionen. Den har filsystemet FAT32 och är 100 MiB.

   ![Partitionslistan där EFI-partitionen /dev/nvme0n1p1 med FAT32 är markerad.](../.img/manjaro-linux/installation-av-manjaro-efi-partition.png)

2. Klicka på **Ändra** och ange:
   - **Monteringspunkt:** `/boot/efi`
   - **Flaggor:** `boot`

   ![Dialogrutan för att ändra EFI-partitionen med monteringspunkten /boot/efi och flaggan boot.](../.img/manjaro-linux/installation-av-manjaro-efi-andra.png)

3. Klicka på **OK**.

Formatera inte EFI-partitionen. Den innehåller Windows startprogram.

### Swappartitionen

1. Markera **Ledigt utrymme** och klicka på **Skapa**.

   ![Partitionslistan med Ledigt utrymme markerat.](../.img/manjaro-linux/installation-av-manjaro-ledigt-utrymme.png)

2. Ange:
   - **Storlek:** `4096 MiB`
   - **Filsystem:** `linuxswap`
   - **Flaggor:** `swap` (syns inte på bilden)

   ![Dialogrutan Skapa en partition med storleken 4096 MiB och filsystemet linuxswap.](../.img/manjaro-linux/installation-av-manjaro-swap.png)

3. Klicka på **OK**.

### Rotpartitionen

Rotpartitionen är den del av disken där Linux filsystem finns.

1. Markera **Ledigt utrymme** igen och klicka på **Skapa**.

   ![Partitionslistan med det återstående lediga utrymmet markerat.](../.img/manjaro-linux/installation-av-manjaro-ledigt-utrymme-root.png)

2. Ange:
   - **Storlek:** det förvalda värdet
   - **Filsystem:** `ext4`
   - **Monteringspunkt:** `/`
   - **Flaggor:** `root` (syns inte på bilden)

   ![Dialogrutan Skapa en partition med filsystemet ext4 och monteringspunkten /.](../.img/manjaro-linux/installation-av-manjaro-root.png)

3. Klicka på **OK**.

### Användare

1. Klicka på **Nästa** och fyll i dina inloggningsuppgifter. Markera **Använd samma lösenord för administratörskontot**.

   ![Steget Användare med namn, inloggningsnamn, datornamn och lösenord ifyllda.](../.img/manjaro-linux/installation-av-manjaro-anvandare.png)

2. Slutför installationen. Starta om datorn och ta ut USB-minnet. Håll ned **F12** för att öppna startmenyn.
3. Starta Manjaro och kontrollera att allt fungerar.

Nu kan du välja mellan Windows och Linux när datorn startar.

## Inställningar direkt efter installationen

Öppna **Systeminställningar** och välj **Landsinställningar → Datum och tid**. Markera **Ställ in datum och tid automatiskt**.

## När du kommer hem

### Uppdatera datorn

Uppdateringen kan ta tid. Öppna **Terminal** och välj först de speglar (servrar) som är uppdaterade och snabbast:[^speglar]

```sh
sudo pacman-mirrors --fasttrack 5
```

Skriv ditt lösenord. Markören rör sig inte medan du skriver.

Uppdatera sedan alla program:[^systempaket]

```sh
sudo pacman -Syyu
```

Du kan också uppdatera med **Lägg till/Ta bort programvara**, eller via uppdateringsikonen i panelen.

### Stäng av inklistring med mittenklick

Ett mittenklick, till exempel med tre fingrar på styrplattan, klistrar in den markerade texten. Det kan vara störande. I KDE Plasma stänger du av det i **Systeminställningar → Allmänt beteende**: avmarkera alternativet att mittenklick klistrar in markerad text. Logga sedan ut och in igen.[^mittenklick]

### Anslut till eduroam

1. Gå till 🌐 [eps.skola.engelholm.se](https://eps.skola.engelholm.se/) (nås från skolans nät) och hämta användarnamn och lösenord för eduroam. Spara uppgifterna.

   ![Sidan där användaridentitet och lösenord för eduroam visas.](../.img/manjaro-linux/installation-av-manjaro-eduroam-uppgifter.png)

2. Gå till 🌐 [cat.eduroam.org](https://cat.eduroam.org/) och klicka på **Click here to download your eduroam® installer**.
3. Sök efter Ängelholms kommun och klicka på den stora knappen för att ladda ned installationsprogrammet.

   ![eduroam CAT med Ängelholms kommun vald och knappen för att ladda ned installationsprogrammet.](../.img/manjaro-linux/installation-av-manjaro-eduroam-cat.png)

4. Öppna terminalen och gå till mappen där filen sparades. Kör sedan filen:

   ```sh
   cd ~/Hämtningar
   python eduroam-linux-Angelholms_kommun-Personal_och_elever.py
   ```

   Filnamnet och mappen kan skilja sig åt. Kontrollera dem med `ls`.

5. Ange användaridentiteten från steg 1 när installationsprogrammet frågar efter den.
6. Öppna **Systeminställningar → Nätverk → Anslutningar** och markera **eduroam**. Skriv `sp@skola.engelholm.se` i fältet **Anonym identitet** på fliken **WIFI-säkerhet**.

   ![Anslutningsinställningarna för eduroam med fältet Anonym identitet markerat.](../.img/manjaro-linux/installation-av-manjaro-eduroam-identitet.png)

### Installera Java och Eclipse

Java-utvecklingsmiljön (JDK) och Eclipse installeras enligt [Introduktion till Programmering 1](../../programmering-1/01-introduktion/introduktion-till-programmering.md#installera-java-development-kit-jdk).[^openjdk]

Eclipse finns i AUR, som du först aktiverar i **Lägg till/Ta bort programvara**:

1. Öppna **Inställningar** från menyn (☰) uppe till höger.
2. Välj **Tredje part** och aktivera **AUR**.

   ![Inställningarna för tredjepartsprogram med stöd för AUR, Flatpak och Snap aktiverat.](../.img/manjaro-linux/installation-av-manjaro-aur.png)

3. Stäng programmet och öppna det igen. Sök efter och installera `eclipse-java-bin`.[^aur]

## Installera om Linux

Om du vill installera om Linux tar du först bort Linux startpost från EFI-partitionen. Starta sedan från USB-minnet och följ [Installera Manjaro](#installera-manjaro) igen.

### Ta bort startposten från EFI-partitionen

1. Tryck **Windows + X** och välj **Terminal (administratör)**. Kör sedan:

   ```powershell
   bcdedit /enum firmware
   ```

2. Leta upp posten för Manjaro. Den har sökvägen `\EFI\Manjaro\grubx64.efi`.

   ![Utdata från bcdedit där posten för Manjaro och dess identifierare är markerade.](../.img/manjaro-linux/installation-av-manjaro-bcdedit.png)

3. Kopiera värdet för `identifier` och ta bort posten. Med identifieraren på bilden blir kommandot:

   ```powershell
   bcdedit /delete "{9dad17fa-fc0d-11eb-84f4-806e6f6e6963}"
   ```

## Problem och lösningar

### Klockan visar fel i Windows eller Linux

Windows utgår från att datorns hårdvaruklocka går efter lokal tid, medan Linux utgår från UTC. Därför visar ofta det ena systemet fel tid efter att du har använt det andra. 🌐 [Fix Time Differences in Ubuntu & Windows Dual Boot](https://itsfoss.com/wrong-time-dual-boot/) visar hur du får båda systemen att räkna likadant, till exempel med:[^rtc]

```sh
timedatectl set-local-rtc 1 --adjust-system-clock
```

### BIOS fryser när du trycker F2

Filmen 🎞️ [Windows 10 - Repair EFI Partition](https://www.youtube.com/watch?v=l_I4K2-Rr_Y) visar hur du återställer EFI-partitionen, vilket kan lösa problemet.

### Manjaro startar inte

Det händer ibland efter en Windows-uppdatering.

#### Lösning 1: Återställ BIOS-inställningarna

Windows-uppdateringar kan ändra BIOS-inställningarna.

1. Tryck **Windows + X** och välj **Terminal (administratör)**. Kör sedan:

   ```powershell
   bcdedit /set safeboot minimal
   ```

2. Starta om och gör om stegen i BIOS från [Förbered disken för Manjaro](#förbered-disken-för-manjaro), steg 6–10.
3. När Windows har startat i felsäkert läge öppnar du **Terminal (administratör)** och kör:

   ```powershell
   bcdedit /deletevalue safeboot
   ```

4. Starta om och kontrollera att allt fungerar.

#### Lösning 2: Installera om startprogrammet GRUB

Använd lösningen när Manjaro inte längre finns som alternativ i BIOS. Kontrollera först BIOS-inställningarna enligt lösning 1.

1. Starta datorn från ett USB-minne med Manjaro.
2. Anslut till internet.
3. Lägg till svensk tangentbordslayout i **Systeminställningar → Tangentbord** och flytta den överst.
4. Öppna terminalen. Visa diskens partitioner, så att du kan kontrollera att rätt partitioner monteras i nästa steg:

   ```sh
   lsblk -o PATH,PTTYPE,PARTTYPE,FSTYPE,PARTTYPENAME
   ```

5. Gå in i den installerade Manjaro-miljön:

   ```sh
   sudo manjaro-chroot -a
   ```

6. Installera om GRUB och uppdatera startmenyn:[^grub]

   ```sh
   grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=manjaro --recheck
   update-grub
   ```

7. Skriv `exit` och starta om datorn. Ta sedan ut USB-minnet.

### Windows startar långsamt efter ny Linux-installation

Om du installerar en annan Linuxdistribution ska du först ta bort den gamla startposten från EFI-partitionen; se [Ta bort startposten från EFI-partitionen](#ta-bort-startposten-från-efi-partitionen). Det går också att återställa EFI-partitionen enligt filmen under [BIOS fryser när du trycker F2](#bios-fryser-när-du-trycker-f2).

## Läs mer

Fler filmer och länkar för gruppen finns under [`Läs mer`](README.md#läs-mer) i gruppens `README.md`.

### Filmer

- 🎞️ [Manjaro: dual boot with Windows 10](https://www.youtube.com/watch?v=bpmYrZHNfx0): Installation av Manjaro bredvid Windows, som guiden delvis bygger på. Filmen skapar ingen swappartition.

### Externa resurser

- 🌐 [Things to do after installing Manjaro](https://www.fosslinux.com/46741/things-to-do-after-installing-manjaro.htm): Fler inställningar och program att lägga till efter installationen.
- 📖 [Restore the GRUB Bootloader](https://wiki.manjaro.org/index.php?title=GRUB/Restore_the_GRUB_Bootloader): Manjaro-wikins instruktioner för att reparera startprogrammet.

[^lokalt-konto]: Tidigare skulle du välja ett lokalt konto (offlinekonto), som gick att skapa när datorn saknade internetanslutning. Microsoft har tagit bort flera genvägar för att skapa lokala konton under installationen av Windows 11, så tillvägagångssättet ändras mellan versioner. I förhandsversioner från oktober 2025 tar Microsoft bort de kända sätten att skapa ett lokalt konto under installationen och kräver internetanslutning och ett Microsoft-konto. Se 🌐 [Windows Insider-bloggen om version 26220.6772](https://blogs.windows.com/windows-insider/2025/10/06/announcing-windows-11-insider-preview-build-26220-6772-dev-channel/).

[^bitlocker]: Windows kontrollerar startmiljön och ber om återställningsnyckeln om den ändras, till exempel när Secure Boot stängs av. 📖 [Microsoft om BitLockers återställning](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview).

[^felsaker]: Windows behöver starta i felsäkert läge en gång efter att **SATA Mode** har ändrats till AHCI. Annars kan Windows sakna rätt drivrutin och inte starta.

[^secure-boot]: Manjaro stöder inte Secure Boot utan extra konfiguration. 📖 [Manjaro-wikin om UEFI](https://wiki.manjaro.org/index.php?title=UEFI_-_Install_Guide).

[^speglar]: Siffran anger hur många speglar som väljs. Den ursprungliga guiden använde kortformen `pacman-mirrors -f` utan siffra, som inte garanterar att speglarna är uppdaterade. 📖 [Manjaro-wikin om pacman-mirrors](https://wiki.manjaro.org/index.php?title=Pacman-mirrors).

[^systempaket]: Frivillig fördjupning: pacman är pakethanteraren i Manjaro och Arch Linux och installerar program för hela systemet. Manjaros grafiska programhanterare Pamac använder samma paketkällor och kan även hämta program från 📖⭐ [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), där användare delar byggskript. Andra system har egna pakethanterare, till exempel apt i Debian och Ubuntu, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. 🌐⭐ [Flatpak](https://flatpak.org/) installerar program som fungerar i de flesta Linuxdistributioner. Se 📖⭐ [pacman i Arch-wikin](https://wiki.archlinux.org/title/Pacman).

[^mittenklick]: Tidigare guider ändrade knappmappningen för styrplattan i en Xorg-konfigurationsfil, `/etc/X11/xorg.conf.d/30-touchpad.conf`. Det fungerar bara i en X11-session, och Plasma använder numera Wayland som standard. Vissa program, till exempel X11-program som körs via XWayland, kan fortfarande klistra in. 🌐 [KDE-forumet om inställningen](https://discuss.kde.org/t/middle-click-paste-setting-where-is-it/40721).

[^openjdk]: Den ursprungliga guiden installerade flera OpenJDK-paket på en gång med `pacman`. I dag räcker ett JDK-paket, som även innehåller körmiljön.

[^aur]: AUR innehåller paket som användare har bidragit med och som inte granskas av Manjaro. 📖 [Manjaro-wikin om AUR](https://wiki.manjaro.org/index.php?title=Arch_User_Repository).

[^rtc]: Kommandot får Linux att använda lokal tid i hårdvaruklockan, precis som Windows. Det är enklast, men Linux varnar för det eftersom sommartidsomställningar då kan bli fel. Alternativet är att få Windows att använda UTC, vilket kräver en ändring i registret. Se 📖 [Arch-wikin om tidsstandard](https://wiki.archlinux.org/title/System_time#Time_standard).

[^grub]: Den ursprungliga guiden hade även alternativen `--no-rs-codes` och `--verbose`. `--no-rs-codes` gäller bara BIOS-installationer och påverkar inte UEFI. 📖 [Manjaro-wikin om GRUB](https://wiki.manjaro.org/index.php?title=GRUB/Restore_the_GRUB_Bootloader).
