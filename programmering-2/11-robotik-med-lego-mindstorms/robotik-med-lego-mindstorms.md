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
taggar: [java, robotik, ev3dev, lego-mindstorms, ev3, sensorer, motorer]
---

# Robotik med Lego Mindstorms

_Programmering 2 · Moment 11 · Robotik med Lego Mindstorms · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

> [!NOTE]
> Lego slutade sälja Mindstorms vid utgången av 2022.[^mindstorms] Du behöver en Lego Mindstorms EV3 med ev3dev för att köra exemplen.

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
- **ev3dev** är ett Linuxsystem som du startar från ett microSD-kort i roboten.[^lejos]
- **Java** använder du för att skriva programmen. Du väljer själv om du skriver koden i Eclipse eller en annan editor. Du bygger programmen i terminalen.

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

## Förbered roboten

Följ ⭐ [Java på EV3 med ev3dev](../../extra/java/ev3dev.md). Prova båda mallarna innan du kör exemplen nedan. Anslut vänster motor till **B** och höger motor till **C**. Lyft upp roboten när du testar motorerna första gången.

## Programmera roboten

I det här avsnittet programmerar du roboten. Syftet är att du ska lära dig styra motorer och läsa av sensorer.

> [!IMPORTANT]
> Det är viktigt att veta vilka portar motorerna och sensorerna är kopplade till. Du kan behöva ändra i koden om du har använt andra portar än exemplen.

Koden finns som körbara filer i mappen 💻 [`kod`](kod/).[^kod]

### Kör och sväng

Kopiera 💻 [MotorProv.java](kod/motor/MotorProv.java) till mappen med `Ev3.java`. Byt ut `Hej.java` och `Hej` i guidens kommandon mot `MotorProv.java` och `MotorProv`. Kör utan kabel på en fri yta. Roboten kör framåt i fyra sekunder, vrider höger motor ett varv och backar i två sekunder. Tryck på bakåtknappen om du behöver avbryta.

```java
public class MotorProv {
    public static void main(String[] args) {
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            // Kör framåt i fyra sekunder och bromsa båda hjulen.
            left.forward();
            right.forward();
            Ev3.pause(4000);
            left.stop();
            right.stop();

            // Vänta tills höger hjul har roterat ett helt varv.
            right.rotate(360);

            // Backa i två sekunder och stanna.
            left.backward();
            right.backward();
            Ev3.pause(2000);
            left.stop();
            right.stop();
        }
    }
}
```

### Räta ut roboten

Det går att synkronisera motorerna, men här styr vi dem var för sig. De får sina stoppkommandon efter varandra och kan stanna vid olika tidpunkter. Om det ena hjulet rullar lite längre kan roboten hamna i en liten vinkel. I 💻 [RataUt.java](kod/rata-ut/RataUt.java) nollställs räknarna när motorobjekten skapas. `position()` ger antalet grader som motoraxeln har vridits. Rotation bakåt räknas negativt.

Bromsa båda hjulen och vänta tills de står stilla. Beräkna sedan skillnaden mellan höger och vänster motors rotation. Om vänster hjul stannade först får det rotera ikapp. Om det har gått längre får det i stället rotera bakåt. Prova vad som händer på olika underlag. Om hjulen slirar kan roboten fortfarande stå snett.

```java
public class RataUt {
    public static void main(String[] args) {
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            // När motorobjekten skapas nollställs räknarna.

            // Kör i två sekunder och stoppa vänster motor först.
            left.forward();
            right.forward();
            Ev3.pause(2000);
            left.stop();
            right.stop();

            // Bromsarna verkar direkt, men hjulen kan fortsätta rulla en stund.
            left.waitUntilStopped();
            right.waitUntilStopped();

            // Låt vänster hjul ta igen skillnaden i grader.
            int difference = right.position() - left.position();
            left.rotate(difference);
        }
    }
}
```

### Mer styrning av motorer

I det här exemplet kör roboten rakt fram en bestämd sträcka, angiven i grader, och byter sedan riktning. Därefter kör roboten framåt en bestämd sträcka innan den stannar och programmet avslutas.

I 💻 [RobotOneTest.java](kod/rakt-fram/RobotOneTest.java) sätter du hastigheten till 700 grader per sekund före start. Motorn använder det inställda värdet när du skickar körkommandot. Se 📖 [ev3dev:s motordokumentation](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/motors.html). Med `true` går programmet direkt vidare och startar nästa motor. `waitComplete()` väntar på höger motor innan roboten svänger. Prova att ta bort `, true` i första anropet. Vad händer med vägen som roboten tar? Utan `true` hinner höger motor vrida sig alla 3 600 grader innan vänster motor startar.

```java
public class RobotOneTest {
    public static void main(String[] args) {
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            // Ange hastigheten i grader per sekund före start.
            left.setSpeed(700);
            right.setSpeed(700);

            // Starta höger motor och låt vänster börja direkt efter.
            right.rotate(3600, true);
            left.rotate(3600);
            right.waitComplete();

            // Sväng genom att vrida bara höger hjul bakåt.
            right.rotate(-820);

            // Kör framåt igen och vänta in båda hjulen.
            right.rotate(1500, true);
            left.rotate(1500);
            right.waitComplete();
        }
    }
}
```

### Sensorer

Alla sensorer i exemplen fungerar på liknande sätt. En sensor kan mäta olika saker och har därför olika lägen. Färgsensorn kan till exempel mäta omgivande ljus eller reflekterat rött ljus. Ett läge kan ge ett, två eller tre värden, ibland fler. I läget `RGB-RAW` får du tre värden för rött, grönt och blått.

1. Koppla IR-sensorn till port **1**. Skapa ett objekt med `Ev3.Sensor distance = new Ev3.Sensor(1, "ir", "IR-PROX");`. Parametrarna anger port, drivrutin och mätläge.[^lage]
2. Läs ett värde med `int proximity = distance.value();`. Läget ger bara ett värde. När ett mätläge ger flera värden ligger de i separata filer, `value0`, `value1` och så vidare. Hjälparklassen läser det första.
3. Testa villkoret `proximity < 20`. Flytta handen framför sensorn och ta reda på var gränsen går. Värdet anger närhet i procent.[^ir]

```java
if (proximity < 20) {
    System.out.println("Hinder!");
}
```

#### Undvik hinder

En `while`-slinga upprepar kodblocket så länge villkoret är sant. Varje varv läser programmet ett nytt värde från IR-sensorn.

När värdet är mindre än 20 i 💻 [SensorTest.java](kod/hinder/SensorTest.java) stannar roboten, tänder lamporna och vrider vänster motor −720°. När vägen är fri kör den framåt igen. Prova att växla mellan grönt, rött och båda färgerna med de två argumenten till `Ev3.light`. Det första styr rött och det andra grönt.

Tryck på mittknappen och släpp den för att lämna slingan. Du kan också avbryta rotationen på det sättet.

```java
public class SensorTest {
    public static void main(String[] args) {
        // Välj IR-sensorns närhetsläge på port 1.
        Ev3.Sensor distance = new Ev3.Sensor(1, "ir", "IR-PROX");
        Ev3.stopOnEnter();
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            Ev3.light(false, false);
            // Läs ett nytt värde varje varv tills mittknappen har släppts.
            while (!Ev3.stopped()) {
                if (distance.value() < 20) {
                    // Stanna, tänd grönt och sväng undan från hindret.
                    left.stop();
                    right.stop();
                    Ev3.light(false, true);
                    left.rotate(-720);
                    Ev3.light(false, false);
                } else {
                    // Vägen är fri.
                    left.forward();
                    right.forward();
                }
                Ev3.pause(50);
            }
        } finally {
            Ev3.light(false, false);
        }
    }
}
```

#### Övriga sensorer

Använd 💻 [SensorProv.java](kod/sensorer/SensorProv.java) som uppslag när du väljer sensorer för egna program. Alla tre måste vara inkopplade när du startar exemplet. Om någon saknas avbryts programmet.

Anslut trycksensorn till **1**, ultraljudssensorn till **2** och färgsensorn till **3**. Skolans enda gyrosensor behövs inte här.[^gyro] Programmet sparar ljusvärdet vid start och jämför sedan varje nytt värde med det. Prova en reaktion i taget.

- Tryck på trycksensorn för att simulera en krock. Höger motor ska vridas ett varv.
- Håll ett hinder närmare än 20 cm. I läget `US-DIST-CM` har värdet en decimal. Råvärdet 200 betyder därför 20,0 cm. Vänster motor ska vridas ett varv.
- Skugga färgsensorn. Om det omgivande ljuset ändras minst två procentenheter från startvärdet ska roboten backa i 800 ms. Målet är att upptäcka när roboten lämnar ett område eller byter underlag. Omgivande ljus påverkas också av skuggor. Byt till `COL-REFLECT` och mät underlagen om du vill upptäcka gränsen mellan dem.

```java
public class SensorProv {
    public static void main(String[] args) throws Exception {
        // Välj mätläge för varje sensor innan roboten börjar röra sig.
        Ev3.Sensor touch = new Ev3.Sensor(1, "touch", "TOUCH");
        Ev3.Sensor color = new Ev3.Sensor(3, "color", "COL-AMBIENT");
        Ev3.Sensor distance = new Ev3.Sensor(2, "us", "US-DIST-CM");
        // Spara ljuset vid start för att kunna upptäcka förändringar.
        int initialLight = color.value();
        Ev3.stopOnEnter();

        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            Ev3.light(false, false);
            // Läs sensorerna tills du trycker på mittknappen och släpper den.
            while (!Ev3.stopped()) {
                // En krock har tryckt in sensorn. Vrid höger hjul.
                if (touch.value() == 1) {
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    // Du kan även spela upp en överförd ljudfil:
                    // new ProcessBuilder("aplay", "gab_sound.wav").start().waitFor();
                    right.rotate(360);
                } else if (distance.value() < 200) {
                    // Hindret är närmare än 200 mm. Vrid vänster hjul.
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    Ev3.light(false, true);
                    left.rotate(360);
                } else if (Math.abs(initialLight - color.value()) >= 2) {
                    // Ljuset har ändrats. Backa tillbaka in i området.
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    Ev3.light(true, false);
                    left.backward();
                    right.backward();
                    Ev3.pause(800);
                    left.stop();
                    right.stop();
                } else {
                    left.forward();
                    right.forward();
                }
                Ev3.light(false, false);
                Ev3.pause(50);
            }
        } finally {
            Ev3.light(false, false);
        }
    }
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [ev3dev:s mätlägen](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/sensor_data.html) anger enhet och antal decimaler för varje sensor.
- [ev3dev med LEGO Mindstorms EV3](../../programmering-1/01-introduktion/ev3dev-med-lego-mindstorms-ev3.md) i Programmering 1 innehåller fler exempel.
- 📖 [Ansluta EV3 via USB](https://www.ev3dev.org/docs/tutorials/connecting-to-the-internet-via-usb/) kan hjälpa vid anslutningsproblem.[^ev3dev]

[^mindstorms]: Lego meddelade i oktober 2022 att Mindstorms-serien skulle utgå vid årets slut och hänvisade i stället till Spike Prime från Lego Education. 🌐 [LEGO Mindstorms to be discontinued](https://brickset.com/article/84219/lego-mindstorms-to-be-discontinued).

[^asimov]: Asimov använde ordet i novellen ”Liar!”, som publicerades 1941. Enligt Oxford English Dictionary är det första belagda användningen av ordet. Originalet beskrev novellen som en bok. 🌐 [Liar! (short story), Wikipedia](https://en.wikipedia.org/wiki/Liar!_(short_story)).

[^i-robot]: Rekommenderad fördjupning: ”Liar!” ingår i Asimovs novellsamling _I, Robot_ (1950), på svenska _Jag, robot_. Novellerna handlar om hur robotar följer robotikens tre lagar och om vad som händer när lagarna kolliderar. 🌐⭐ [Jag, robot, Wikipedia](https://sv.wikipedia.org/wiki/Jag,_robot).

[^lejos]: Tidigare användes 📖 [leJOS](https://lejos.sourceforge.io/ev3.php) och ett särskilt Eclipse-tillägg. [Den historiska bilagan](../../programmering-1/01-introduktion/historik-lejos.md#eclipse-i-programmering-2) visar installationen, Java 8 och överföringen.

[^track3r]: Originalet länkade till Legos webbsida för TRACK3R, som inte längre finns. Byggbeskrivningen finns nu som pdf bland 🌐 [byggbeskrivningarna för set 31313](https://www.lego.com/sv-se/service/building-instructions/31313). Sidnumren i stegen gäller den tidigare webbsidan och kan skilja sig från pdf-filen.

[^kod]: I leJOS användes `SampleProvider` och `close()`. I dag läser `Ev3.Sensor` ett värde i taget. Motorerna stannar automatiskt när programmet lämnar `try`-blocket. I originalets sista exempel saknades avståndssensorn i koden. Här prioriteras kontakt före avstånd och ljus om flera sensorer reagerar samtidigt.

[^lage]: I leJOS returnerade metoder som `getDistanceMode()` och `getAmbientMode()` läget som en `SampleProvider` men bytte inte sensorns aktuella läge. Originalet anropade metoden och läste sedan värdet direkt från sensorn. Det fungerade för IR-sensorns avstånd, som är sensorns första läge, men inte för färgsensorns läge för omgivande ljus. Originalet kallade dessutom IR-sensorn för ultraljudssensorn i det här steget.

[^ir]: Originalet beskrev värdet som centimeter. 📖 [API-dokumentationen för EV3IRSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3IRSensor.html) beskriver avståndet som mycket ungefärligt. Det effektiva mätområdet är ungefär 5–50 cm. I leJOS returnerades 0 under området och positiv oändlighet över det.

[^gyro]: Originalet angav inte vilken avståndssensor som användes. I leJOS angavs ultraljudssensorns avstånd i meter. Har du tillgång till en gyrosensor kan du också prova 💻 [Gyro.java](../../programmering-1/01-introduktion/kod/ev3dev/Gyro.java) på port 2 i stället för ultraljudssensorn.

[^ev3dev]: Originalet listade länken under rubriken ”Länkar Problem”.
