---
titel: leJOS med LEGO Mindstorms EV3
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
taggar: [java, lego-mindstorms, ev3, lejos, robotprogrammering]
---

# leJOS med LEGO Mindstorms EV3

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**Äldre material.** För att provköra exemplen behöver du en fysisk LEGO Mindstorms EV3 med **leJOS EV3 0.9.1-beta**, två drivmotorer och de sensorer som hör till respektive exempel. Guiden beskriver originalets Eclipse-flöde för leJOS. Exemplen använder Java 8.

## Bygg en modifierad TRACK3R

Bygg den banddrivna basen enligt steg 1 i 🌐 [LEGO:s bygginstruktioner för TRACK3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_TRACK3R.pdf). Montera IR-sensorn framåt för att upptäcka hinder och färgsensorn bredvid, riktad nedåt mot underlaget. Anpassa fästet efter delarna du använder.

![Modifierad TRACK3R med IR-sensorn framtill och färgsensorn riktad nedåt](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-modifierad-track3r.png)

Koppla vänster drivmotor till **B** och höger drivmotor till **C**. Exemplen använder **S1** för antingen IR-sensorn eller trycksensorn. Det sista exemplet använder dessutom färgsensor på **S3** och ultraljudssensor på **S4**. Om du använder andra portar måste du ändra portarna i koden.

| Motorportar | Sensorportar |
| :--- | :--- |
| ![EV3-enhetens motorportar A–D](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-motorportar.png) | ![EV3-enhetens sensorportar 1–4](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-sensorportar.png) |

## Förbered Eclipse för leJOS

1. Hämta 💻 [leJOS EV3 0.9.1-beta](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/) för din dator. Packa upp arkivet på macOS eller Linux. Om roboten behöver ett leJOS-kort följer du [Installera leJOS på EV3 med Mac](installera-lejos-pa-ev3.md) eller 💻 [projektets installationsguide](https://sourceforge.net/p/lejos/wiki/Installing%20leJOS/) för att förbereda ett microSD-kort med leJOS och en Java-miljö för EV3.
2. Installera Eclipse-tillägget enligt 💻 [leJOS instruktioner för Eclipse](https://sourceforge.net/p/lejos/wiki/Installing%20the%20Eclipse%20plugin/). Där används **Help → Install New Software**.
3. Öppna inställningarna för **leJOS EV3** i Eclipse och ställ in `EV3_HOME` på den uppackade leJOS-katalogen. Välj Java 8 som projektets kompilatornivå och kontrollera att robotens Java-miljö kan köra Java 8-program.
4. Starta roboten med sitt leJOS-kort och anslut EV3-enhetens PC-port till datorn med USB-kabeln. Använd robotens faktiska IP-adress om du behöver ange den i Eclipse. I originalets USB-konfiguration var adressen `10.0.1.1`.

## Kör ett program på EV3

Skapa ett **leJOS EV3 Project** i Eclipse. Lägg Java-filen för exemplet i projektets källkodsmapp. Om din fil ligger i ett namngivet paket, lägg till motsvarande `package`-rad överst. Högerklicka på klassen och välj **Run As → leJOS EV3 Program**. Tillägget bygger programmet, överför det till roboten och startar det. Följ statusen i Eclipse-konsolen.

Under överföringen visar EV3-enhetens display bilden nedan. När överföringen är klar försvinner bilden. Dra då ut USB-kabeln ur EV3-enheten.

![EV3-enhetens display under överföringen](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-overforing.png)

Se även 💻 [leJOS guide för att skapa och köra projekt](https://sourceforge.net/p/lejos/wiki/Developing%20with%20leJOS/).

Placera roboten med gott om utrymme för rörelse. De två sensorexemplen kan avslutas med EV3-enhetens mittknapp.

## Motorer

- 💻 [MotorTest.java](kod/lejos-ev3/MotorTest.java) kör båda motorerna framåt i fyra sekunder, stoppar dem, vrider höger motor 360 grader och backar sedan i två sekunder. Graderna avser motorns axel.
- 💻 [MotorRotation.java](kod/lejos-ev3/MotorRotation.java) nollställer motorernas rotationsräknare och jämför dem efter en kort körning. Det kompenserar skillnaden genom att rotera vänster motor med motsvarande antal grader. Resultatet visar en korrigering av motorernas rotation. Robotens riktning påverkas också av underlag och slirning.

## Sensorer

Välj ett mätläge på sensorn och spara det som en `SampleProvider`. Med `sampleSize()` får du antalet värden per mätning. `fetchSample(values, 0)` skriver mätvärdena i arrayen från index 0.

- 💻 [UndvikHinder.java](kod/lejos-ev3/UndvikHinder.java) använder IR-sensorn på S1. Vid ett lågt närhetsvärde stannar roboten, vrider ena motorn och kör vidare. Tröskeln `20` ska kalibreras med roboten. IR-värdet är ett grovt närhetsvärde.[^ir]
- 💻 [Sensorer.java](kod/lejos-ev3/Sensorer.java) använder ultraljudssensorn i meter, trycksensorn med värdet `1` vid kontakt och färgsensorn i rödljusläge. Roboten vrider höger motor vid kontakt, vrider vänster motor vid ett nära hinder och backar kort om underlagets reflektion skiljer sig från startvärdet. Den ljudsignalerar och kör sedan framåt igen. Prova sensorerna en i taget.

För att upptäcka svart tejp kan du mäta tejpen och underlaget i rödljusläge. Börja med sensorn på samma höjd som under körning och välj ett gränsvärde mellan mätvärdena. Rödljusläget mäter reflekterat rött ljus. Läget i originalets exempel, `getAmbientMode()`, mäter omgivande ljus.[^color]

## Uppgifter

1. Kör mot en vägg med en målmarkering. Placera ett ungefär 40 cm brett hinder i vägen. Programmera roboten så att den tar sig runt hindret och återvänder till rutten mot väggen.
2. Lägg en svart linje framför väggen. Mät reflektionen från linjen och underlaget, bestäm ett tröskelvärde och låt roboten stanna vid linjen.
3. Bygg en egen bana med hinder och svart tejp. Testa den med ditt program och låt sedan en klasskamrat prova.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [Robotik med Lego Mindstorms](../../programmering-2/11-robotik-med-lego-mindstorms/robotik-med-lego-mindstorms.md) i Programmering 2 visar hur du förbereder Eclipse för leJOS, bygger roboten och programmerar motorer och sensorer.

### Externa resurser

- 📖 [API-dokumentationen för leJOS EV3](https://lejos.sourceforge.io/ev3/docs/) beskriver klasserna för motorer, sensorer och knappar.

[^ir]: Originalet beskrev IR-mätningen som centimeter. 📖 [API-dokumentationen för EV3IRSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3IRSensor.html) beskriver mätningen som grov och anger specialvärden utanför mätområdet.
[^color]: 📖 [API-dokumentationen för EV3ColorSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3ColorSensor.html) beskriver mätlägena för bland annat rött och omgivande ljus. 📖 [API-dokumentationen för EV3UltrasonicSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3UltrasonicSensor.html) anger meter som enhet.
