---
titel: ev3dev med LEGO Mindstorms EV3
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
taggar: [java, lego-mindstorms, ev3, ev3dev, robotprogrammering]
---

# ev3dev med LEGO Mindstorms EV3

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Följ först ⭐ [Java på EV3 med ev3dev](../../extra/java/ev3dev.md). Du behöver en EV3, två stora drivmotorer och sensorerna för det exempel du väljer.[^historik]

## Bygg en modifierad TRACK3R

Bygg den banddrivna basen enligt steg 1 i 🌐 [LEGO:s bygginstruktioner för TRACK3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_TRACK3R.pdf). Montera IR-sensorn framåt för att upptäcka hinder och färgsensorn bredvid, riktad nedåt mot underlaget. Anpassa fästet efter delarna du använder.

![Modifierad TRACK3R med IR-sensorn framtill och färgsensorn riktad nedåt](../.img/01-introduktion/ev3dev-med-lego-mindstorms-ev3-modifierad-track3r.png)

Koppla vänster drivmotor till **B** och höger drivmotor till **C**. Exemplen använder **S1** för antingen IR-sensorn eller trycksensorn. Det sista exemplet använder dessutom färgsensor på **S3** och ultraljudssensor på **S4**. Om du använder andra portar måste du ändra portarna i koden.

| Motorportar | Sensorportar |
| :--- | :--- |
| ![EV3-enhetens motorportar A–D](../.img/01-introduktion/ev3dev-med-lego-mindstorms-ev3-motorportar.png) | ![EV3-enhetens sensorportar 1–4](../.img/01-introduktion/ev3dev-med-lego-mindstorms-ev3-sensorportar.png) |

## Kör ett program på EV3

Kopiera en av filerna nedan till mappen med `Ev3.java`. Följ kommandona i ⭐ [Java-guiden](../../extra/java/ev3dev.md). Lyft först upp roboten och kontrollera rotationsriktningen. Kör sedan på en fri yta utan kabel. Tryck på mittknappen och släpp den för att avsluta sensorexemplen. Du kan avbryta en rotation med mittknappen. Under en tidsbestämd paus kontrolleras knappen först när pausen är slut.

## Motorer

- 💻 [MotorTest.java](kod/ev3dev/MotorTest.java) kör båda motorerna framåt i fyra sekunder, stoppar dem, vrider höger motor 360 grader och backar sedan i två sekunder. Graderna avser motorns axel.
- 💻 [MotorRotation.java](kod/ev3dev/MotorRotation.java) nollställer vid start motorernas rotationsräknare och jämför dem efter en kort körning. Det kompenserar skillnaden genom att rotera vänster motor med motsvarande antal grader. Resultatet visar en korrigering av motorernas rotation. Robotens riktning påverkas också av underlag och slirning.

## Sensorer

När du skapar ett sensorobjekt anger du port, drivrutin och mätläge. Med `Ev3.Sensor distance = new Ev3.Sensor(1, "ir", "IR-PROX");` väljer du närhetsläget. Varje anrop till `distance.value()` hämtar ett heltal. Enheten beror på 📖 [mätläget](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/sensor_data.html).

- 💻 [UndvikHinder.java](kod/ev3dev/UndvikHinder.java) använder IR-sensorn på S1. Vid ett lågt närhetsvärde stannar roboten, vrider ena motorn och kör vidare. Tröskeln `20` ska kalibreras med roboten. IR-värdet är ett grovt närhetsvärde.[^ir]
- 💻 [Sensorer.java](kod/ev3dev/Sensorer.java) använder ultraljudssensorn på S4 med avstånd i millimeter, trycksensorn med värdet `1` vid kontakt och färgsensorn i rödljusläge. Roboten vrider höger motor vid kontakt, vrider vänster motor vid mindre än 200 mm och backar kort om underlagets reflektion avviker minst 5 procentenheter från startvärdet. Roboten ger en ljudsignal vid varje reaktion. När ingen sensor utlöser en reaktion kör den framåt. Prova sensorerna en i taget.

För att upptäcka svart tejp kan du mäta tejpen och underlaget i rödljusläge. Börja med sensorn på samma höjd som under körning och välj ett gränsvärde mellan mätvärdena. Rödljusläget mäter reflekterat rött ljus. Läget i originalets exempel, `getAmbientMode()`, mäter omgivande ljus.[^color]

## Uppgifter

1. Kör mot en vägg med en målmarkering. Placera ett ungefär 40 cm brett hinder i vägen. Programmera roboten så att den tar sig runt hindret och återvänder till rutten mot väggen.
2. Lägg en svart linje framför väggen. Mät reflektionen från linjen och underlaget, bestäm ett tröskelvärde och låt roboten stanna vid linjen.
3. Bygg en egen bana med hinder och svart tejp. Testa den med ditt program och låt sedan en klasskamrat prova.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- 🌐 [Originalguiden om Eclipse och leJOS](https://docs.google.com/document/d/1erB5PuZXfYeyYBXxIXI6ypXawuc6Yxpbuxdh8tcgihg/edit) visar den äldre macOS-miljön.

[^historik]: I leJOS skötte Eclipse överföringen och `SampleProvider` fyllde en array med mätvärden. Se [den historiska bilagan](historik-lejos.md) och 📖 [leJOS API](https://lejos.sourceforge.io/ev3/docs/).

[^ir]: Originalet beskrev IR-mätningen som centimeter. 📖 [API-dokumentationen för EV3IRSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3IRSensor.html) beskriver mätningen som grov och anger specialvärden utanför mätområdet.
[^color]: 📖 [API-dokumentationen för EV3ColorSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3ColorSensor.html) beskriver mätlägena för bland annat rött och omgivande ljus. 📖 [API-dokumentationen för EV3UltrasonicSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3UltrasonicSensor.html) anger meter som enhet.
