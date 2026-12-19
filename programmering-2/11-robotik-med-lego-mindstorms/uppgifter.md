---
titel: Uppgifter i robotik med Lego Mindstorms
kurs: programmering-2
moment: 11-robotik-med-lego-mindstorms
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, robotik, ev3dev, lego-mindstorms, ev3, sensorer, pid]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i robotik med Lego Mindstorms

_Programmering 2 · Moment 11 · Robotik med Lego Mindstorms · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Läs [Robotik med Lego Mindstorms](robotik-med-lego-mindstorms.md) innan du börjar. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Robotik handlar inte enbart om programmering. Vilka fler ingenjörsdiscipliner ingår?
2. Vilka är de viktigaste delarna i en fungerande robot?
3. Ge exempel på maskiner i vardagen som räknas till robotik.
4. Varför är efterfrågan stor på personer med kunskaper i robotik?

## Praktiska uppgifter

### Uppgift 1

Gör klart exemplen i genomgången. Visa upp och förklara hur koden i exemplet [Undvik hinder genom att mäta avståndet](robotik-med-lego-mindstorms.md#undvik-hinder-️) fungerar.

### Uppgift 2

Roboten ska köra rakt fram mot en vägg med en markör. På vägen dyker ett hinder upp som är ungefär 40 cm brett. Roboten ska väja för hindret och sedan återgå till sin planerade rutt.

Pilarna visar robotens väg och den prickade linjen visar den ursprungliga rutten. Roboten svänger vid punkterna 1–4.

```mermaid
block-beta
    columns 9
    robot["🤖 Robot"] space p1(("1")) space hinder["Hinder<br>cirka 40 cm"] space p4(("4")) space vagg["Vägg med<br>markör"]
    space:9
    space:2 p2(("2")) space:3 p3(("3")) space:2

    robot --> p1
    p1 -.- hinder
    hinder -.- p4
    p1 --> p2
    p2 --> p3
    p3 --> p4
    p4 --> vagg

    style hinder stroke-width:3px
    style vagg stroke-width:3px
```

### Uppgift 3

Framför väggen finns en svart linje. När ljussensorn (färgsensorn) upptäcker linjen ska roboten stanna.

Testa ljussensorn på olika underlag och se vilka värden den ger. Använd läget för omgivande ljus som i exemplet [Övriga sensorer](robotik-med-lego-mindstorms.md#övriga-sensorer).[^lage]

Skissen visar de delar du behöver. Byt `THRESHOLD` mot ett gränsvärde som du har mätt fram.[^skiss]

```java
Ev3.Sensor light = new Ev3.Sensor(3, "color", "COL-AMBIENT");

// I while-loopen
if (light.value() >= THRESHOLD) {
    // Stanna roboten.
}
```

### Uppgift 4

**C-nivå.** Gör [Miniprojekt 3.1](../../programmering-1/06-klasser-och-objekt/miniprojekt-3-1.md) om linjeföljning med PID. Visa upp och förklara hur PID-regulatorn fungerar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^lage]: Läget för omgivande ljus, `COL-AMBIENT`, mäter ljuset runt sensorn i procent. Läget för reflekterat ljus, `COL-REFLECT`, mäter i stället hur mycket rött ljus underlaget reflekterar och fungerar ofta bättre för att upptäcka en svart linje. 📖 [Mätlägen för EV3](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/sensor_data.html) beskriver lägena. I leJOS hette lägena `getAmbientMode()` och `getRedMode()`.

[^skiss]: I leJOS lästes värdet med `fetchSample()` från den `SampleProvider` som `getAmbientMode()` returnerade. Med ev3dev anger du läget när du skapar `Ev3.Sensor`, och `value()` läser ett värde i taget. Se även fotnoten om lägen i [genomgången](robotik-med-lego-mindstorms.md#sensorer).
