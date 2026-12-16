---
titel: Uppgifter i introduktionen till Java
kurs: programmering-1
moment: 02-introduktion-till-java
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, variabler, datatyper, operatorer, inmatning]
---

# Uppgifter i introduktionen till Java

_Programmering 1 · Moment 2 · Introduktion till Java · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](introduktion-till-java.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Hur namnger man enligt camelCase
   1. klasser?
   2. variabler?
2. Vilken eller vilka datatyper lagrar
   1. heltal?
   2. tecken?
   3. flyttal?
3. Vad ska du tänka på när du tilldelar
   1. en `char`-variabel ett tecken?
   2. en `String`-variabel en text?
4. Fungerar följande rad? Motivera.

   ```java
   int helTal = 'a';
   ```

5. Vilka värden får variablerna?
   1. `int x = 5 / 3;`
   2. `int y = (int) 1.99;`
   3. `double z = 5 / 3;`
6. Vilket värde har variabeln `v` efter varje steg? Stegen körs i ordning.
   1. `int v = 5 % 3;`
   2. `v++;`
   3. `v += 5;`
   4. `v *= 2;`

## Praktiska uppgifter

Skriv programmen så att de är välkommenterade och luftiga, det vill säga med tomma rader mellan kodens delar.

### Uppgift 1

Skriv ett program som ger utskriften nedan. Läs om specialtecken i avsnittet [Klasser och utskrifter](introduktion-till-java.md#klasser-och-utskrifter).

```text
Detta är tecknet snabel-a '@' och här kommer en "sträng".
```

Lägg också in ett medvetet logiskt fel i programmet. Visa felet för läraren innan du rättar det.

### Uppgift 2

Skriv ett program som läser in längden och bredden på en rektangel och skriver ut rektangelns area.

### Uppgift 3

Skriv ett program som läser in en temperatur i grader Fahrenheit och skriver ut den i grader Celsius. Använd formeln

*C* = (*F* − 32) · 5 / 9

Tänk på heltalsdivisionen: `5 / 9` blir `0` i Java om båda talen är heltal.[^celsius]

### Uppgift 4

Skriv ett program som läser in en tid i sekunder och skriver ut den i timmar, minuter och sekunder. Använd division och modulus som i exemplet med 3 725 sekunder i avsnittet [Aritmetik](introduktion-till-java.md#aritmetik).

### Uppgift 5

Skriv ett program som läser in tre personers ålder som heltal och skriver ut medelåldern.

Exempel på körning:

```text
Ange ålder för 3 personer
12
11
15
Medelåldern = 12.666666666666666 år
```

### Uppgift 6

**C-nivå.** Skriv ett program som läser in ett belopp i kronor och skriver ut hur många sedlar och mynt av valörerna 200, 100, 50, 20, 5 och 1 kr som behövs för beloppet.[^valorer] Utgå från programmet i uppgift 4. Rita också ett flödesschema för programmet.

Exempel på körning:

```text
Ange ett belopp i kr
793
793 kr = 3x200kr + 1x100kr + 1x50kr + 2x20kr + 0x5kr + 3x1kr
```

### Uppgift 7

Vilken typ av fel var vanligast när du gjorde uppgift 1–6: syntaxfel, exekveringsfel eller logiska fel?

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^celsius]: Originalet använde faktorn 0,56, som är en avrundning av 5/9 ≈ 0,5556.

[^valorer]: Uppgiften använder ett urval av valörerna. Sverige har i dag sedlarna 20, 50, 100, 200, 500 och 1 000 kr och mynten 1, 2, 5 och 10 kr. 🌐 [Riksbanken om sedlar](https://www.riksbank.se/sv/betalningar--kontanter/sedlar--mynt/sedlar/) och 🌐 [om mynt](https://www.riksbank.se/sv/betalningar--kontanter/sedlar--mynt/mynt/).
