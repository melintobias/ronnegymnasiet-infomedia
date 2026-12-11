---
titel: Robotik med Lego Mindstorms
kurs: programmering-2
moment: 11-robotik-med-lego-mindstorms
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, robotik, lejos, lego-mindstorms, ev3, sensorer, motorer]
---

# Robotik med Lego Mindstorms

_Programmering 2 · Moment 11 · Robotik med Lego Mindstorms · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

> [!NOTE]
> Det här är äldre material. Lego slutade sälja Mindstorms vid utgången av 2022.[^mindstorms] Du behöver en Lego Mindstorms EV3 och leJOS EV3 0.9.1-beta för att köra exemplen.

## Vad är robotik?

Ordet robotik (robotics) användes första gången av science fiction-författaren Isaac Asimov 1941.[^asimov][^i-robot]

Robotik handlar om robotar och omfattar flera ingenjörsområden, till exempel maskinteknik, datavetenskap, ellära och elektronik.

En fungerande robot kräver

- en konstruerad mekanisk maskin
- elektriska motorer som styr robotens delar, till exempel hjul, armar och gripklor
- sensorer som läser av omgivningen och levererar digitala data
- ett program som läser av sensorerna och utifrån deras data styr motorerna
- en dator som kör programmen på roboten.

Robotik är i dag ett hett ämne, eftersom robotar tar över allt fler mekaniska sysslor från människor. Många biltillverkare lägger stora resurser på forskning om och utveckling av autonoma, alltså självkörande, bilar.

I momentet tittar du på själva programmeringen av robotar. En stor del av robotprogrammering handlar om att ta emot och bearbeta data från olika sensorer.

## Med vad och hur arbetar du med robotik?

- **Lego Mindstorms** är en byggsats från Lego med dator, motorer och sensorer. Med den kan du bygga allt från enkla till avancerade robotar.
- **leJOS** är fri programvara som gör det möjligt att programmera Mindstorms i andra språk än Legos egna, i det här fallet Java.[^lejos]
- **Eclipse med tillägget för leJOS** är verktyget du programmerar roboten med.

## Bygg en robot

Bygg först en robot efter beskrivningen nedan. Då är det lättare att följa hur du programmerar roboten att läsa av sensorer och styra motorer. Sedan är det enklare att bygga egna robotar med egna krav på funktion och utformning.

### Bygg en modifierad TRACK3R

1. Hämta 🌐 [byggbeskrivningen för TRACK3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_TRACK3R.pdf) eller använd häftet som följer med byggsatsen.[^track3r]
2. Bygg till och med sidan 20, eller sidorna 8–23 i häftet.
3. Bygg ihop IR-sensorn enligt sidorna 32–34 (sidorna 37–39 i häftet) och fäst den på motsatt sida, se bilden nedan.
4. Fäst ljussensorn bredvid IR-sensorn.
5. Koppla in sladdarna. Motorerna kopplas till portarna A–D och sensorerna, IR-sensorn och ljussensorn, till portarna 1–4.

> [!IMPORTANT]
> Det är viktigt att veta vilka portar du använder när du programmerar.

![En TRACK3R byggd på EV3-enheten. IR-sensorn sitter framtill och en pil pekar på ljussensorn bredvid den.](../.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-track3r-sensorer.png)

## Installera programvaran

### Hämta leJOS

1. Gå till 💻 [leJOS EV3 0.9.1-beta](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/) och hämta filen 💻 [`leJOS_EV3_0.9.1-beta.tar.gz`](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/leJOS_EV3_0.9.1-beta.tar.gz/download). Det är den senaste versionen.[^version]
2. Packa upp filen på ett lämpligt ställe på datorn. Eclipse behöver sökvägen dit senare.

### Förbered Eclipse för leJOS

> [!NOTE]
> Filmen 🎞️ [Installation av leJOS-tillägget](https://youtu.be/Em6k-41A1Eg) visar steg 1–4. Den visar inte steg 5–7.

1. Starta Eclipse och stäng välkomstskärmen.
2. Välj **Help → Install New Software…**. Klistra in `http://lejos.sourceforge.net/tools/eclipse/plugin/ev3` i rutan **Work with**, som bilden visar, och klicka på **Add…**.[^tillagg]

   ![Eclipses fönster Install med adressen till leJOS-tillägget i rutan Work with, knappen Add och det markerade alternativet leJOS EV3 Support.](../.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-eclipse-installera.png)

3. Markera **leJOS EV3 Support** i samma fönster.
4. Klicka på **Next >** och godkänn allt tills installationen är klar. Eclipse behöver sedan startas om.
5. Öppna inställningarna (**Preferences**) under menyn **Window**. Välj **leJOS EV3** i den vänstra rutan.
6. Klicka på **Browse…** bredvid rutan **EV3_HOME**. Välj katalogen som du packade upp i steg 2 under [Hämta leJOS](#hämta-lejos). Se bilderna nedan.

   ![Inställningarna för leJOS EV3 i Eclipse. EV3_HOME pekar på katalogen leJOS_EV3_0.9.1-beta, rutorna Run Tools in separate JVM, Connect to named brick och Run program after upload är markerade och namnet är 10.0.1.1.](../.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-eclipse-ev3-home.png)

   ![Ett fönster i filhanteraren där katalogen leJOS_EV3_0.9.1-beta är markerad.](../.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-lejos-katalog.png)

7. Markera kryssrutorna och fyll i `10.0.1.1` som bilden ovan visar.

## Programmera roboten

I det här avsnittet programmerar du roboten. Syftet är att du ska lära dig styra motorer och läsa av sensorer.

> [!IMPORTANT]
> Det är viktigt att veta vilka portar motorerna och sensorerna är kopplade till. Du kan behöva ändra i koden om du har använt andra portar än exemplen.

Koden finns som körbara filer i mappen 💻 [`kod`](kod/).[^kod]

### Koppla ihop datorn med EV3

EV3 är robotens dator. Du ansluter till den och för över några program som roboten kan köra.

Använd den medföljande sladden i stället för Bluetooth. Koppla ena änden till EV3-enhetens PC-port och den andra till datorns USB-port.

1. Skapa ett nytt leJOS-projekt. Välj **File → New → Project…**, öppna katalogen **leJOS EV3** och välj **leJOS EV3 Project**. Ge projektet ett lämpligt namn.
2. Se till att **JavaSE-1.8** är valt.[^java8]

   ![Dialogrutan New LeJOS EV3 Project med JavaSE-1.8 valt som körmiljö och texten ”Alternativt byt till JDK1.8 här” vid alternativet för en projektspecifik JRE.](../.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-nytt-projekt.png)

3. Skapa en ny klass, här `LeJosMotorTest.java`, och kopiera in koden nedan. Kontrollera att motorerna är kopplade till rätt portar på EV3. Det är lättast att ändra i koden.
4. Anslut datorn till EV3 med den medföljande sladden.
5. Välj **Run As → LeJOS EV3 Program**. Om det inte fungerar kan du välja **Run Configurations…**. Be läraren eller en kamrat om hjälp med rätt inställningar.
6. När programmet förs över visar displayen bilden nedan. När överföringen är klar försvinner bilden. Dra då ut sladden från EV3.

   ![EV3-enhetens display med Java-maskoten och texten Wait a second….](../.img/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms-ev3-display.png)

#### LeJosMotorTest.java

```java
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.robotics.RegulatedMotor;
import lejos.utility.Delay;

public class LeJosMotorTest {
    public static void main(String[] args) {
        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Kör framåt i 4 sekunder
        leftWheel.forward();
        rightWheel.forward();
        Delay.msDelay(4000);

        // Stoppar båda motorerna
        leftWheel.stop();
        rightWheel.stop();

        // Roterar höger hjul 360°
        rightWheel.rotate(360);
        rightWheel.waitComplete(); // Så att roboten inte backar innan rotationen är klar

        // Backar i 2 sekunder
        leftWheel.backward();
        rightWheel.backward();
        Delay.msDelay(2000);

        // Stoppar båda motorerna
        leftWheel.stop();
        rightWheel.stop();

        leftWheel.close();
        rightWheel.close();
    }
}
```

### Räta ut roboten

När du stoppar roboten stannar motorerna inte samtidigt, eftersom de inte är synkroniserade. Det går att synkronisera dem, men här gör vi inte det. Roboten stannar därför med en liten vinkel. I stället kan du kompensera genom att låta hjulet som stannar först rotera lika mycket som det andra hjulet har gått längre.

Exemplet utgår från samma program som tidigare.

#### LeJosMotorTest.java

```java
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.robotics.RegulatedMotor;
import lejos.utility.Delay;

public class LeJosMotorTest {
    public static void main(String[] args) {
        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Nollställer räknarna för hjulen (grader)
        rightWheel.resetTachoCount();
        leftWheel.resetTachoCount();

        // Kör framåt
        rightWheel.forward();
        leftWheel.forward();
        Delay.msDelay(2000);
        leftWheel.stop();
        rightWheel.stop();

        // Rätar ut roboten, eftersom vänster hjul stoppas före höger.
        // getTachoCount() ger antalet grader som hjulet har roterat, negativt vid backning.
        int diff = rightWheel.getTachoCount() - leftWheel.getTachoCount();
        leftWheel.rotate(diff);
        leftWheel.waitComplete();

        leftWheel.close();
        rightWheel.close();
    }
}
```

### Mer styrning av motorer

I det här exemplet kör roboten rakt fram en bestämd sträcka, angiven i grader, och byter sedan riktning. Därefter kör roboten framåt en bestämd sträcka innan den stannar och programmet avslutas.

#### RobotOneTest.java

```java
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.robotics.RegulatedMotor;

public class RobotOneTest {
    public static void main(String[] args) {
        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Ger roboten högre hastighet (grader per sekund). Anropa före start av motorerna.
        rightWheel.setSpeed(700);
        leftWheel.setSpeed(700);

        // true efter vinkeln gör att metoden inte väntar på att rotationen är klar.
        // Utan true roterar höger motor sina 3600° färdigt innan vänster motor startar.
        // Testa utan true!
        rightWheel.rotate(3600, true);
        leftWheel.rotate(3600);

        // Byter riktning
        rightWheel.rotate(-820);

        // Kör framåt igen
        rightWheel.rotate(1500, true);
        leftWheel.rotate(1500);

        leftWheel.close();
        rightWheel.close();
    }
}
```

### Sensorer

Alla sensorer fungerar på liknande sätt. Stegen nedan beskriver en IR-sensor som mäter avståndet till ett hinder.

1. Skapa ett sensorobjekt som ansluter till rätt sensor. Kontrollera vilken port sensorn är ansluten till.

   ```java
   EV3IRSensor distanceSensor = new EV3IRSensor(SensorPort.S1);
   ```

2. En sensor kan mäta olika saker och har därför olika lägen. Här hämtar du läget där IR-sensorn mäter avstånd.[^lage]

   ```java
   SampleProvider distance = distanceSensor.getDistanceMode();
   ```

3. Skapa en array som kan lagra sensorns värden. Ett läge kan ge mellan ett och tre värden. Exemplen använder bara arrayens första position, alltså ett värde.

   ```java
   float[] distanceSample = new float[distance.sampleSize()];
   ```

4. Läs in ett mätvärde i arrayen.

   ```java
   distance.fetchSample(distanceSample, 0);
   ```

5. Testa om sensorns värde är mindre än 20.[^ir]

   ```java
   if (distanceSample[0] < 20) {
       // …
   }
   ```

#### Undvik hinder genom att mäta avståndet

Programmet använder en `while`-loop som avslutas när du trycker på mittenknappen. En `while`-loop upprepar koden i kodblocket.

När avståndet är mindre än 20 stannar roboten, vrider ena motorn −720° och kör sedan framåt igen.

##### SensorTest.java

```java
import lejos.hardware.BrickFinder;
import lejos.hardware.Button;
import lejos.hardware.Key;
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3IRSensor;
import lejos.robotics.RegulatedMotor;
import lejos.robotics.SampleProvider;

public class SensorTest {
    public static void main(String[] args) {
        // IR-sensorn bestämmer avståndet till hinder
        EV3IRSensor distanceSensor = new EV3IRSensor(SensorPort.S1);
        SampleProvider distance = distanceSensor.getDistanceMode();

        // Här lagras mätvärden från sensorn
        float[] distanceSample = new float[distance.sampleSize()];

        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Mittenknappen avbryter körningen i while-loopen
        Key centerKey = BrickFinder.getLocal().getKey("Enter");

        // Kör framåt
        rightWheel.forward();
        leftWheel.forward();

        // Loopen läser hela tiden nya värden från sensorn.
        // Den avbryts när mittenknappen trycks ned.
        while (centerKey.isUp()) {
            // Läser av avståndet till eventuella hinder
            distance.fetchSample(distanceSample, 0);
            if (distanceSample[0] < 20) {
                Button.LEDPattern(1); // Tänder lampan, prova 1, 2 och 3
                rightWheel.stop();
                leftWheel.stop();
                leftWheel.rotate(-720);
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0); // Släcker lampan
            }
        }

        leftWheel.close();
        rightWheel.close();
        distanceSensor.close();
    }
}
```

#### Övriga sensorer

Nästa exempel visar hur övriga sensorer fungerar, och några andra funktioner. Programmet är tänkt som ett uppslag för hur olika sensorer kan användas. Tänk på att du måste koppla in de sensorer som ska testas.

Det finns bara en gyrosensor, så hoppa över den nedan.[^gyro]

##### LeJosTest.java

```java
import lejos.hardware.BrickFinder;
import lejos.hardware.Button;
import lejos.hardware.Key;
import lejos.hardware.Sound;
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3ColorSensor;
import lejos.hardware.sensor.EV3TouchSensor;
import lejos.hardware.sensor.EV3UltrasonicSensor;
import lejos.robotics.RegulatedMotor;
import lejos.robotics.SampleProvider;
import lejos.utility.Delay;

public class LeJosTest {
    public static void main(String[] args) {
        // Läser in en ljudfil
        // final File soundFile = new File("gab_sound.wav");

        // Motorerna till hjulen
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Färgsensorn har flera lägen. Ambient är enkelt med ett mätvärde.
        EV3ColorSensor colorSensor = new EV3ColorSensor(SensorPort.S3);
        SampleProvider ambient = colorSensor.getAmbientMode();

        // Ultraljudssensorn mäter avståndet i meter
        EV3UltrasonicSensor distanceSensor = new EV3UltrasonicSensor(SensorPort.S2);
        SampleProvider distance = distanceSensor.getDistanceMode();

        // Trycksensorn ger 0 eller 1
        EV3TouchSensor touchSensor = new EV3TouchSensor(SensorPort.S1);
        SampleProvider touch = touchSensor.getTouchMode();

        // Här lagras mätvärden från sensorerna
        float[] colorSample = new float[ambient.sampleSize()];
        float[] distanceSample = new float[distance.sampleSize()];
        float[] touchSample = new float[touch.sampleSize()];

        // Läser in underlaget för att kunna jämföra med det
        ambient.fetchSample(colorSample, 0);
        float lastCol = colorSample[0];

        // Mittenknappen avbryter körningen i while-loopen
        Key centerKey = BrickFinder.getLocal().getKey("Enter");

        // Kör framåt
        leftWheel.forward();
        rightWheel.forward();

        // Huvudloopen pågår tills mittenknappen trycks ned
        while (centerKey.isUp()) {
            // Läser av avståndet till eventuella hinder
            distance.fetchSample(distanceSample, 0);
            if (distanceSample[0] < 0.2) {
                Sound.buzz();
                Button.LEDPattern(1);
                rightWheel.stop();
                leftWheel.stop();
                leftWheel.rotate(360);
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0);
            }

            // Kontrollerar att roboten inte har lämnat området, alltså bytt underlag
            ambient.fetchSample(colorSample, 0);
            if (Math.abs(lastCol - colorSample[0]) >= 0.02) {
                Sound.buzz();
                Button.LEDPattern(2);
                rightWheel.stop();
                leftWheel.stop();
                leftWheel.backward();
                rightWheel.backward();
                Delay.msDelay(800);
                leftWheel.flt();
                rightWheel.flt();
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0);
            }

            // Kontrollerar om roboten har krockat
            touch.fetchSample(touchSample, 0);
            if (touchSample[0] == 1) {
                // Spelar upp ljudfilen
                // Sound.playSample(soundFile, 100);
                Sound.buzz();
                rightWheel.stop();
                leftWheel.stop();
                rightWheel.rotate(360);
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0);
            }
        }

        leftWheel.close();
        rightWheel.close();
        colorSensor.close();
        distanceSensor.close();
        touchSensor.close();
    }
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [API-dokumentationen för leJOS EV3](https://lejos.sourceforge.io/ev3/docs/) beskriver klasserna för motorer, sensorer och knappar.
- [leJOS EV3 med Lego Mindstorms](../../programmering-1/01-introduktion/lejos-med-lego-mindstorms-ev3.md) i Programmering 1 beskriver också installationen och fler exempel.
- 🌐 [Ansluta EV3 till internet via USB](https://www.ev3dev.org/docs/tutorials/connecting-to-the-internet-via-usb/) från ev3dev kan hjälpa vid problem med USB-anslutningen.[^ev3dev]

[^mindstorms]: Lego meddelade i oktober 2022 att Mindstorms-serien skulle utgå vid årets slut och hänvisade i stället till Spike Prime från Lego Education. 🌐 [LEGO Mindstorms to be discontinued](https://brickset.com/article/84219/lego-mindstorms-to-be-discontinued).

[^asimov]: Asimov använde ordet i novellen ”Liar!”, som publicerades 1941. Enligt Oxford English Dictionary är det första belagda användningen av ordet. Originalet beskrev novellen som en bok. 🌐 [Liar! (short story), Wikipedia](https://en.wikipedia.org/wiki/Liar!_(short_story)).

[^i-robot]: Rekommenderad fördjupning: ”Liar!” ingår i Asimovs novellsamling _I, Robot_ (1950), på svenska _Jag, robot_. Novellerna handlar om hur robotar följer robotikens tre lagar och om vad som händer när lagarna kolliderar. 🌐⭐ [Jag, robot, Wikipedia](https://sv.wikipedia.org/wiki/Jag,_robot).

[^lejos]: Originalet beskrev leJOS som ett operativsystem utvecklat av universitet och högskolor. leJOS är ett öppet projekt som bygger på en liten Java Virtual Machine. På EV3 körs det från ett microSD-kort. 📖 [leJOS](https://lejos.sourceforge.io/ev3.php).

[^track3r]: Originalet länkade till Legos webbsida för TRACK3R, som inte längre finns. Byggbeskrivningen finns nu som pdf bland 🌐 [byggbeskrivningarna för set 31313](https://www.lego.com/sv-se/service/building-instructions/31313). Sidnumren i stegen gäller den tidigare webbsidan och kan skilja sig från pdf-filen.

[^version]: Originalet bad dig välja den senaste versionen om det fanns en nyare. leJOS EV3 0.9.1-beta från 2015 är fortfarande den senaste versionen.

[^tillagg]: Adressen till tillägget ger i dag HTTP 404, även den adress som Eclipse Marketplace hänvisar till (kontrollerat 2026-12-09). Om installationen inte går kan du kompilera och föra över programmet utan Eclipse. Kompilera mot leJOS-biblioteket i den uppackade katalogen, till exempel `javac --release 8 -cp <EV3_HOME>/lib/ev3/ev3classes.jar -d bin LeJosMotorTest.java`. Packa klasserna i en jar-fil vars manifest anger huvudklassen (`Main-Class`) och robotens leJOS-bibliotek (`Class-Path: /home/root/lejos/lib/ev3classes.jar /home/root/lejos/libjna/usr/share/java/jna.jar`), så som leJOS egna exempelprojekt gör. För över och starta programmet med verktyget `ev3scpupload` i katalogens `bin`: `ev3scpupload -n 10.0.1.1 -r LeJosMotorTest.jar /home/lejos/programs/LeJosMotorTest.jar`. Programmet hamnar då i menyn **Programs** på roboten.

[^kod]: Ändringar jämfört med originalet: stavningen av variablerna `leftWheel` och `rightWheel` är rättad, kommentarerna är vanliga kommentarer i stället för Javadoc-kommentarer, och motorerna och sensorerna stängs med `close` när programmet är klart. Sensorerna läses via `SampleProvider`, se [Sensorer](#sensorer). I `LeJosTest` skapas nu avståndssensorn, som saknades så att programmet inte kompilerade, och det oanvända `EV3`-objektet är borttaget.

[^java8]: leJOS EV3 kör Java 8 på roboten. Därför ska projektet kompileras för Java 8 även om datorn har en nyare JDK.

[^lage]: Metoder som `getDistanceMode()` och `getAmbientMode()` returnerar läget som en `SampleProvider` men byter inte sensorns aktuella läge. Originalet anropade metoden och läste sedan värdet direkt från sensorn. Det fungerade för IR-sensorns avstånd, som är sensorns första läge, men inte för färgsensorns läge för omgivande ljus. Originalet kallade dessutom IR-sensorn för ultraljudssensorn i det här steget.

[^ir]: Originalet beskrev värdet som centimeter. 📖 [API-dokumentationen för EV3IRSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3IRSensor.html) beskriver avståndet som mycket ungefärligt. Det effektiva mätområdet är ungefär 5–50 cm. Under området returneras 0 och över det positiv oändlighet.

[^gyro]: Exemplet innehåller ingen gyrosensor. Det använder en trycksensor i port 1, en ultraljudssensor i port 2 och en färgsensor i port 3. Ultraljudssensorn mäter avståndet i meter, därför jämförs värdet med 0,2. Originalet angav inte vilken avståndssensor exemplet använde.

[^ev3dev]: Originalet listade länken under rubriken ”Länkar Problem”. ev3dev är ett annat operativsystem för EV3, men anvisningarna om nätverk över USB kan hjälpa även med leJOS.
