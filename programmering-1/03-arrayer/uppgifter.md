---
titel: Uppgifter om arrayer
kurs: programmering-1
moment: 03-arrayer
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, array, undantag, string]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om arrayer

_Programmering 1 · Moment 3 · Arrayer · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](arrayer.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vilka andra namn finns för array?
2. Vi har arrayen:

   ```java
   int[] array = {1, 5, 7, 2, 9};
   ```

   Vilket index har
   1. det första elementet (1)?
   2. det sista elementet (9)?
3. Hur deklarerar man en array med plats för 100 heltal? Visa med ett exempel.
4. Hur skriver man ut tecknet med index 3 i strängen nedan?

   ```java
   String txt = "Henrik Bygren";
   ```

## Praktiska uppgifter

Uppgifterna tränar dig i att hantera arrayer, så att du är väl förberedd när arrayerna används i praktiken i nästa moment.

### Uppgift 1

Skriv ett program som låter användaren mata in fyra decimaltal (`double`) i en array. Programmet ska sedan skriva ut talen i omvänd ordning.

### Uppgift 2

Utgå från programmet nedan.

```java
public class ArraySort {

    public static void main(String[] args) {
        int[] talArray = {56, 12, 11, 25};

        // Din kod här!

        System.out.println(talArray[0] + ", " + talArray[1] + ", " + talArray[2] + ", " + talArray[3]);
    }
}
```

Se till att

1. talen med index 0 och 1 byter plats. Gör den här punkten för sig.
2. talen med index 0 och 1 byter plats om talet med index 1 är mindre än talet med index 0.
3. talen med index 1 och 2 byter plats om talet med index 2 är mindre än talet med index 1.

Utgå från den ursprungliga arrayen i punkt 2 och gör sedan punkt 3 i samma program. Punkterna är början på en bubbelsortering.

### Uppgift 3

Utgå från programmet i uppgift 2. Programmet ska låta användaren mata in ett index och sedan skriva ut talet i `talArray` på det indexet.

Programmet ska hantera de fel som kan uppstå och meddela användaren.

### Uppgift 4

**C-nivå.**

```java
String txt = "Jag heter Olle";
```

Skriv ett program som

1. skriver ut alla ord i strängen, ett ord per rad.
2. skriver ut ”lle”. Använd `substring`.
3. skriver ut ”eter”. Använd `substring`.

### Uppgift 5

**A-nivå.** Utgå från uppgift 2 med `int[] talArray = {56, 12, 11, 25};`.

Sortera talen i arrayen i storleksordning med det minsta talet först. Skriv sedan ut talen.

### Uppgift 6

**A-nivå.** Talen i arrayen ska kunna ändras, och programmet ska ändå skriva ut dem i storleksordning. Arrayen har fortfarande fyra tal.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
