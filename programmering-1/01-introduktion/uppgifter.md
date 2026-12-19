---
titel: Uppgifter i introduktionen
kurs: programmering-1
moment: 01-introduktion
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [programmering, java, flödesschema, eclipse, begrepp, variabler, datatyper, operatorer, inmatning]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i introduktionen

_Programmering 1 · Moment 1 · Introduktion · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Använd genomgångarna [Introduktion till Programmering 1](introduktion-till-programmering.md) och [Introduktion till Java](introduktion-till-java.md). Till diskussionsuppgiften använder du [Programmering i samhället](programmering-i-samhallet.md). Du börjar med att installera utvecklingsmiljön och skriva ditt första program. Sedan planerar du program med flödesscheman och skriver dem i Java. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Kom igång

1. Installera JDK och Eclipse enligt [genomgången](introduktion-till-programmering.md#installera-java-development-kit-jdk).
2. Skapa klassen `HelloWorld` enligt [Kom igång med Eclipse](introduktion-till-programmering.md#kom-igång-med-eclipse). Programmet ska skriva ut `Hej världen!` och sedan ditt namn i konsolen med `System.out.println()`. Skriv en kommentar överst i klassen som beskriver programmet.[^robot]

   ```text
   Hej världen!
   Anna Andersson
   ```

   Tips: avsluta satserna med semikolon och omge `main`-metoden med klammerparenteser. Läs om utskrifter i [Klasser och utskrifter](introduktion-till-java.md#klasser-och-utskrifter).

## Teoriuppgifter

### Programmering och datorer

Använd [Introduktion till Programmering 1](introduktion-till-programmering.md).

1. Vad kallas de instruktioner som datorns processor kan tolka?
2. Vad är assembler?
3. Vilka är fördelarna med högnivåspråk jämfört med lågnivåspråk?
4. Hur kan datorn köra ett program som är skrivet i ett högnivåspråk?
5. Vad är byteskod, och vad gör Java Virtual Machine (JVM)?
6. Ta reda på fem programmeringsspråk och vad de används till.
7. Vad är en
   1. sekvens?
   2. selektion?
   3. iteration?
8. Vad är en variabel?
9. Förklara begreppet exekveringsmiljö (runtime environment). Ge exempel på olika exekveringsmiljöer.
10. Rita ett flödesschema för ett program som
    - läser in två tal,
    - beräknar summan av talen och
    - skriver ut summan.
11. **C-nivå.** Rita ett flödesschema för ett program som
    - läser in en täljare och en nämnare,
    - skriver ut ”Nolldivision” och avslutas om nämnaren är 0,
    - annars beräknar kvoten och skriver ut den.
12. **A-nivå.** Vilken matematisk beräkning gör flödesschemat nedan?

    ```mermaid
    flowchart TD
        start([Start]) --> las_a[/Läs in ett heltal a/]
        las_a --> las_n[/Läs in ett heltal n/]
        las_n --> i[i = 0]
        i --> p[p = 1]
        p --> villkor{i < n}
        villkor -- true --> mult[p = p * a]
        mult --> oka[Öka i med 1]
        oka --> villkor
        villkor -- false --> skriv[/Skriv: p/]
        skriv --> stopp([Stopp])
    ```

13. **A-nivå.** Flödesschemat i uppgift 12 fungerar inte som tänkt om *n* är negativt. Ändra flödesschemat så att det fungerar även då.

### Java

Använd [Introduktion till Java](introduktion-till-java.md).

14. Hur namnger man enligt camelCase
    1. klasser?
    2. variabler?
15. Vilken eller vilka datatyper lagrar
    1. heltal?
    2. tecken?
    3. flyttal?
16. Vad ska du tänka på när du tilldelar
    1. en `char`-variabel ett tecken?
    2. en `String`-variabel en text?
17. Fungerar följande rad? Motivera.

    ```java
    int helTal = 'a';
    ```

18. Vilka värden får variablerna?
    1. `int x = 5 / 3;`
    2. `int y = (int) 1.99;`
    3. `double z = 5 / 3;`
19. Vilket värde har variabeln `v` efter varje steg? Stegen körs i ordning.
    1. `int v = 5 % 3;`
    2. `v++;`
    3. `v += 5;`
    4. `v *= 2;`
20. Använd [Talområde och precision](introduktion-till-java.md#talområde-och-precision).
    1. Vad skriver `System.out.println(Integer.MAX_VALUE + 1);` ut?
    2. Förklara varför.
21. Ett program räknar ut att `0.1 + 0.2` är `0.30000000000000004`.
    1. Vad beror det på?
    2. Hur bör ett program räkna med pengar? Motivera.
22. **C-nivå.** Ett program ska räkna ut hur många millisekunder det går på 30 dygn, men resultatet blir negativt:

    ```java
    long milliseconds = 30 * 24 * 60 * 60 * 1000;
    ```

    1. Förklara varför resultatet blir fel, trots att variabeln är en `long`.
    2. Rätta raden och kontrollera resultatet i Java.

## Praktiska uppgifter

Skriv programmen så att de är välkommenterade och luftiga, det vill säga med tomma rader mellan kodens delar.

### Uppgift 1

Skriv ett Javaprogram som motsvarar flödesschemat i teoriuppgift 10. Programmet ska läsa in två tal, beräkna summan och skriva ut den. Rita flödesschemat först om du inte redan har gjort det. Läs om inmatning, variabler och aritmetik i [Introduktion till Java](introduktion-till-java.md#inmatning-i-terminalen).

### Uppgift 2

Skriv ett program som läser in längden och bredden på en rektangel och skriver ut rektangelns area.

### Uppgift 3

Skriv ett program som ger utskriften nedan. Läs om specialtecken i avsnittet [Klasser och utskrifter](introduktion-till-java.md#klasser-och-utskrifter).

```text
Detta är tecknet snabel-a '@' och här kommer en "sträng".
```

Lägg också in ett medvetet logiskt fel i programmet. Visa felet för läraren innan du rättar det.

### Uppgift 4

Skriv ett program som läser in en temperatur i grader Fahrenheit och skriver ut den i grader Celsius. Använd formeln

*C* = (*F* − 32) · 5 / 9

Tänk på heltalsdivisionen: `5 / 9` blir `0` i Java om båda talen är heltal.

### Uppgift 5

Skriv ett program som läser in en tid i sekunder och skriver ut den i timmar, minuter och sekunder. Använd division och modulus som i exemplet med 3 725 sekunder i avsnittet [Aritmetik](introduktion-till-java.md#aritmetik).

### Uppgift 6

Skriv ett program som läser in tre personers ålder som heltal och skriver ut medelåldern.

Exempel på körning:

```text
Ange ålder för 3 personer
12
11
15
Medelåldern = 12.666666666666666 år
```

### Uppgift 7

**C-nivå.** Skriv ett program som läser in ett belopp i kronor och skriver ut hur många sedlar och mynt av valörerna 200, 100, 50, 20, 5 och 1 kr som behövs för beloppet.[^valorer] Utgå från programmet i uppgift 5. Rita också ett flödesschema för programmet.

Exempel på körning:

```text
Ange ett belopp i kr
793
793 kr = 3x200kr + 1x100kr + 1x50kr + 2x20kr + 0x5kr + 3x1kr
```

### Uppgift 8

Vilken typ av fel var vanligast när du gjorde uppgift 1–7: syntaxfel, exekveringsfel eller logiska fel?

## Diskussionsuppgift

Uppgiften handlar om sociala aspekter av hur programmering används. Läs först [Programmering i samhället](programmering-i-samhallet.md).

1. Välj en digital tjänst som du känner till, eller ett av exemplen i genomgången.
2. Diskutera i grupp:
   - Vem har nytta av tjänsten, och vem riskerar att missgynnas?
   - Vilken roll spelar genus, kultur och socioekonomisk bakgrund?
   - Vad i programmet, till exempel indata, regler eller gränssnitt, är orsaken?
   - Vad hade programmeraren kunnat göra annorlunda?
3. Skriv en egen text på 300–500 ord om tjänsten och lämna in den enligt lärarens instruktioner. Ange minst en källa.

Texten ska innehålla följande:

- **Krävs för betyget E.** Beskriv hur minst två sociala aspekter påverkar vem som kan använda tjänsten eller hur den behandlar användarna.
- **C-nivå.** Förklara hur följderna hänger ihop med hur programmet är byggt, till exempel dess indata, regler eller gränssnitt.
- **A-nivå.** Jämför minst två sätt att förbättra tjänsten. Väg för- och nackdelar för olika grupper mot varandra och motivera vilket du väljer.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^robot]: Tidigare turades eleverna även om att programmera skolans Alpha 1S-robot i grupper om två. Roboten används inte längre.

[^valorer]: Uppgiften använder ett urval av valörerna. Sverige har i dag sedlarna 20, 50, 100, 200, 500 och 1 000 kr och mynten 1, 2, 5 och 10 kr. 🌐 [Riksbanken om sedlar](https://www.riksbank.se/sv/betalningar--kontanter/sedlar--mynt/sedlar/) och 🌐 [om mynt](https://www.riksbank.se/sv/betalningar--kontanter/sedlar--mynt/mynt/).
