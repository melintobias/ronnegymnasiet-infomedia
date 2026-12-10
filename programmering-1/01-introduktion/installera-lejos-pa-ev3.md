---
titel: Installera leJOS på EV3 med Mac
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

# Installera leJOS på EV3 med Mac

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**Äldre material.** Guiden beskriver hur du installerar leJOS på en LEGO Mindstorms EV3 och förbereder Eclipse på en Mac. Den förutsätter att Eclipse redan är installerat. leJOS körs från ett microSD-kort, så EV3-enheten fungerar som vanligt när kortet tas ut. Hur du kör program på roboten beskrivs i [leJOS med LEGO Mindstorms EV3](lejos-med-lego-mindstorms-ev3.md).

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

## Kom igång med programmering av EV3

Avsnittet visar hur motorer, sensorer och annat kan hanteras. Börja med [leJOS med LEGO Mindstorms EV3](lejos-med-lego-mindstorms-ev3.md) om du ska lära dig programmera roboten.

Programmet i originalet kör roboten framåt och reagerar på ultraljudssensorn, färgsensorn och trycksensorn. Det finns i en uppdaterad version som 💻 [Sensorer.java](kod/lejos-ev3/Sensorer.java).[^program] Sensorerna och motorerna kan vara anslutna till andra portar än i koden.

1. Skapa ett nytt **leJOS EV3 Project**.
2. Skapa en ny klass och klistra in koden.
3. Anslut datorn till EV3 med Bluetooth.
4. Välj **Run As → leJOS EV3 Program**. Fungerar inte det kan du välja **Run Configurations…** Be läraren eller en kamrat om hjälp med inställningarna.

Originalprogrammet läste också av en gyrosensor och skrev ut vinkeln. 💻 [Gyro.java](kod/lejos-ev3/Gyro.java) visar vinkeln från en gyrosensor på **S2** på displayen tills du trycker på mittknappen.

Några fler tips från originalet:

- `getTachoCount()` returnerar hur många grader motorn har roterat. Det är användbart för att avgöra hur långt roboten har kört.
- `Sound.playSample(file, 100)` spelar upp en ljudfil i WAV-format som har förts över till roboten.

### Uppgift

Skriv ett program som först skriver ut texten ”Hej EV3” på displayen. Sedan ska roboten köra framåt och mäta avståndet till hinder med ultraljudssensorn. När roboten är 0,2 meter från ett hinder ska den stanna, backa snett bakåt och sedan köra rakt fram igen. Programmet avslutas när du trycker på mittknappen på EV3-enheten.

Flödesschemat visar hur programmet ska fungera.[^flode]

```mermaid
flowchart TD
    start([Start]) --> init[Initiera EV3, motorer, ultraljudssensor och mittknappen]
    init --> hej[/Skriv ut ”Hej EV3”/]
    hej --> knapp{Är mittknappen uppe?}
    knapp -- Nej --> stopp([Stopp])
    knapp -- Ja --> fram[Kör framåt]
    fram --> mat[/"sample[0] = värde från sensorn"/]
    mat --> hinder{"sample[0] < 0,2?"}
    hinder -- Nej --> knapp
    hinder -- Ja --> stanna[Stanna]
    stanna --> backa[Backa]
    backa --> paus[Pausa 500 ms]
    paus --> vrid["leftWheel.rotate(90)"]
    vrid --> knapp
```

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

[^program]: Originalet visade hela programmet, `LeJosTest.java`, i guiden. `Sensorer.java` är samma program utan gyrosensorn. Det använder färgsensorns rödljusläge i stället för läget för omgivande ljus och stänger motorer och sensorer när programmet avslutas. Gränsvärdet för ändrad reflektion är 0,05 i stället för originalets 0,02. Se [leJOS med LEGO Mindstorms EV3](lejos-med-lego-mindstorms-ev3.md#sensorer). Originalet hämtade dessutom gyrosensorns vinkelläge utan att använda det, så programmet skrev ut vinkelhastigheten i stället för vinkeln. `Gyro.java` läser vinkelläget.

[^flode]: Originalets flödesschema använde `key->isUp`, `sensor[0]` och `leftWeel`. Här används samma namn som i texten och koden.

[^anvandare]: Originalet visade sökvägen till författarens egen hemkatalog. `~` står för den egna hemkatalogen.
