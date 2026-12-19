---
titel: Uppgifter om algoritmer
kurs: programmering-1
moment: 09-algoritmer
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, algoritmer, sökning, sortering, tidskomplexitet]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om algoritmer

_Programmering 1 · Moment 9 · Algoritmer · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](algoritmer.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vad är en **algoritm**?
2. Varför beskrivs algoritmer ofta med pseudokod?
3. När används **linjär** respektive **binär** sökning?
4. Beskriv kort med egna ord hur **binär sökning** fungerar.
5. Vilken sorteringsalgoritm, **bubbelsortering** eller **urvalssortering**, bör du välja om data inte är alltför osorterade?
6. Beskriv kort med egna ord hur **urvalssortering** fungerar.
7. Vad innebär **tidskomplexitet**?
8. Vilka följder kan en dåligt vald algoritm få?
9. **C-nivå.** I [genomgångens test](algoritmer.md#exempel-urvalssortering-mot-quicksort) tog det 1 375 ms att sortera 100 000 tal med urvalssortering. Uppskatta hur lång tid 1 000 000 tal skulle ta på samma dator. Visa hur du räknar.
10. En algoritm väljer ut vilka som ska få en extra kontroll. Hur kan den påverka grupper av människor olika, även om den ofta hittar rätt? Utgå från [Programmering i samhället](../01-introduktion/programmering-i-samhallet.md#när-program-bedömer-människor).

## Praktiska uppgifter

### Uppgift 1

Skapa klassen `Algorithms` med metoderna nedan. Alla metoder ska deklareras med `static`, så att du inte behöver skapa en instans av klassen. En sådan klass kallas **hjälpklass**.[^original]

```java
public class Algorithms {

    public static int linearSearch(int[] array, int value) {
        return -1;
    }

    public static int binarySearch(int[] array, int value) {
        return -1;
    }

    public static void selectionSort(int[] array) {
    }

    public static void bubbleSort(int[] array) {
    }

    /**
     * Byter plats på två värden i en array.
     *
     * @param array     arrayen där värdena ligger
     * @param firstPos  index för det ena värdet
     * @param secondPos index för det andra värdet
     */
    private static void swap(int[] array, int firstPos, int secondPos) {
    }

    /**
     * Letar reda på det minsta talet i en array från ett visst index.
     *
     * @param array   arrayen som ska genomsökas
     * @param fromPos index där sökningen börjar
     * @return index för det minsta talet
     */
    private static int findMin(int[] array, int fromPos) {
        return -1;
    }
}
```

Metoderna är tomma och returnerar −1 där de måste returnera något, så att klassen går att kompilera redan nu. Sökmetoderna tar arrayen först och det sökta värdet sedan, i samma ordning som Javas `Arrays.binarySearch`. I genomgången kommer värdet först.

Skriv koden för `linearSearch`. Pseudokoden i genomgången, [Linjär sökning](algoritmer.md#linjär-sökning), använder en `while`-sats, men här passar en `for`-sats bättre.

Skapa en testklass som testar `linearSearch`. Testet kan se ut så här:

```java
public class AlgorithmTest {

    public static void main(String[] args) {
        int[] array = {3, 4, 1, 5, 7, 2};
        System.out.println("Index för 7: " + Algorithms.linearSearch(array, 7));
        System.out.println("Index för 8 (finns inte): " + Algorithms.linearSearch(array, 8));
    }
}
```

### Uppgift 2

**C-nivå.** Skriv metoden `binarySearch` och testa den i testklassen. Kom ihåg att arrayen måste vara sorterad.

### Uppgift 3

**C-nivå.** Skriv metoden `selectionSort` och testa den i testklassen.

### Uppgift 4

**C-nivå.** Skriv metoden `bubbleSort` och testa den i testklassen.

### Uppgift 5

**A-nivå.** Jämför tidskomplexiteten för urvalssortering och bubbelsortering. Utgå från koden i [Tidskomplexitet](algoritmer.md#tidskomplexitet) och mät hur lång tid de båda metoderna tar för samma osorterade tal. Ge varje metod en egen kopia av arrayen, eftersom metoderna sorterar den array de får.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^original]: Metoderna `swap` och `findMin` är `private`, eftersom de bara används inuti klassen.
