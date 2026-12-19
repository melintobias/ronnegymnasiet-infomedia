---
titel: Uppgifter om selektioner och felhantering
kurs: programmering-1
moment: 02-selektioner-och-felhantering
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, selektion, villkor, switch, undantag]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om selektioner och felhantering

_Programmering 1 · Moment 2 · Selektioner och felhantering · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](selektioner-och-felhantering.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Avgör om uttrycken är sanna eller falska när `tal = 20`. Svara med `true` eller `false`.

   | Uttryck | Resultat | Uttryck | Resultat |
   | --- | --- | --- | --- |
   | `tal > 11` | | `tal > 11 \|\| tal < 20` | |
   | `tal != 20` | | `tal > 11 && tal < 20` | |
   | `tal == 20` | | `tal > 11 && tal <= 20` | |
   | `tal <= 20` | | `!(tal > 11 && tal <= 20)` | |

2. Vad är skillnaden mellan `if-else`-satsen och `switch`-satsen?
3. Varför fungerar inte koden nedan som det är tänkt?

   ```java
   if (age = 10) {
       System.out.println("Grattis, du fyller 10 år!");
   }
   ```

4. Ge ett exempel på hur du kontrollerar om två strängar är lika.
5. Vad är speciellt med variabler av typen `boolean`?
6. Vad är fel i koden nedan? Föreslå ändringar så att koden fungerar som det är tänkt.

   ```java
   double amount = 1000;
   if (amount >= 1000) {
       double rate = 0.05;
   } else {
       rate = 0.20;
   }
   amount += amount * rate;
   ```

## Praktiska uppgifter

### Uppgift 1

Skriv ett program som läser in en persons längd i meter. Om längden är mer än 2 m ska programmet skriva ut ”Basketspelare”. Annars ska det skriva ut ”Handbollsspelare”.

### Uppgift 2

Utgå från [exemplet med division](selektioner-och-felhantering.md#exempel-division) i genomgången, men deklarera de två variablerna som `int`. Heltalsdivision med noll, till exempel `12 / 0`, får programmet att krascha. Se till att programmet fångar felet med `try-catch` och berättar det för användaren.

### Uppgift 3

Skriv ett program som läser in en ålder. Om åldern är från och med 35 till och med 50 år ska programmet skriva ut ”Medelålders”. Annars ska det skriva ut ”Du är inte medelålders”.

### Uppgift 4

Skriv ett program som läser in två heltal och skriver ut om det första talet är störst, om talen är lika stora eller om det andra talet är störst.

### Uppgift 5

Skriv ett program som läser in tre heltal och skriver ut det minsta av dem.

### Uppgift 6

Gör en enkel översättare från svenska till engelska som kan översätta fem ord. Du väljer själv vilka. Använd en `switch`-sats.

Exempel på körningar:

```text
Skriv ett ord som ska översättas: Hund
Hund blir Dog på engelska
```

```text
Skriv ett ord som ska översättas: Apa
Apa finns inte i lexikonet
```

### Uppgift 7

**C-nivå.** Skriv ett program som läser in en ålder och skriver ut texten som hör till åldern:

| Ålder | Utskrift |
| --- | --- |
| *age* < 30 | Ung |
| 30 ≤ *age* < 40 | Medelålders |
| 40 ≤ *age* < 65 | Övre medelåldern |
| *age* ≥ 65 | Gammal |

### Uppgift 8

**C-nivå.** Skriv ett program som läser in en insats och kastar två tärningar. Visa tärningarnas värden. Programmet ska sedan skriva ut:

1. ”Dubbelvinst” och vinsten, tre gånger insatsen, om den ena tärningen visar 1 och den andra 6.
2. ”Vinst” och vinsten, två gånger insatsen, om tärningarnas summa är 7.
3. ”Par” och vinsten, lika med insatsen, om tärningarna visar samma värde.
4. ”Förlust” i övriga fall.

Tänk på att 1 + 6 också är 7. I vilken ordning behöver villkoren prövas?

Exempel på körningar:

```text
Hur mycket satsar du?
100
Tärning 1: 6
Tärning 2: 1
Dubbelvinst, 300 kr
```

```text
Hur mycket satsar du?
25
Tärning 1: 4
Tärning 2: 3
Vinst, 50 kr
```

```text
Hur mycket satsar du?
20
Tärning 1: 2
Tärning 2: 2
Par, 20 kr
```

```text
Hur mycket satsar du?
25
Tärning 1: 6
Tärning 2: 3
Förlust
```

### Uppgift 9

**A-nivå.** I den gregorianska kalendern är ett år ett skottår om det är jämnt delbart med 4. Undantaget är sekelskiftesår, som bara är skottår om de är jämnt delbara med 400. År 1700, 1800, 1900 och 2100 är alltså inte skottår, men 1600, 2000 och 2400 är det. 🌐 [Skottår, Wikipedia](https://sv.wikipedia.org/wiki/Skott%C3%A5r).

1. Planera ett program som avgör om ett inmatat årtal är ett skottår. Använd pseudokod, ett aktivitetsdiagram eller liknande.
2. Skriv programmet. Programmet ska hantera alla typer av felaktig inmatning.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
