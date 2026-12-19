---
titel: Uppgifter om repetitionssatser
kurs: programmering-1
moment: 04-repetitionssatser
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, iteration, while, do-while, for, array]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om repetitionssatser

_Programmering 1 · Moment 4 · Repetitionssatser · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](repetitionssatser.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Ge exempel på när följande repetitionssatser passar bäst:
   1. `do-while`-satsen
   2. `while`-satsen
   3. `for`-satsen
2. Ibland hänger sig en repetitionssats. Den blir en oändlig slinga, och programmet går aldrig vidare. Vad kan orsaka det?
3. `for`-satsens huvud består av tre delar. Beskriv vad delarna gör.

   ```text
   for (del_1; del_2; del_3)
   ```

4. Hur många gånger upprepas satserna nedan?

   ```text
   for (int i = 2; i < 10; i += 2) {
       sats_1;
       sats_2;
   }
   ```

## Praktiska uppgifter

### Uppgift 1

Skriv ett program som skriver ut talen 0 till och med 5 med

1. `while`-satsen.
2. `do-while`-satsen.
3. `for`-satsen.

### Uppgift 2

Gör klart bankprogrammet i [exemplet med bankkonto](repetitionssatser.md#exempel-bankkonto) i genomgången. Under `case 4` skriver en `while`-slinga ut historiken.

Gör om `while`-slingan till en `for`-slinga.

**Tips:** Skapa en klass med namnet `BankAccount` och kopiera in hela exemplet.

### Uppgift 3

Gör klart programmet nedan så att det skriver ut innehållet i arrayen

1. i ordning, `array[0]`, `array[1]` och så vidare.
2. i omvänd ordning, med det sista talet först.

```java
public class ReverseArray {

    public static void main(String[] args) {
        int[] array = {1, 3, 7, 9, 11};

        for (int i = ...; ...; ...) {
            System.out.print(array[i] + " ");
        }
    }
}
```

### Uppgift 4

**Uppgifterna 5–7 bygger vidare på den här uppgiften.**

Skriv ett program där användaren kan mata in valfritt antal decimaltal. Talen ska sparas i en array. Efter varje inmatning ska programmet fråga om användaren vill mata in fler tal.

Tänk på att

- göra arrayen tillräckligt stor.
- använda en variabel som håller reda på hur många tal som har matats in.

### Uppgift 5

Programmet ska skriva ut

1. alla inlästa tal.
2. alla inlästa tal i omvänd ordning.
3. de tal i arrayen som är positiva.
4. vartannat tal, med början på talet med index 0.

### Uppgift 6

**C-nivå.** Programmet ska skriva ut

1. det minsta talet i arrayen.
2. det största talet i arrayen.

Gör också ett aktivitetsdiagram eller skriv pseudokod för en av lösningarna.

### Uppgift 7

**C-nivå.** När talen i uppgift 4 är inmatade ska programmet visa en meny med följande val:

```text
[1] Mata in ett nytt tal
[2] Beräkna medelvärdet av talen
[3] Beräkna variationsbredden
[4] Avsluta
```

Variationsbredden är skillnaden mellan det största och det minsta talet.

### Uppgift 8

**C-nivå.** Skriv ett program som läser in höjden på en rätvinklig triangel och skriver ut triangeln med tecknet `*`. Basen ska vara lika lång som höjden.

Exempel på körning:

```text
Triangelns höjd: 4
*
**
***
****
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
