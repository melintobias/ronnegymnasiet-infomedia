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
taggar: [java, robotik, lejos, lego-mindstorms, ev3, sensorer, pid]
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

Gör klart exemplen i genomgången. Visa upp och förklara hur koden i exemplet [Undvik hinder genom att mäta avståndet](robotik-med-lego-mindstorms.md#undvik-hinder-genom-att-mäta-avståndet) fungerar.

### Uppgift 2

Roboten ska köra rakt fram mot en vägg med en markör. På vägen dyker ett hinder upp som är ungefär 40 cm brett. Roboten ska väja för hindret och sedan återgå till sin planerade rutt.

![Roboten kör mot väggen, svänger runt hindret och återvänder till den streckade linjen.](../.img/11-robotik-med-lego-mindstorms/uppgifter-hinder.png)

### Uppgift 3

Framför väggen finns en svart linje. När ljussensorn (färgsensorn) upptäcker linjen ska roboten stanna.

Testa ljussensorn på olika underlag och se vilka värden den ger. Använd läget för omgivande ljus som i exemplet [Övriga sensorer](robotik-med-lego-mindstorms.md#övriga-sensorer).[^lage]

Skissen visar de delar du behöver. Byt `THRESHOLD` mot ett gränsvärde som du har mätt fram.[^skiss]

```java
EV3ColorSensor colorSensor = new EV3ColorSensor(SensorPort.S3);
SampleProvider light = colorSensor.getAmbientMode();
float[] colorSample = new float[light.sampleSize()];

// I while-loopen
light.fetchSample(colorSample, 0);
if (colorSample[0] >= THRESHOLD) {
    // Stanna roboten.
}
```

### Uppgift 4

**C-nivå.** Gör [Miniprojekt 3.1](../../programmering-1/07-klasser-och-objekt/miniprojekt-3-1.md) om linjeföljning med PID. Visa upp och förklara hur PID-regulatorn fungerar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^lage]: Läget för omgivande ljus, `getAmbientMode()`, mäter ljuset runt sensorn. Rödljusläget, `getRedMode()`, mäter i stället hur mycket rött ljus underlaget reflekterar och fungerar ofta bättre för att upptäcka en svart linje. 📖 [API-dokumentationen för EV3ColorSensor](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/sensor/EV3ColorSensor.html) beskriver lägena.

[^skiss]: Originalet läste värdet direkt från sensorn med `colorSensor.fetchSample(colorSample, 0)` efter anropet `colorSensor.getAmbientMode()` och använde en array med tre platser. Anropet byter inte sensorns läge, så skissen läser i stället från den `SampleProvider` som metoden returnerar. Arrayens storlek hämtas med `sampleSize()`. Se även fotnoten om lägen i [genomgången](robotik-med-lego-mindstorms.md#sensorer).
