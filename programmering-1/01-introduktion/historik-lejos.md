---
titel: Historisk bilaga om leJOS
kurs: programmering-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, lejos, lego-mindstorms, ev3, eclipse, macos]
---

# Historisk bilaga om leJOS

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

> [!WARNING]
> Här finns de äldre instruktionerna och skärmbilderna från båda kurserna bevarade. Följ inte stegen. Nedladdningar och tillägg har försvunnit. Använd i dag ⭐ [Java på EV3 med ev3dev](../../extra/java/ev3dev.md).

## Mac och Eclipse i Programmering 1

## Installera leJOS på EV3

Har din EV3 redan leJOS installerat går du vidare till [Parkoppla datorn med EV3](#parkoppla-datorn-med-ev3).

1. Skaffa ett microSD-kort på 2–32 GB. EV3 kan inte använda SDXC-kort.[^sd]
2. Radera kortet och formatera det med en FAT32-partition. På en Mac använder du Skivverktyg och formatet **MS-DOS (FAT)**.
3. Hämta leJOS för macOS, `leJOS_EV3_0.9.1-beta.tar.gz`, från 💻 [leJOS-projektets nedladdningssida](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/).[^version]
4. Packa upp arkivet på ett lämpligt ställe på datorn. Eclipse behöver sökvägen dit senare.
5. Packa sedan upp `lejosimage.zip`, som ligger i den uppackade katalogen.

   ![Finder visar katalogen leJOS_EV3_0.9.0-beta med lejosimage.zip och den uppackade katalogen lejosimage. Den innehåller filerna boot.scr, lejos, lejosimage.bz2, rootfs.cpio.gz, uImage och version.](../.img/01-introduktion/installera-lejos-pa-ev3-lejosimage.png)

6. Kopiera alla filer i katalogen `lejosimage`, som är markerade på bilden, till microSD-kortets rot.
7. Hämta Oracles Java-miljö för EV3. Du behöver ett gratis Oracle-konto. Oracles sida för Java på EV3 finns inte längre, men en 🌐 [arkiverad version av sidan](https://web.archive.org/web/20141114183336/http://www.oracle.com/technetwork/java/embedded/downloads/javase/javaseemeddedev3-1982511.html) visar vilken fil som behövs.[^oracle] Originalet använde filen `ejre-7u60-fcs-b19-linux-arm-sflt-headless-07_may_2014.tar.gz` eller en senare version. Välj inte en fil som börjar med `ejdk-8`.[^java8]
8. Kopiera filen du hämtade till microSD-kortets rot. Packa inte upp den.
9. Sätt in kortet i EV3-enheten och starta den. Efter ungefär åtta minuter är installationen klar.[^start]

## Parkoppla datorn med EV3

Parkopplingen gör att du kan föra över program trådlöst med Bluetooth till EV3.

1. Öppna Bluetooth-inställningarna på datorn.

   ![Bluetooth-inställningarna på en Mac med EV3 i listan över enheter och knappen Parkoppla.](../.img/01-introduktion/installera-lejos-pa-ev3-bluetooth.png)

2. Klicka på **Parkoppla** vid EV3.
3. Högerklicka sedan på EV3 och välj **Anslut till nätverk**.

## Installera leJOS-tillägget i Eclipse

1. Öppna **Eclipse Marketplace** under menyn **Help**.
2. Skriv `lejos` i sökrutan och klicka på **Go**.

   ![Eclipse Marketplace med sökordet lejos och tilläggen leJOS EV3 Plug-In och leJOS NXJ Plug-In.](../.img/01-introduktion/installera-lejos-pa-ev3-marketplace.png)

3. Välj **leJOS EV3 Plug-In** och installera det.[^tillagg]
4. Öppna Eclipse-inställningarna under menyn **Eclipse** och välj **leJOS EV3** i den vänstra rutan.[^installningar]

   ![Inställningarna för leJOS EV3 i Eclipse med fälten EV3_HOME och Name samt kryssrutorna Run Tools in separate JVM, Connect to named brick och Run program after upload.](../.img/01-introduktion/installera-lejos-pa-ev3-installningar.png)

5. Klicka på **Browse** bredvid fältet **EV3_HOME** och välj katalogen som du packade upp i punkt 4 under [Installera leJOS på EV3](#installera-lejos-på-ev3). Markera kryssrutorna och skriv `10.0.1.1` i fältet **Name**, som bilderna visar.

   ![Finder med den uppackade katalogen leJOS_EV3_0.9.1-beta markerad i katalogen Dokument.](../.img/01-introduktion/installera-lejos-pa-ev3-ev3-home.png)

### Körning i Eclipse

1. Skapa ett nytt **leJOS EV3 Project**.
2. Skapa en ny klass och klistra in koden.
3. Anslut datorn till EV3 med Bluetooth.
4. Välj **Run As → leJOS EV3 Program**. Fungerar inte det kan du välja **Run Configurations…** Be läraren eller en kamrat om hjälp med inställningarna.

## Bilaga: installera leJOS på EV3 med Java 8

Med Java 8 behöver du skapa Java-miljön för EV3 själv.[^java8]

1. Skaffa ett microSD-kort på 2–32 GB. EV3 kan inte använda SDXC-kort.
2. Radera kortet och formatera det med en FAT32-partition. På en Mac använder du Skivverktyg och formatet **MS-DOS (FAT)**.
3. Hämta leJOS för macOS, `leJOS_EV3_0.9.1-beta.tar.gz`, från 💻 [leJOS-projektets nedladdningssida](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/).
4. Packa upp arkivet på ett lämpligt ställe på datorn. Eclipse behöver sökvägen dit senare.
5. Packa sedan upp `lejosimage.zip`. Se bilden under [Installera leJOS på EV3](#installera-lejos-på-ev3).
6. Kopiera alla filer i katalogen `lejosimage` till microSD-kortets rot.
7. Hämta `ejdk-8-fcs-b132-linux-arm-sflt-03_mar_2014.tar.gz` eller en senare version från Oracle. Du behöver ett Oracle-konto.
8. Kommandona nedan utgår från att filen ligger i katalogen Dokument. Skriv dem i Terminal:[^anvandare]

   ```sh
   cd ~/Documents
   gunzip ejdk-8-fcs-b132-linux-arm-sflt-03_mar_2014.tar.gz
   tar xvf ejdk-8-fcs-b132-linux-arm-sflt-03_mar_2014.tar
   cd ejdk1.8.0/bin
   export JAVA_HOME=/usr
   ./jrecreate.sh --dest ../../ejre-8u1-linux-arm-15_nov_2015 --profile compact2 --vm client
   # Här kan felmeddelanden visas. Bry dig inte om dem.
   cd ../..
   tar cvf ejre-8u1-linux-arm-15_nov_2015.tar ejre-8u1-linux-arm-15_nov_2015
   gzip ejre-8u1-linux-arm-15_nov_2015.tar
   ```

9. Nu finns filen `ejre-8u1-linux-arm-15_nov_2015.tar.gz` i katalogen Dokument. Kopiera den till microSD-kortets rot.
10. Sätt in kortet i EV3-enheten och starta den. Efter ungefär åtta minuter är installationen klar.

## Eclipse och USB i Programmering 1

1. Hämta 💻 [leJOS EV3 0.9.1-beta](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/) för din dator. Packa upp arkivet på macOS eller Linux. Om roboten behöver ett leJOS-kort följer du [Installera leJOS på EV3 med Mac](#installera-lejos-på-ev3) eller 💻 [projektets installationsguide](https://sourceforge.net/p/lejos/wiki/Installing%20leJOS/) för att förbereda ett microSD-kort med leJOS och en Java-miljö för EV3.
2. Installera Eclipse-tillägget enligt 💻 [leJOS instruktioner för Eclipse](https://sourceforge.net/p/lejos/wiki/Installing%20the%20Eclipse%20plugin/). Där används **Help → Install New Software**.
3. Öppna inställningarna för **leJOS EV3** i Eclipse och ställ in `EV3_HOME` på den uppackade leJOS-katalogen. Välj Java 8 som projektets kompilatornivå och kontrollera att robotens Java-miljö kan köra Java 8-program.
4. Starta roboten med sitt leJOS-kort och anslut EV3-enhetens PC-port till datorn med USB-kabeln. Använd robotens faktiska IP-adress om du behöver ange den i Eclipse. I originalets USB-konfiguration var adressen `10.0.1.1`.

## Kör ett program på EV3

Skapa ett **leJOS EV3 Project** i Eclipse. Lägg Java-filen för exemplet i projektets källkodsmapp. Om din fil ligger i ett namngivet paket, lägg till motsvarande `package`-rad överst. Högerklicka på klassen och välj **Run As → leJOS EV3 Program**. Tillägget bygger programmet, överför det till roboten och startar det. Följ statusen i Eclipse-konsolen.

Under överföringen visar EV3-enhetens display bilden nedan. När överföringen är klar försvinner bilden. Dra då ut USB-kabeln ur EV3-enheten.

![EV3-enhetens display under överföringen](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-overforing.png)

Se även 💻 [leJOS guide för att skapa och köra projekt](https://sourceforge.net/p/lejos/wiki/Developing%20with%20leJOS/).

## Eclipse i Programmering 2

## Installera programvaran

### Hämta leJOS

1. Gå till 💻 [leJOS EV3 0.9.1-beta](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/) och hämta filen 💻 [`leJOS_EV3_0.9.1-beta.tar.gz`](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/leJOS_EV3_0.9.1-beta.tar.gz/download). Det är den senaste versionen.[^winversion]
2. Packa upp filen på ett lämpligt ställe på datorn. Eclipse behöver sökvägen dit senare.

### Förbered Eclipse för leJOS

> [!NOTE]
> Filmen 🎞️ [Installation av leJOS-tillägget](https://youtu.be/Em6k-41A1Eg) visar steg 1–4. Den visar inte steg 5–7.

1. Starta Eclipse och stäng välkomstskärmen.
2. Välj **Help → Install New Software…**. Klistra in `http://lejos.sourceforge.net/tools/eclipse/plugin/ev3` i rutan **Work with**, som bilden visar, och klicka på **Add…**.[^windows]

   ![Eclipses fönster Install med adressen till leJOS-tillägget i rutan Work with, knappen Add och det markerade alternativet leJOS EV3 Support.](../../programmering-2/.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-eclipse-installera.png)

3. Markera **leJOS EV3 Support** i samma fönster.
4. Klicka på **Next >** och godkänn allt tills installationen är klar. Eclipse behöver sedan startas om.
5. Öppna inställningarna (**Preferences**) under menyn **Window**. Välj **leJOS EV3** i den vänstra rutan.
6. Klicka på **Browse…** bredvid rutan **EV3_HOME**. Välj katalogen som du packade upp i steg 2 under [Hämta leJOS](#hämta-lejos). Se bilderna nedan.

   ![Inställningarna för leJOS EV3 i Eclipse. EV3_HOME pekar på katalogen leJOS_EV3_0.9.1-beta, rutorna Run Tools in separate JVM, Connect to named brick och Run program after upload är markerade och namnet är 10.0.1.1.](../../programmering-2/.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-eclipse-ev3-home.png)

   ![Ett fönster i filhanteraren där katalogen leJOS_EV3_0.9.1-beta är markerad.](../../programmering-2/.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-lejos-katalog.png)

7. Markera kryssrutorna och fyll i `10.0.1.1` som bilden ovan visar.

### Koppla ihop datorn med EV3

EV3 är robotens dator. Du ansluter till den och för över några program som roboten kan köra.

Använd den medföljande sladden i stället för Bluetooth. Koppla ena änden till EV3-enhetens PC-port och den andra till datorns USB-port.

1. Skapa ett nytt leJOS-projekt. Välj **File → New → Project…**, öppna katalogen **leJOS EV3** och välj **leJOS EV3 Project**. Ge projektet ett lämpligt namn.
2. Se till att **JavaSE-1.8** är valt.[^eclipse]

   ![Dialogrutan New LeJOS EV3 Project med JavaSE-1.8 valt som körmiljö och texten ”Alternativt byt till JDK1.8 här” vid alternativet för en projektspecifik JRE.](../../programmering-2/.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-nytt-projekt.png)

3. Skapa en ny klass, här `LeJosMotorTest.java`, och kopiera in koden från det dåvarande exemplet. Kontrollera att motorerna är kopplade till rätt portar på EV3. Det är lättast att ändra i koden.
4. Anslut datorn till EV3 med den medföljande sladden.
5. Välj **Run As → LeJOS EV3 Program**. Om det inte fungerar kan du välja **Run Configurations…**. Be läraren eller en kamrat om hjälp med rätt inställningar.
6. När programmet förs över visar displayen bilden nedan. När överföringen är klar försvinner bilden. Dra då ut sladden från EV3.

   ![EV3-enhetens display med Java-maskoten och texten Wait a second….](../../programmering-2/.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-ev3-display.png)

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 💻 [leJOS installationsguide](https://sourceforge.net/p/lejos/wiki/Installing%20leJOS/) beskriver hur microSD-kortet förbereds.
- 💻 [leJOS guide för Eclipse-tillägget](https://sourceforge.net/p/lejos/wiki/Installing%20the%20Eclipse%20plugin/) beskriver installationen av tillägget.

[^sd]: 💻 [leJOS installationsguide](https://sourceforge.net/p/lejos/wiki/Installing%20leJOS/): ”a blank SD card of at least 2GB and no more than 32GB. SDXC cards are not supported by the EV3 hardware.”

[^version]: Originalet hänvisade till `leJOS_EV3_0.9.0-beta.tar.gz` eller den senaste versionen. Version 0.9.1-beta från november 2015 är den senaste på 💻 [projektets nedladdningssida](https://sourceforge.net/projects/ev3.lejos.p/files/). Bilden av `lejosimage` visar version 0.9.0-beta.

[^java8]: I originalet stod det att det var lite krångligare att installera stöd för Java 8, men att det gick enligt bilagan eller 🌐 [Setting up leJOS-0.9 with Java 8](http://gjf2a.blogspot.com/2015/05/setting-up-lejos-09-with-java-8.html). Enligt Oracle, som citeras i samma blogginlägg, finns inga färdiga Java-miljöer för inbyggda system från och med Java SE Embedded 8. Därför skapas miljön med `jrecreate`. Originalet länkade till Oracles nedladdningssida för Java SE Embedded. 💻 [leJOS installationsguide](https://sourceforge.net/p/lejos/wiki/Installing%20leJOS/) hänvisar till `java.com/legomindstorms`.

[^oracle]: Originalet länkade till `java.com/legomindstorms`, som inte längre finns. Den arkiverade sidan från november 2014 heter ”Java for LEGO Mindstorms EV3” och länkar till filen `ejre-7u60-fcs-b19-linux-arm-sflt-headless-07_may_2014.tar.gz`. Det är oklart om Oracle fortfarande erbjuder filen.

[^start]: Vid första starten delar leJOS upp kortet i nya partitioner. Det tar ungefär åtta minuter enligt 💻 [leJOS installationsguide](https://sourceforge.net/p/lejos/wiki/Installing%20leJOS/).

[^tillagg]: Du kan också installera tillägget via **Help → Install New Software** med adressen `http://lejos.sourceforge.net/tools/eclipse/plugin/ev3`, enligt 💻 [leJOS guide för Eclipse-tillägget](https://sourceforge.net/p/lejos/wiki/Installing%20the%20Eclipse%20plugin/).

[^installningar]: På Windows och Linux finns inställningarna under **Window → Preferences**.

[^anvandare]: Originalet visade sökvägen till författarens egen hemkatalog. `~` står för den egna hemkatalogen.

[^winversion]: Originalet bad dig välja den senaste versionen om det fanns en nyare. leJOS EV3 0.9.1-beta från 2015 är fortfarande den senaste versionen.

[^windows]: Adressen till tillägget ger i dag HTTP 404, även den adress som Eclipse Marketplace hänvisar till (kontrollerat 2026-12-09). Om installationen inte går kan du kompilera och föra över programmet utan Eclipse. Kompilera mot leJOS-biblioteket i den uppackade katalogen, till exempel `javac --release 8 -cp <EV3_HOME>/lib/ev3/ev3classes.jar -d bin LeJosMotorTest.java`. Packa klasserna i en jar-fil vars manifest anger huvudklassen (`Main-Class`) och robotens leJOS-bibliotek (`Class-Path: /home/root/lejos/lib/ev3classes.jar /home/root/lejos/libjna/usr/share/java/jna.jar`), så som leJOS egna exempelprojekt gör. För över och starta programmet med verktyget `ev3scpupload` i katalogens `bin`: `ev3scpupload -n 10.0.1.1 -r LeJosMotorTest.jar /home/lejos/programs/LeJosMotorTest.jar`. Programmet hamnar då i menyn **Programs** på roboten.

[^eclipse]: leJOS EV3 kör Java 8 på roboten. Därför ska projektet kompileras för Java 8 även om datorn har en nyare JDK.
