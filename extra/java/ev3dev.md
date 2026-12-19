---
titel: Java på LEGO Mindstorms EV3 med ev3dev
kurs: extra
moment: java
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, lego-mindstorms, ev3, ev3dev]
licens: CC-BY-NC-SA-4.0
---

# Java på LEGO Mindstorms EV3 med ev3dev

_Extra · Java · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Du skriver och kompilerar programmet på datorn. Roboten kör det själv. Börja med en hälsning på skärmen. Prova sedan att styra en motor med en trycksensor. 🛠️ markerar sådant du ska testa själv.

Har läraren redan förberett kortet och Java? Gå till [Anslut datorn](#anslut-datorn) och sedan direkt till avsnittet `Visa en hälsning`.

> [!IMPORTANT]
> Guiden och exemplen har inte provats på en fysisk EV3 i samband med revisionen.
>
> Använd ett lokalt USB-nät och håll roboten oåtkomlig från internet. 📖 [Debians stöd för Stretch](https://www.debian.org/releases/stretch/) upphörde i juni 2022. Även Java-versionen på roboten är gammal. Använd den bara för kursens program.

## Förbered kortet en gång

1. Ta ett microSD- eller microSDHC-kort på 4–32 GB så att även Java får plats. Säkerhetskopiera kortet. Allt på det raderas.
2. Hämta 💻 [ev3dev-stretch för EV3 från den 10 april 2020](https://github.com/ev3dev/ev3dev/releases/download/ev3dev-stretch-2020-04-10/ev3dev-stretch-ev3-generic-2020-04-10.zip).
3. Välj zip-filen i 💻 [Etcher](https://etcher.balena.io/).[^kort] Kontrollera kortets namn och storlek innan du skriver avbildningen. Mata ut kortet när skrivningen och kontrollen är klara.
4. Sätt kortet i den avstängda roboten. Starta med mittknappen och vänta på menyn. Vill du återgå till Legos system stänger du av roboten och tar ut kortet. Se 📖 [ev3dev:s installationsguide](https://www.ev3dev.org/docs/getting-started/).

## Anslut datorn

Anslut EV3-enhetens PC-port till datorn med en USB-kabel för data. Välj **Wireless and Networks → All Network Connections → Wired** på roboten. Välj anslutningen med USB-symbolen och tryck på **Connect**. Markera gärna **Connect automatically** så att roboten ansluter nästa gång. Om datorn inte känner igen nätverkskortet följer du avsnittet för ditt system i 📖 [ev3dev:s USB-guide](https://www.ev3dev.org/docs/tutorials/connecting-to-the-internet-via-usb/). Du behöver ingen internetdelning.

Öppna en terminal på datorn. Du behöver `ssh` och `scp`. Testa anslutningen med följande kommando.

```sh
ssh robot@ev3dev.local
```

Om namnet inte fungerar byter du ut `ev3dev.local` mot robotens IP-adress i alla kommandon. Kontrollera att du ansluter till rätt robot innan du godkänner värdnyckeln. På ett nytt kort är lösenordet `maker` enligt 📖 [ev3dev:s SSH-guide](https://www.ev3dev.org/docs/tutorials/connecting-to-ev3dev-with-ssh/). Byt det med `passwd` i samråd med läraren. Skriv `exit` för att återgå till datorn.

## Installera Java på roboten en gång

Hämta 💻 [jri-ev3.tar.gz](https://github.com/ev3dev-lang-java/openjdk-ev3/releases/download/openjdk9/jri-ev3.tar.gz) på datorn. Enligt 💻 [byggets metadata](https://github.com/ev3dev-lang-java/openjdk-ev3/releases/download/openjdk9/metadata) är det OpenJDK 9.0.4+11 för EV3 med Stretch och processorarkitekturen `armel`. Datorns vanliga Java-installation passar inte på roboten.

Arkivet är cirka 114 MB (108 MiB). Filerna tar cirka 265 MB efter uppackning. Överföringen och uppackningen kan ta en stund.

Öppna terminalen i katalogen med arkivet. Kör följande kommandon där. Det andra packar upp filerna i robotens hemkatalog och visar Java-versionen. Kontrollera att det står `9.0.4`.

```sh
scp jri-ev3.tar.gz robot@ev3dev.local:
ssh robot@ev3dev.local "tar -xzf jri-ev3.tar.gz && ./jri/bin/java -version"
```

## 🛠️ Visa en hälsning

1. Kopiera mappen 💻 [ev3dev](kod/ev3dev/) från repot till en egen projektmapp på datorn. Öppna en terminal där `Hej.java`, `Robot.java` och `Ev3.java` ligger.
2. Kör både `javac -version` och `jar --version`. Om Windows bara hittar `javac` lägger du till din JDK:s `bin`-katalog i `Path` och öppnar en ny terminal. Kommandona nedan är avsedda för JDK 25. Med 📖 [`--release 9`](https://docs.oracle.com/en/java/javase/25/docs/specs/man/javac.html#option-release) bygger du för robotens Java-version.
3. Kör raderna i tur och ordning. Avbryt om någon rad ger ett fel. Den första kompilerar, den andra paketerar klasserna och den tredje kopierar programmet. Den sista startar det på EV3.

```sh
javac -encoding UTF-8 --release 9 -d bin Ev3.java Hej.java
jar --create --file robot.jar --main-class Hej -C bin .
scp robot.jar robot@ev3dev.local:
ssh robot@ev3dev.local "brickrun -- ./jri/bin/java -jar robot.jar"
```

På robotens skärm ska du se `Hej EV3!`. Tryck på mittknappen och släpp den för att avsluta. Ändra texten i `Hej.java` och kör de fyra kommandona igen.

📖 [`brickrun`](https://github.com/ev3dev/brickrun/blob/ev3dev-stretch/doc/brickrun.rst) visar programmets utskrifter på robotens skärm och stoppar motorerna om programmet kraschar. Använd alltid `brickrun` vid fjärrkörning. **Bakåtknappen** avbryter programmet. Låt USB-kabeln sitta kvar under fjärrkörningen.

## 🛠️ Styr en motor

Koppla en stor motor till **B** och trycksensorn till **1**. Lyft upp roboten så att hjulen kan rotera fritt. Byt `Hej.java` mot `Robot.java` och `Hej` mot `Robot` i kommandona ovan. Kör alla fyra igen. När du trycker på sensorn ska motoraxeln vridas 90 grader.

För ett kursexempel kopierar du Java-filen till samma mapp som `Ev3.java`. Använd filnamnet på första raden och klassnamnet på andra raden. För `MotorTest.java` blir klassnamnet alltså `MotorTest`.

## Kör utan kabel

Skapa en textfil som heter `start.sh` på datorn. Spara med Unix-radslut (LF).

```sh
#!/bin/sh
cd /home/robot || exit 1
exec ./jri/bin/java -jar robot.jar
```

För över programmet som tidigare. Ersätt den sista raden med följande två kommandon första gången.

```sh
scp start.sh robot@ev3dev.local:
ssh robot@ev3dev.local "chmod +x start.sh"
```

Koppla loss kabeln. Välj **File Browser → start.sh** på roboten. Nästa gång behöver du bara ersätta `robot.jar`. Se 📖 [ev3dev:s guide till körbara filer](https://www.ev3dev.org/docs/getting-started/).

Om programmet avslutas direkt kan du läsa felmeddelandena med `cat start.sh.err.log` när du är inloggad på roboten. Kontrollera till exempel att alla sensorer sitter på rätt portar. 💻 [Filhanteraren i ev3dev](https://github.com/ev3dev/brickman/blob/ev3dev-stretch/src/controller/FileBrowserController.vala) sparar bara filen om programmet skrev något till felutmatningen.

## Läs mer

Fler filmer och länkar för gruppen finns under [`Läs mer`](README.md#läs-mer) i gruppens `README.md`.

### Kod och filer

- 💻 [Ev3.java](kod/ev3dev/Ev3.java) letar upp enheterna via port och drivrutin. Klassen läser och skriver filer i Linux filsystem `sysfs`.
- 💻 [Python i VS Code](https://github.com/ev3dev/vscode-hello-python) är ev3dev-projektets offentliga exempel för 💻 [ev3dev-browser](https://github.com/ev3dev/vscode-ev3dev-browser). Det är ett äldre exempel för Stretch. Java-mallarna kräver inget sådant tillägg.

### Externa resurser

- 📖 [Motorer](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/motors.html) beskriver bland annat hastighet, rotationsvinkel och effekt.
- 📖 [Sensorer](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/sensors.html) och 📖 [mätlägen](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/sensor_data.html) anger drivrutiner, mätvärden och enheter.
- 💻 [ev3dev:s port- och lampnamn](https://github.com/ev3dev/ev3dev-lang-python/blob/ev3dev-stretch/ev3dev2/_platform/ev3.py) och 💻 [knappkoder](https://github.com/ev3dev/ev3dev-lang-python/blob/ev3dev-stretch/ev3dev2/button.py) visar hur EV3-enheterna nås. 📖 [Linux dokumentation om indata](https://docs.kernel.org/input/input.html) beskriver knapphändelser.

[^kort]: Frivillig fördjupning: Du kan också skriva en uppackad avbildning med ett verktyg som `dd` på Linux.
