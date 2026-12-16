---
titel: Extrauppgifter i introduktionen till Java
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
taggar: [java, inmatning, typomvandling, operatorer, strängar]
---

# Extrauppgifter i introduktionen till Java

_Programmering 1 · Moment 2 · Introduktion till Java · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Skriv uppgifterna i Java i Eclipse eller en liknande utvecklingsmiljö. Följ namnkonventionerna (camelCase för variabler, PascalCase för klasser), importera de klasser du behöver och kommentera koden enligt [Läsbar kod](introduktion-till-java.md#läsbar-kod). Testa programmen med olika indata. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Uppgift 1: Hej världen

Underlag: [Klasser och utskrifter](introduktion-till-java.md#klasser-och-utskrifter).

Skapa klassen `HelloWorld`. Programmet ska skriva ut `Hej världen!` med `System.out.println()`. Skriv en kommentar överst i klassen som beskriver programmet.

```text
Hej världen!
```

Tips: avsluta satserna med semikolon och omge `main`-metoden med klammerparenteser.

## Uppgift 2: Namn och ålder

Underlag: [Inmatning i terminalen](introduktion-till-java.md#inmatning-i-terminalen) och [Variabler och datatyper](introduktion-till-java.md#variabler-och-datatyper).

Skapa klassen `Personuppgifter`. Läs in användarens namn som `String` med `nextLine()` och ålder som `int` med `nextInt()`. Skriv ut resultatet i formatet `Namn: [namn], Ålder: [ålder] år`.

```text
Skriv in ditt namn:
Anna
Ange din ålder:
25
Namn: Anna, Ålder: 25 år
```

## Uppgift 3: År kvar till pension

Underlag: [Dialogrutor och typomvandling](introduktion-till-java.md#dialogrutor-och-typomvandling).

Skapa klassen `Pensionskalkyl`. Läs in användarens ålder med `JOptionPane` och omvandla strängen till `int` med `Integer.parseInt()`. Beräkna hur många år det är kvar till 65 år och visa resultatet i en dialogruta.

- Inmatningsruta: *Ange din ålder*. Användaren skriver `32`.
- Meddelanderuta: *Du har 33 år kvar till pension*

Tips: inmatning från en dialogruta är alltid en sträng.

## Uppgift 4: Heltalsdivision och rest

Underlag: [Aritmetik](introduktion-till-java.md#aritmetik).

Skapa klassen `HeltalsDivision`. Läs in två heltal med `Scanner`. Beräkna kvoten med heltalsdivision och resten med `%`. Skriv ut `Kvot: [kvot], Rest: [rest]`. Prova med olika tal.

```text
Mata in två heltal:
10 3
Kvot: 3, Rest: 1
```

## Uppgift 5: Sekunder till timmar, minuter och sekunder

Underlag: exemplet med 3 725 sekunder i [Aritmetik](introduktion-till-java.md#aritmetik).

Skapa klassen `SekunderTillTid`. Läs in ett antal sekunder som `int` och dela upp det i timmar, minuter och sekunder med division och `%`.

```text
Ange sekunder:
3661
1 h 1 min 1 s
```

Tips: en timme är 3 600 sekunder och en minut 60 sekunder. Kommentera varje steg.

## Uppgift 6: Jämförpris

Underlag: [Dialogrutor och typomvandling](introduktion-till-java.md#dialogrutor-och-typomvandling).

Skapa klassen `JamforPris`. Läs in vikt i kg och pris i kronor med `JOptionPane` och omvandla dem till `double` med `Double.parseDouble()`. Beräkna priset per kg och visa det i en dialogruta. Skriv decimaltal med punkt i rutorna, eftersom `parseDouble` kräver det.

- Vikt: `1.5`
- Pris: `45`
- Meddelanderuta: *Jämförpris: 30.0 kr/kg*

Vill du visa två decimaler kan du använda `String.format("%.2f", prisPerKg)`.[^format]

## Uppgift 7: Tecken och Unicode

Underlag: [Variabler och datatyper](introduktion-till-java.md#variabler-och-datatyper).

Skapa klassen `TeckenTest`. Deklarera en `char`-variabel och ge den talet 65, som är koden för `A`. Skriv ut tecknet. Ge sedan variabeln talet 66 och skriv ut igen. Förklara i en kommentar att en `char` lagras som ett heltal.

```text
Tecken: A
Tecken: B
```

Experimentera också med specialtecken som `'\n'` och Unicode-notation som `'\u0042'`.

## Uppgift 8: Namnanalys

**C-nivå.** Underlag: [Strängar](introduktion-till-java.md#strängar).

Skapa klassen `NamnAnalys`. Läs in ett fullständigt namn, till exempel `Henrik Bygren`, med `nextLine()`. Skriv ut namnet i formatet `Efternamn, Förnamn` och skriv ut namnets tredje tecken med `charAt(2)`.

```text
Skriv in namn: Henrik Bygren
Bygren, Henrik
Tredje tecknet: n
```

Tips: `indexOf(' ')` ger positionen för mellanslaget, och `substring` plockar ut en del av strängen. Positionerna börjar på 0. 📖 [API-dokumentationen för String](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html).

## Uppgift 9: Tilldelningsoperatorer

Underlag: tabellen i [Aritmetik](introduktion-till-java.md#aritmetik).

Skapa klassen `AritmetikTest`. Deklarera en `int`-variabel med värdet 10. Ändra värdet stegvis med `+=`, `-=`, `*=`, `/=` och `++`, och skriv ut värdet efter varje steg. Kommentera vad varje operation gör.

```text
Startvärde: 10
Efter += 5: 15
Efter *= 2: 30
…
```

## Uppgift 10: Butikskalkyl

**C-nivå.** Underlag: hela [genomgången](introduktion-till-java.md).

Skapa klassen `ButiksKalkyl` med en klasskommentar överst. Läs in produktnamn som `String` samt vikt och pris som `double`. Beräkna priset per kg. Beräkna också hur många hela kg vikten innehåller och hur många gram som blir över. Skriv ut allt strukturerat, och använd indrag och tomrader i koden.

```text
Produktnamn: Äpplen
Vikt (kg): 2,3
Pris (kr): 25
Pris per kg: 10,87 kr/kg
Hela kg: 2, Rest gram: 300
```

Tips: `(int) vikt` ger antalet hela kg. Multiplicera resten med 1 000 för att få gram och avrunda med `Math.round`, eftersom flyttal inte lagras exakt: `(2.3 - 2) * 1000` blir `299.99999999999983`.[^scanner-decimal]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^format]: `String.format` använder datorns språkinställning, så med svenska inställningar blir resultatet `30,00`. 📖 [API-dokumentationen för String.format](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html#format(java.lang.String,java.lang.Object...)).

[^scanner-decimal]: `Scanner` tolkar decimaltal enligt datorns språkinställning. Med svenska inställningar skriver du därför `2,3` vid inmatningen. 📖 [API-dokumentationen för Scanner](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Scanner.html).
