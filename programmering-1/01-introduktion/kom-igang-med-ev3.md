---
titel: Kom igång med EV3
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
taggar: [java, ev3dev, lego-mindstorms, ev3]
---

# Kom igång med EV3

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Börja med ⭐ [Java på EV3 med ev3dev](../../extra/java/ev3dev.md). Följ guiden tills roboten visar en hälsning och du kan vrida en motor med trycksensorn.[^historik]

## Prova flera sensorer

Bygg en [modifierad TRACK3R](ev3dev-med-lego-mindstorms-ev3.md#bygg-en-modifierad-track3r). Kör 💻 [Sensorer.java](kod/ev3dev/Sensorer.java) med trycksensorn på port 1, färgsensorn på 3 och ultraljudssensorn på 4. Undersök [hur roboten reagerar](ev3dev-med-lego-mindstorms-ev3.md#sensorer).[^program]

Har du en gyrosensor? Anslut den till port 2 och håll roboten stilla när du startar 💻 [Gyro.java](kod/ev3dev/Gyro.java). Programmet visar hur många grader roboten har vridits från startläget. Tryck på mittknappen och släpp den för att avsluta.

- `left.position()` ger vänster motors rotation i grader. Mät hur långt roboten kommer på ett varv.
- För över en WAV-fil till robotens hemkatalog med `scp`. Med `new ProcessBuilder("aplay", "ljud.wav").start().waitFor()` kan du spela den i en `main`-metod med `throws Exception`. Se 💻 [ev3dev:s ljudkommandon](https://github.com/ev3dev/ev3dev-lang-python/blob/ev3dev-stretch/ev3dev2/sound.py).

## Uppgift

Skriv ett program som först skriver ut texten ”Hej EV3” på displayen. Sedan ska roboten köra framåt och mäta avståndet till hinder med ultraljudssensorn. När roboten är mindre än 0,2 meter från ett hinder ska den stanna, backa snett bakåt och sedan köra rakt fram igen. Programmet avslutas när du trycker på mittknappen på EV3-enheten och släpper den.

Flödesschemat visar hur programmet ska fungera.[^flode]

```mermaid
flowchart TD
    start([Start]) --> init[Initiera EV3, motorer, ultraljudssensor och mittknappen]
    init --> hej[/Skriv ut ”Hej EV3”/]
    hej --> knapp{Har du tryckt på mittknappen och släppt den?}
    knapp -- Ja --> stopp([Stopp])
    knapp -- Nej --> fram[Kör framåt]
    fram --> mat[/"avstånd = distance.value() i millimeter"/]
    mat --> hinder{"avstånd < 200?"}
    hinder -- Nej --> knapp
    hinder -- Ja --> stanna[Stanna]
    stanna --> backa[Backa]
    backa --> paus[Pausa 500 ms]
    paus --> vrid["left.rotate(90)"]
    vrid --> knapp
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^historik]: Tidigare användes leJOS, Oracles Java-miljö och ett tillägg till Eclipse. Se [den historiska bilagan](historik-lejos.md).

[^program]: Originalet visade hela programmet, `LeJosTest.java`, i guiden. `Sensorer.java` är samma program utan gyrosensorn. Det använder färgsensorns rödljusläge i stället för läget för omgivande ljus och stoppar motorerna när programmet avslutas. Gränsvärdet för ändrad reflektion är 5 procentenheter i stället för originalets 2. Se [ev3dev med LEGO Mindstorms EV3](ev3dev-med-lego-mindstorms-ev3.md#sensorer). Originalet hämtade dessutom gyrosensorns vinkelläge utan att använda det, så programmet skrev ut vinkelhastigheten i stället för vinkeln. `Gyro.java` läser vinkelläget.

[^flode]: Originalets flödesschema använde `key->isUp`, `sensor[0]` och `leftWeel`. Här används samma namn som i texten och koden.
