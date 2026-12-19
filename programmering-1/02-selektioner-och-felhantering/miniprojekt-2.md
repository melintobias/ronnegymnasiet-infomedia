---
titel: Miniprojekt 2
kurs: programmering-1
moment: 02-selektioner-och-felhantering
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, spelprogrammering, selektion, kollisionshantering]
licens: CC-BY-NC-SA-4.0
---

# Miniprojekt 2

_Programmering 1 · Moment 2 · Selektioner och felhantering · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

**Projektet bygger vidare på [Miniprojekt 1.1](../01-introduktion/miniprojekt-1-1.md), och nu ska spelet förbättras. Har du inte importerat projektet finns det i mappen 💻 [kod/miniprojekt-1](../01-introduktion/kod/miniprojekt-1/). Instruktioner finns i Miniprojekt 1.1.** Fortsätt i samma repo och gör en commit när en uppgift fungerar. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Programmet

Du skriver bara kod i `GameUpdate.java`. I klassen finns fyra variabler:

```java
int greenX = 900, greenY = 200;
int greyX = 10, greyY = 200;
```

Variablerna är koordinaterna för de två flygplanen, ett grönt och ett grått. När en tangent är nedtryckt körs metoden som hör till tangenten. Den här metoden körs när vänster piltangent är nedtryckt:

```java
/**
 * Anropas då vänster piltangent trycks ner
 */
public void leftKey() {
    greenX = 10;
}
```

Skärmens koordinatsystem har origo i det övre vänstra hörnet, och y-koordinaten ökar nedåt. I spelet har det nedre högra hörnet koordinaten (1024, 720).

![Skärmens koordinatsystem med origo (0, 0) uppe till vänster, x-axeln till 1024 åt höger och y-axeln till 720 nedåt.](../.img/02-selektioner-och-felhantering/miniprojekt-2-koordinatsystem.png)

När en bild ritas ut på en koordinat hamnar bildens övre vänstra hörn där.

![Det grå planet i en rektangel. Koordinaten (greyX, greyY) pekar på rektangelns övre vänstra hörn.](../.img/02-selektioner-och-felhantering/miniprojekt-2-bildens-koordinat.png)

## Uppgift 1

När du styr planen märker du att de kan flyga utanför skärmen.

Se till att planen inte kan lämna skärmen. Då behöver du veta hur breda och höga bilderna av planen är. Ta reda på det, till exempel genom att öppna bilderna i mappen `res`.

## Uppgift 2

**A-nivå.** Kollisionshantering är viktigt i spelprogrammering. Programmet måste kunna avgöra när två föremål krockar.

Ett sätt är att undersöka om bilderna överlappar varandra. Bilderna är rektangulära, så det räcker att jämföra två rektanglar.

![Det grå och det gröna planet, var och ett i en rektangel. Rektanglarna överlappar varandra.](../.img/02-selektioner-och-felhantering/miniprojekt-2-kollision.png)

Se till att planen flyttas tillbaka till sina startlägen när de kolliderar. Skissa först rektanglarna i ett enkelt koordinatsystem och ta reda på vilka villkor som gäller när de överlappar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
