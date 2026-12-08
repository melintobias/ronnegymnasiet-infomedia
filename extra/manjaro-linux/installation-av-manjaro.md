## Att tänka på

Eller mer konkret, att inte tänka på.

**Installera inte BitLocker i Windows!**

Syftet med denna installation är i första hand att få igång en dator med den mjukvara ni behöver i kurserna. Syftet är **inte** att ni skall förstå alla moment som vi går igenom under installationen. Mycket kommer vara "hokus pokus".

Det är dock nyttig att vara delaktig i installationen och få en första inblick i processen. Delar av det "hokus pokus" betonade kommer vi att allt som utbildningen fortskrider att förstå.

Men inte idag.

## Installera och konfigurera Windows

Här är inte alla stegen med av platsskäl.

### Installation av Windows **(hoppa över om Windows redan är installerat)**

När du startar datorn börjar installationen av Windows.

- ***Undvik att koppla upp mot wifi under installationen***

- Välj för personligt och privat bruk.

- Välj offline-konto och därefter begränsad upplevelse. I nyare Windows installationer fungerar det inte att skapa ett anonymt offline-konto. Men om WiFi är avstängt går detta med lite trixande.

- Välj därefter det nedersta alternativet vid samtliga val.

- När du skall skapa Acer konto eller ID klickar du enbart på **Nästa** utan att fylla i något.\
  Om du är osäker, fråga.

### Förbered SDD i Windows för Manjaro-Linux

- Högerklicka på knappen med flaggan (nederst till vänster) och välj **Diskhantering**.

- Högerklicka på (C:) och välj **Krymp volym...**\
  ![](../.img/manjaro-linux/installation-av-manjaro-1.png)

- Skriv in hur många GB du vill allokera till Linux-systemet, dock minst 60 GB (61440). Jag valde 128 GB (131072) då jag kommer arbeta i Linux till största delen på denna dator. Helst ännu mer. Nu skall ni använda datorn i andra ämnen och kommer behöva utrymme för program och filer. Jag rekommenderar dock 80 GB (81920). Skriv in i rutan **Diskutrymme som ska krympas** = **antal GB x 1024**.\
  **Exempel** för 128 GB. 128 x 1024 = 131072\
  ![](../.img/manjaro-linux/installation-av-manjaro-2.png)

- För 128 GB kommer det se ut som nedan efteråt.\
  ![](../.img/manjaro-linux/installation-av-manjaro-3.png)

- Tryck **Windows + R** och skriv in **msconfig** i textrutan och tryck därefter på OK-knappen.\
  ![](../.img/manjaro-linux/installation-av-manjaro-4.png)

- Öppna fliken "Systemstart" och markera "Felsäker start" som bilden nedan visar.\
  ![](../.img/manjaro-linux/installation-av-manjaro-5.png)

- Öppna BIOS när datorn startar om genom att hålla nere tangenten **F2**.\
  OBS! I BIOS kan endast tangentbordet användas.

- Gå till menyalternativet **Security** med piltangenterna. Välj

  - **Set Supervisor Password**, välj lösenordet "**1234**". Vi gör detta för att få tillgång till fler alternativ.

  - Om Menyerna i punkterna nedan inte fungerar att ändra. Spara i så fall med **F10**. Nu startar datorn om. Tryck F2 regelbundet för att logga in i BIOS igen.

- Gå till menyalternativet **Main** med piltangenterna. Välj

  - **F12 Boot Menu**, sätt till **Enabled**.

  - **Fast Boot** till **Disabled**

  - tryck tangenterna **Ctrl + s** och sätt **SATA Mode** till **AHCI**. **Endast vissa datorer!**

- Gå till menyalternativet **Boot** med piltangenterna. Och välj

  - **Secure Boot** till **Disabled**.

- Tryck **F10** för att avsluta och spara.

- Nu startar Windows om i felsäkert läge.

- Tryck **Windows + R** och skriv in **msconfig** i textrutan och tryck därefter på OK-knappen.

- Öppna fliken "Systemstart" och **avmarkera** "Felsäker start"..

## Installation av Manjaro

- Sätt in USB-stickan med Manjaro.

- Starta om datorn och håll inne **F12** under uppstarten för att få upp boot-menyn.

- Välj alternativ **2. USB HDD: xxxxx**

- **Anslut till WiFi**

- **Starta installationen!** Första delen är uppenbar fram till **Partitioner**.

- Vid **Partitioner** välj **Manuell partitionering**.\
  ![](../.img/manjaro-linux/installation-av-manjaro-6.png)

- Välj EFI partitionen. Den har Fat32 och består av 100,0 MiB.\
  ![](../.img/manjaro-linux/installation-av-manjaro-7.png)

- Välj (knappen Ändra)

  - Monteringspunkt: /boot/efi

  - Flaggor: boot\
    ![](../.img/manjaro-linux/installation-av-manjaro-8.png)

  - Klicka på OK

- Markera partitionen **Ledigt utrymme**. Klicka på **Skapa**.\
  ![](../.img/manjaro-linux/installation-av-manjaro-9.png)

- Nu skapar vi **swap-partitionen**.

  - Storlek: **4096 MiB**

  - Filsystem: **linuxswap**

  - Flaggor: **swap** (syns inte på bilden)

![](../.img/manjaro-linux/installation-av-manjaro-10.png)

***Tryck OK!\***

- Välj åter partitionen med namnet **Ledigt utrymme** och klicka på knappen "Skapa".\
  ![](../.img/manjaro-linux/installation-av-manjaro-11.png)

![](../.img/manjaro-linux/installation-av-manjaro-12.png)

- Nu skapar vi r**oot-partitionen**, den del av "disken" där vårt filsystem finns.

  - Storlek: Det förvalda värdet

  - Filsystem: **ext4**

  - Monteringspunkt: **/**

  - Flaggor: **root** (syns inte på bilden)

***Tryck OK!***

- Klicka på nästa och fyll i dina inloggningsuppgifter. Välj **samma lösenord för administratörskontot**.\
  ![](../.img/manjaro-linux/installation-av-manjaro-13.png)

- Fortsätt och avsluta installationen. När det är klart tar startar du om datorn, tar ut USB-stickan och håller inne **F12** (boot-menyn).

- Boota/starta Manjaro för att testa att allt fungerar som det skall.

**Nu har du tillgång till både Windows och Linux på din dator.**

## Inställningar att göra direkt efter installation

**Alternativ:** [<u>https://www.fosslinux.com/46741/things-to-do-after-installing-manjaro.htm</u>](https://www.fosslinux.com/46741/things-to-do-after-installing-manjaro.htm)

Öppna ***Systeminställningar*** och välj **Landsinställningar/Datum och tid**.

Välj ***Ställ in datum och tid automatiskt***.

## När du kommer hem

### Uppdatera datorn

**OBS! Detta kan ta tid.**

Öppna **Terminal** och skriv in

|                            |
|----------------------------|
| **sudo pacman-mirrors -f** |

Du måste nu skriva in ditt lösenord till datorn. Tänk på att markören inte rör på sig under tiden du skriver in lösenordet.

Därefter skall datorns tillgängliga program uppdateras. Gör på samma sätt som ovan men med

|                       |
|-----------------------|
| **sudo pacman -Syyu** |

Därefter klickar du på ikonen på panelen som består av en cirkel med pil inuti. När programmet öppnas kan du uppdatera datorn.

### Ta bort mittenklick från musplattan

Enerverande när mittenklick på musplattan klistrar in.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>cd /etc/X11/xorg.conf.d</strong></p>
<p><strong>sudo nano 30-touchpad.conf</strong></p>
<p><strong>Section "InputClass"</strong></p>
<p><strong>Identifier "touchpad"</strong></p>
<p><strong>Driver "libinput"</strong></p>
<p><strong>MatchIsTouchpad "on"</strong></p>
<p><strong>Option "Tapping" "on"</strong></p>
<p><strong>Option "ButtonMapping" "1 1 3 4 5 6 7 0 0 0 0 0 0"</strong></p>
<p><strong>EndSection</strong></p></td>
</tr>
</tbody>
</table>

Ändra raden med "ButtonMapping" till de värden som anges ovan.

### Installera eduroam (WiFi)

1.  Gå till [<u>https://eps.skola.engelholm.se/</u>](https://eps.skola.engelholm.se/) och hämta användarnamn och lösen för eduroam. Spara uppgifterna!\
    ![](../.img/manjaro-linux/installation-av-manjaro-14.png)

2.  Gå till [<u>https://cat.eduroam.org/</u>](https://cat.eduroam.org/) för att hämta installatiomsprogrammet för Ängelholms kommun. Välj "Click here to download your eduroam® installer"

3.  I fönstret som öppnas söker du efter Ängelholms Kommun. Klicka på den stora knappen så laddas programmet ner,\
    ![](../.img/manjaro-linux/installation-av-manjaro-15.png)

4.  Öppna terminalen och gå till katalogen där programmet sparades. Skriv

|                                                                   |
|-------------------------------------------------------------------|
| **python eduroam-linux-Angelholms_kommun-Personal_och_elever.py** |

5.  Under installationen anger du användaridentiteten du fick under punkt 1.

6.  Gå in i programmet ***Systeminställningar***. Välj ***Nätverk/Anslutningar*** och markera **eduroam**. I rutan "Anonym Identitet" skriver du in "sp@skola.engelholm.se".

![](../.img/manjaro-linux/installation-av-manjaro-16.png)

### Installera OpenJava

Öppna **Terminal** och skriv in

|  |
|----|
| sudo pacman -S jre-openjdk-headless jre-openjdk jdk-openjdk openjdk-doc openjdk-src |

### Installera Eclipse

Öppna programmet **Lägg till/Ta bort program** och öppna **Inställningar** från menyn (☰) uppe till höger. Välj Tredje part och aktiver **AUR**, **Flatpack** och **Snap** som bilden visar.

![](../.img/manjaro-linux/installation-av-manjaro-17.png)

Stäng ner programmet och öppna igen. Sök och installera **eclipse-java-bin.**

## Ominstallation av Linux

Om du vill installera Linux på nytt på din dator behöver du först ta bort boot-filerna från EFI partitionen innan du installerar på nytt (se nedan). Därefter är det bara att boota från USB-stickan med Linux och följa guiden "Installation av Manjaro" ovan

#### Ta bort boot-filer från EFI-partitionen

- Tryck **Windows + x**. Välj **Terminal (administratör)** och skriv in

  - ***bcdedit /enum firmware***

och tryck därefter på Enter-knappen.

- Leta reda på rätt boot-filen. I mitt fall den gulmarkerade.\
  ![](../.img/manjaro-linux/installation-av-manjaro-18.png)

- Kopier "identifier" och skriv (i mitt fall)

  - bcdedit /delete "{9dad17fa-fc0d-11eb-84f4-806e6f6e6963}"

Tryck på enter så är den borta.

## Problem med lösningar

### Tiden i Windows och/eller Linux visar fel

Vanligt fel och beror på att Windows förutsätter att hårdvaruklocka är satt till lokal tid medans Linux antar att den är satt till UTF tid.

Lösning: [<u>https://itsfoss.com/wrong-time-dual-boot/</u>](https://itsfoss.com/wrong-time-dual-boot/)

### Bios fryser vid boot, F2

[<u>https://www.youtube.com/watch?v=l_I4K2-Rr_Y</u>](https://www.youtube.com/watch?v=l_I4K2-Rr_Y)

### Fixa problem med boot av Manjaro

Uppstår ibland efter att Windows uppdateras.

#### Lösning 1 Vanligaste problemet

- Tryck **Windows + x**. Välj **Windows PowerShell (administratör)** och skriv in

  - ***bcdedit /set safeboot minimal***

och tryck därefter på Enter-knappen.

- Öppna BIOS genom att starta om datorn och håll nere tangenten **F2**. OBS! I BIOS kan endast tangentbordet användas.

- Gå till menyalternativet **Security** med piltangenterna. Välj

  - **Set Supervisor Password**, välj lösenordet "**1234**". Vi gör detta för att få tillgång till fler alternativ.

  - Om Menyerna i punkterna nedan inte fungerar att ändra. Spara i så fall med **F10**. Nu startar datorn om. Tryck F2 regelbundet för att logga in i BIOS igen.

- Gå till menyalternativet **Main** med piltangenterna. Välj

  - **F12 Boot Menu**, sätt till **Enabled**.

  - **Fast Boot** till **Disabled**

  - tryck tangenterna **Ctrl + s** och sätt **SATA Mode** till **AHCI**. // Om alt. finns

- Gå till menyalternativet **Boot** med piltangenterna. Och välj

  - **Secure Boot** till **Disabled**.

- Tryck **F10** för att avsluta och spara.

- Nu startar Windows om i felsäkert läge.

- Tryck **Windows + x**. Välj **Windows PowerShell (administratör)** och skriv in

  - **bcdedit /deletevalue safeboot**

och tryck därefter på Enter-knappen.

- Starta om och kontrollera att allt fungerar.

#### Lösning 2 Då boot-alternativet för Manjaro försvunnit i bios

Börja med att kontrollera om bios-inställningarna har ändrats. **Se ovan!**

**ALTERNATIVT med <span class="mark">manjaro-chroot</span>**

1.  Starta datorn med usb-version av Manjaro (KDE Plasma)\
    För att skapa bootbar usb :\
    1\) Hämta KDE Plasma från [<u>https://manjaro.org/download/</u>](https://manjaro.org/download/)\
    2\) Följ anvisningarna från filmen: [<u>https://youtu.be/cGERbZ7sqg4</u>](https://youtu.be/cGERbZ7sqg4)

2.  Anslut till internet

3.  Öppna Systeminställningar

    1.  Inmatningsenheter/Tangentbord

    2.  Välj Layouter och Anpassa layouter

    3.  Välj lägg till och alternativet Svensk

    4.  Se till att svenska hamnar överst.

4.  Öppna Terminalen/Konsol.

5.  <span class="mark">**\$ lsblk -o PATH,PTTYPE,PARTTYPE,FSTYPE,PARTTYPENAME**\
    För eventuell kontroll att rätt saker mountas senare.</span>

6.  <span class="mark">**\$ manjaro-chroot -a**\
    Ev. kontrollera att rätta enheter mountades</span>

7.  **<span class="mark">\# grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=manjaro --recheck --no-rs-codes --verbose</span>**

8.  **<span class="mark">\# update-grub</span>**

9.  <span class="mark">starta om datorn och allt bör fungera</span>

[<u>https://wiki.manjaro.org/index.php/GRUB/Restore_the_GRUB_Bootloader</u>](https://wiki.manjaro.org/index.php/GRUB/Restore_the_GRUB_Bootloader)

### Windows laddar långsamt/ Installation av ny Linux-distribution

Om du installerar ett nytt linuxsystem måste man se till att ta bort startprogrammet (boot-loader) för operativsystemet (Linux) från EFI partitionen. Se länk nedan. Alternativt kan man återställa EFI. Detta visas i filmen ovan (Bios fryser vid boot)\
[<u>https://www.makeuseof.com/tag/delete-boot-menu-options-windows/</u>](https://www.makeuseof.com/tag/delete-boot-menu-options-windows/)

### **Det jag skriver bygger delvis på**\
[<u>https://www.youtube.com/watch?v=bpmYrZHNfx0</u>](https://www.youtube.com/watch?v=bpmYrZHNfx0)

Installationen av manjaro (utan swap).

[<u>https://www.fosslinux.com/46741/things-to-do-after-installing-manjaro.htm</u>](https://www.fosslinux.com/46741/things-to-do-after-installing-manjaro.htm)
