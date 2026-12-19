---
titel: Algoritmer
kurs: programmering-1
moment: 09-algoritmer
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, algoritmer, sökning, sortering, pseudokod, tidskomplexitet]
licens: CC-BY-NC-SA-4.0
---

# Algoritmer

_Programmering 1 · Moment 9 · Algoritmer · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Du har använt algoritmer genom hela kursen. När du skriver en metod som löser en bestämd uppgift, till exempel beräknar ett medelvärde, skapar du en algoritm. Metoden ger datorn instruktioner steg för steg om hur beräkningen ska göras.

Det här momentet handlar om sök- och sorteringsalgoritmer. Med dagens enorma datamängder krävs bra algoritmer för att söka och sortera.

I november 2026 svarade drygt 1,5 miljarder webbplatser i Netcrafts mätning, och varje webbplats består i sin tur av många sidor.[^netcraft] När du söker med en sökmotor förväntar du dig ändå relevanta träffar på ett ögonblick. Det kräver enorma databaser som hela tiden sorterar, indexerar och söker. Google gjorde till exempel fler än 4 000 förbättringar av sin sökning under 2023.[^google]

## Vad är en algoritm?

> **Definition:** En algoritm är en stegvis metod av väldefinierade, körbara instruktioner som utför en uppgift eller löser ett problem.

En algoritm kan liknas vid ett recept. Receptet talar om hur en viss rätt tillagas, och kocken följer det steg för steg till ett färdigt resultat.

Algoritmer beskrivs ofta med **pseudokod**, så att beskrivningen blir oberoende av programspråket. Ett annat sätt är att rita ett **flödesschema**.

#### Exempel: medelvärde

Algoritmen utgår från en array med minst ett tal. I arrayen `[2, 4, 9]` är summan 15 och medelvärdet 5.

**Pseudokod**

```text
average(array)
    sum = 0
    i = 0
    while i < array.length
        sum = sum + array[i]
        i = i + 1
    avg = sum / array.length
    return avg
```

**Flödesschema**

```mermaid
flowchart TD
    start([Start]) --> init["sum = 0<br>i = 0"]
    init --> loop{"i < array.length?"}
    loop -- Ja --> add["sum = sum + array[i]<br>i = i + 1"]
    add --> loop
    loop -- Nej --> avg["avg = sum / array.length"]
    avg --> stop([Returnera avg])
```

**Java**

```java
public static double average(int[] array) {
    int sum = 0;
    int i = 0;
    while (i < array.length) {
        sum = sum + array[i];
        i = i + 1;
    }
    return (double) sum / array.length;
}
```

Omvandlingen till `double` behövs eftersom en division mellan två heltal annars ger ett heltal.

Gör [övning 1 och 2](ovningar.md) innan du går vidare.

## Sökalgoritmer

Exemplen utgår från att talen ligger i en array av den primitiva datatypen `int`. Talen kan då vara mellan ungefär −2 och 2 miljarder.

Om det sökta talet finns i arrayen returnerar sökalgoritmerna talets index. Annars returneras −1, eftersom −1 aldrig är ett giltigt index i en array.

### Linjär sökning

Om arrayen inte är sorterad finns det ingen genväg till det sökta talet. Du får jämföra med det första talet i arrayen och sedan gå vidare till nästa. Det upprepas tills talet hittas eller arrayen tar slut.

**Pseudokod**

```text
linearSearch(value, array)
    i = 0
    while i < array.length
        if array[i] == value
            return i
        i = i + 1
    return -1
```

**Java**

```java
public static int linearSearch(int value, int[] array) {
    for (int i = 0; i < array.length; i++) {
        if (array[i] == value) {
            return i;
        }
    }
    return -1;
}
```

### Binär sökning

Binär sökning fungerar bara om talen i arrayen är sorterade, men den är betydligt snabbare än linjär sökning. I en array med 16 tal behövs högst 5 jämförelser, och i en array med 1 024 tal behövs högst 11.[^log2]

Algoritmen jämför det sökta värdet med talet i mitten av arrayen, på index **mp**. Blir det ingen träff återstår bara hälften av talen, de till vänster eller de till höger om **mp**. Sedan jämförs värdet med talet i mitten av den återstående delen, och så vidare. Är antalet återstående tal jämnt finns två tal i mitten. Då väljs det lägre indexet som **mp**.

#### Exempel: sök talet 12

Arrayen har nio sorterade tal. **vp** (vänster position) och **hp** (höger position) visar mellan vilka index det sökta talet kan finnas. Tal som algoritmen ännu inte har jämfört med visas som `?`. Exemplet visar värsta fallet, där det krävs så många jämförelser som möjligt.

**Steg 1:** mp = (0 + 8) / 2 = 4. Eftersom 12 < 19 sätts hp = mp − 1 = 3.

| Index | 0 | 1 | 2 | 3 | **4** | 5 | 6 | 7 | 8 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Tal | ? | ? | ? | ? | **19** | ? | ? | ? | ? |
| | vp | | | | mp | | | | hp |

**Steg 2:** mp = (0 + 3) / 2 = 1. Eftersom 12 > 7 sätts vp = mp + 1 = 2.

| Index | 0 | **1** | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Tal | ? | **7** | ? | ? | 19 | ? | ? | ? | ? |
| | vp | mp | | hp | | | | | |

**Steg 3:** mp = (2 + 3) / 2 = 2. Eftersom 12 > 10 sätts vp = mp + 1 = 3.

| Index | 0 | 1 | **2** | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Tal | ? | 7 | **10** | ? | 19 | ? | ? | ? | ? |
| | | | vp, mp | hp | | | | | |

**Steg 4:** mp = (3 + 3) / 2 = 3. Talet 12 finns på index 3, så algoritmen returnerar 3.

| Index | 0 | 1 | 2 | **3** | 4 | 5 | 6 | 7 | 8 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Tal | ? | 7 | 10 | **12** | 19 | ? | ? | ? | ? |
| | | | | vp, mp, hp | | | | | |

#### Binär sökning steg för steg

1. Sätt **vp = 0** och **hp = array.length − 1**.
2. Om **vp > hp** finns inte värdet. Returnera **−1**.
3. Sätt **mp = (vp + hp) / 2**.
4. Om **värdet = array[mp]**, returnera **mp**.
5. Om **värdet > array[mp]**, sätt **vp = mp + 1**. Annars sätt **hp = mp − 1**.
6. Gå till punkt 2.[^stopp]

**Java**

```java
public static int binarySearch(int value, int[] array) {
    int vp = 0;
    int hp = array.length - 1;
    while (vp <= hp) {
        int mp = (vp + hp) / 2;
        if (array[mp] == value) {
            return mp;
        } else if (value > array[mp]) {
            vp = mp + 1;
        } else {
            hp = mp - 1;
        }
    }
    return -1;
}
```

`(vp + hp) / 2` fungerar för alla arrayer du skriver i kursen, men kan bli fel för mycket stora arrayer.[^overflow] Javas `Arrays.binarySearch` söker också i en sorterad array. Om värdet saknas returnerar metoden `-insättningspunkt - 1`, där insättningspunkten anger var värdet skulle höra hemma.

## Sorteringsalgoritmer

Det finns många sorteringsalgoritmer, och de skiljer sig framför allt i hur snabbt de sorterar. Det låter enklast att alltid välja den snabbaste, men som med många andra saker har det bästa ett pris. Här är priset mer abstrakt och längre kod. Sorteringsalgoritmer passar dessutom olika bra beroende på hur osorterade data är från början.

### Urvalssortering

Urvalssortering (selection sort) är lätt att förstå men lite krångligare att skriva.

1. Låt **N** vara antalet tal i arrayen.
2. Sätt **pos = 0**.
3. Hitta det minsta talet, **min**, från index **pos** till slutet av arrayen.
4. Byt plats på **min** och talet på index **pos**.
5. Öka **pos** med 1.
6. Gå till punkt 3 så länge **pos < N − 1**.[^punkt]

Så här sorteras arrayen `{5, 2, 4, 6, 1, 3}`. Den sorterade delen står i fetstil.

| pos | Minsta talet | Arrayen efter bytet |
| :-: | :-: | --- |
| 0 | 1 | **1** 2 4 6 5 3 |
| 1 | 2 | **1 2** 4 6 5 3 |
| 2 | 3 | **1 2 3** 6 5 4 |
| 3 | 4 | **1 2 3 4** 5 6 |
| 4 | 5 | **1 2 3 4 5** 6 |

När bara ett tal återstår ligger det redan rätt.

#### Från algoritm till program

Så här kan algoritmen bli ett program.

1. Skapa metoden `selectionSort`:

   ```java
   public static void selectionSort(int[] array) {
   }
   ```

2. Punkt 1, 2, 5 och 6 kan sammanfattas i en `for`-sats:

   ```java
   public static void selectionSort(int[] array) {
       for (int pos = 0; pos < array.length - 1; pos++) {
       }
   }
   ```

3. Punkt 3 blir en egen metod, `findMin`, som returnerar indexet för det minsta talet:

   ```java
   public static int findMin(int[] array, int fromPos) {
       int min = array[fromPos];
       int minPos = fromPos;
       for (int i = fromPos + 1; i < array.length; i++) {
           if (array[i] < min) {
               min = array[i];
               minPos = i;
           }
       }
       return minPos;
   }
   ```

4. Punkt 4 blir också en egen metod, `swap`:

   ```java
   public static void swap(int[] array, int firstPos, int secondPos) {
       int temp = array[firstPos];
       array[firstPos] = array[secondPos];
       array[secondPos] = temp;
   }
   ```

5. Den färdiga sorteringsmetoden:

   ```java
   public static void selectionSort(int[] array) {
       for (int pos = 0; pos < array.length - 1; pos++) {
           int minPos = findMin(array, pos);
           swap(array, pos, minPos);
       }
   }
   ```

Metoderna är `static` så att du kan anropa dem direkt från `main`.[^static]

### Bubbelsortering

Bubbelsortering (bubble sort) går igenom arrayen och jämför varje tal med talet efter. Är talet efter mindre byter de plats. Efter en genomgång ligger det största talet sist, på rätt plats. Genomgångarna upprepas tills arrayen är sorterad, alltså tills en genomgång inte ger några byten. Är arrayen nästan sorterad från början blir det få genomgångar, och då kan bubbelsortering vara snabbare än urvalssortering.

![Animering av bubbelsortering av talen 6, 5, 3, 1, 8, 7, 2 och 4. Bild: Swfung8, Bubble-sort-example-300px.gif, Wikimedia Commons, CC BY-SA 3.0.](../.img/09-algoritmer/algoritmer-bubbelsortering.gif)

Bilden kommer från 🌐 [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Bubble-sort-example-300px.gif) och används under 🌐 [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

**Pseudokod**

Pseudokoden använder metoden `swap` från urvalssorteringen.

```text
bubbleSort(array)
    n = array.length
    swapped = true
    while swapped AND n > 1
        n = n - 1
        swapped = false
        for i = 0 to n - 1
            if array[i] > array[i + 1]
                swap(array, i, i + 1)
                swapped = true
```

**Java**

```java
public static void bubbleSort(int[] array) {
    int n = array.length;
    boolean swapped = true;
    while (swapped && n > 1) {
        n = n - 1;
        swapped = false;
        for (int i = 0; i < n; i++) {
            if (array[i] > array[i + 1]) {
                swap(array, i, i + 1);
                swapped = true;
            }
        }
    }
}
```

## Tidskomplexitet

**Tidskomplexitet** beskriver hur snabbt en algoritm löser ett problem. Du behöver inte fördjupa dig i det, men det är viktigt att tänka på hur effektiv en algoritm är.

Tidskomplexiteten bestäms av **antalet steg** som algoritmen behöver, inte av tiden i sekunder. Olika datorer är ju olika snabba. Den skrivs ofta med **ordo** (stort O), som anger hur antalet steg växer med antalet element, *n*:

| Algoritm | Antal steg i värsta fall |
| --- | --- |
| Linjär sökning | O(*n*) |
| Binär sökning | O(log *n*) |
| Urvalssortering | O(*n*²) |
| Bubbelsortering | O(*n*²) |
| `Arrays.sort` för `int` (quicksort) | O(*n* log *n*)[^arrayssort] |

#### Exempel: urvalssortering mot quicksort

Testet jämför urvalssortering med quicksort, som är inbyggd i Javas klass `Arrays`. Metoden `selectionSort` från avsnittet om urvalssortering ligger här i klassen `Algorithms`.

```java
import java.util.Arrays;
import java.util.Random;

public class SortTiming {

    public static void main(String[] args) {
        int[] array = new int[100_000];
        Random random = new Random();
        for (int i = 0; i < array.length; i++) {
            array[i] = random.nextInt(1_000_000); // Tal från 0 till 999 999
        }
        int[] arrayCopy = Arrays.copyOf(array, array.length);

        long startTime = System.nanoTime();
        Algorithms.selectionSort(arrayCopy);
        long deltaTime = (System.nanoTime() - startTime) / 1_000_000;
        System.out.println("Urvalssortering = " + deltaTime + " ms");

        startTime = System.nanoTime();
        Arrays.sort(array);
        deltaTime = (System.nanoTime() - startTime) / 1_000_000;
        System.out.println("Quicksort = " + deltaTime + " ms");
    }
}
```

`System.nanoTime()` är avsedd för att mäta förfluten tid, medan `System.currentTimeMillis()` visar klockslaget och kan ändras medan programmet körs.[^nanotime]

I försök 1 innehåller arrayen 100 000 tal mellan 0 och 999 999, vilket gör den mycket osorterad. I försök 2 är talen mellan 0 och 9. Då förekommer samma tal på många ställen, och arrayen blir inte lika osorterad. Varje försök kördes fem gånger, och tabellen visar medelvärdet.

**Resultat** (Java 25)[^resultat]

| Försök | Urvalssortering | Quicksort | Förhållande |
| --- | --- | --- | --- |
| 1 | 1 375 ms | 33 ms | 41 |
| 2 | 1 356 ms | 13 ms | 103 |

**Diskussion**

Quicksort är här mellan 41 och 103 gånger snabbare. Tänk dig två företag med webbplatser som har exakt samma funktioner. På den ena webbplatsen använder programmeraren den långsamma algoritmen och på den andra den snabba. Företaget med den långsamma algoritmen kan behöva omkring 100 servrar för att klara samma belastning som det andra företaget klarar med en.

**Slutsats**

Valet av algoritm kan få stora följder för både tid och pengar.

#### När räcker inte datorns snabbhet?

En snabb dator kan inte alltid väga upp en långsam algoritm. Tabellen visar ungefär hur lång tid det tar om datorn hinner med en miljard steg per sekund:

| Antal element, *n* | *n* steg | *n* log₂ *n* steg | *n*² steg |
| --- | --- | --- | --- |
| 1 000 | 0,001 ms | 0,01 ms | 1 ms |
| 1 000 000 | 1 ms | 20 ms | 17 minuter |
| 1 000 000 000 | 1 s | 30 s | 32 år |

Med *n*² steg tar det hundra gånger så lång tid när antalet element blir tio gånger så stort. En dubbelt så snabb dator halverar bara tiden.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [Algoritm i IT-ord](https://it-ord.computersweden.se/ord/algoritm/) beskriver begreppet med exempel.
- 📖 [API-dokumentationen för Arrays](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) beskriver bland annat `sort` och `binarySearch`.

[^netcraft]: 🌐 [Netcraft, November 2026 Web Server Survey](https://www.netcraft.com/blog/november-2026-web-server-survey): ”we received responses from 1,546,204,128 sites”.

[^google]: 🌐 [Google, Rigorous testing](https://www.google.com/search/howsearchworks/how-search-works/rigorous-testing/): ”In 2023, we ran over 700,000 experiments that resulted in more than 4,000 improvements to Search.”

[^log2]: Högsta antalet jämförelser är ⌊log₂ *n*⌋ + 1.

[^stopp]: Villkoret mp = vp = hp räcker inte för att avsluta sökningen, eftersom det inte alltid uppfylls. Söker du till exempel 0 i arrayen `{1, 3}` blir hp = −1 medan vp och mp är 0, och då tar sökningen aldrig slut. Villkoret vp > hp fångar alla fall.

[^overflow]: Om vp + hp blir större än det största värdet en `int` kan ha, drygt 2 miljarder, blir summan negativ. Felet fanns länge i Javas eget bibliotek. Ett säkert sätt är `int mp = vp + (hp - vp) / 2;`. Se 🌐 [Joshua Bloch, Extra, Extra – Read All About It: Nearly All Binary Searches and Mergesorts are Broken](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/).

[^punkt]: Det sista varvet behövs inte, eftersom det sista talet då redan ligger rätt.

[^static]: Utan `static` måste metoderna anropas via ett objekt av klassen. Se [Klassmetoder och klassvariabler](../06-klasser-och-objekt/klasser-och-objekt.md#klassmetoder-och-klassvariabler).

[^arrayssort]: Enligt 📖 [API-dokumentationen för Arrays.sort(int[])](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html#sort(int%5B%5D)) används Dual-Pivot Quicksort, som ger O(*n* log *n*) för alla data.

[^nanotime]: Se 📖 [API-dokumentationen för System.nanoTime()](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/System.html#nanoTime()).

[^resultat]: Mätt 2026 på en vanlig dator. Resultaten varierar mellan datorer.
