---
titel: Repetitionssatser i korthet
kurs: programmering-1
moment: 05-repetitionssatser
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, iteration, while, do-while, for, array]
---

# Repetitionssatser i korthet

_Programmering 1 · Moment 5 · Repetitionssatser · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](repetitionssatser.md).

## Kod som körs flera gånger

En repetitionssats, eller slinga, kör koden i sitt kodblock om och om igen så länge villkoret är sant.

```text
while (villkor) {
    sats 1;
    sats 2;
    sats 3;
}
```

## while

Villkoret anger hur länge slingan ska fortsätta. Se [while-satsen](repetitionssatser.md#while-satsen).

```java
int i = 0;
while (i < 10) {
    System.out.print(i + ", ");
    i++;
}
```

## for

Huvudet har tre delar: startvärdet, villkoret som anger hur länge slingan ska fortsätta och det som görs sist i varje varv. Se [for-satsen](repetitionssatser.md#for-satsen).

```java
for (int i = 0; i < 10; i++) {
    System.out.print(i + ", "); // i finns bara i det här kodblocket
}
```

## do-while

Villkoret prövas sist, så kodblocket körs minst en gång. Lägg märke till semikolonet efter villkoret. Se [do-while-satsen](repetitionssatser.md#do-while-satsen).

```java
int i = 0;
do {
    System.out.print(i + ", ");
    i++;
} while (i < 10);
```

## Nyttan med arrayer

Med en slinga kan programmet läsa in och bearbeta hur många värden som helst i en array. Programmet nedan frågar först hur många heltal som ska matas in och skapar en array med rätt storlek.

```java
import java.util.Scanner;

public class Statistik {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Programmet beräknar summan av ett antal heltal");
        System.out.print("Hur många heltal vill du mata in? ");
        int antal = input.nextInt();

        int[] talArray = new int[antal];

        // Läser in heltalen till arrayen talArray
        for (int i = 0; i < antal; i++) {
            System.out.print("Mata in tal nr " + (i + 1) + ": ");
            talArray[i] = input.nextInt();
        }

        // Beräknar summan av alla heltal
        int summa = 0;
        for (int i = 0; i < antal; i++) {
            summa += talArray[i];
        }

        System.out.println("Summan = " + summa);
    }
}
```

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).
