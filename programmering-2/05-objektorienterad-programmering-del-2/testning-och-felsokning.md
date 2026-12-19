---
titel: Testning och felsökning
kurs: programmering-2
moment: 05-objektorienterad-programmering-del-2
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, testning, enhetstest, junit, felsökning, debugger]
licens: CC-BY-NC-SA-4.0
---

# Testning och felsökning

_Programmering 2 · Moment 5 · Objektorienterad programmering del 2 · Genomgång · [Tobias Melin](https://github.com/melintobias)_

Hittills har du testat dina klasser genom att skriva ut resultat och jämföra dem med vad du väntade dig. Här lär du dig att låta datorn göra jämförelsen och att leta efter fel steg för steg. Exemplen använder `Rectangle`, `Circle` och `Employee` från [genomgången om arv](objektorienterad-programmering.md).

Exempel som du bör testa själv är markerade med 🛠️.

## Vad ska testas?

Ett test jämför vad koden gör med vad den borde göra. Bestäm därför det förväntade resultatet innan du kör koden. Välj testfall av tre slag:

- **Normalfall** är vanliga värden.
- **Gränsfall** ligger precis på eller intill en gräns, till exempel 0, en tom lista eller det sista elementet.
- **Felfall** är värden som inte är tillåtna. Testet kontrollerar att koden säger ifrån på rätt sätt.

Så här kan testfallen för lönen i `Employee` se ut. Lönen får inte vara negativ.

| Slag | Anrop | Förväntat resultat |
| --- | --- | --- |
| Normalfall | `setSalary(30_000)` | `getSalary()` returnerar 30000. |
| Gränsfall | `setSalary(0)` | `getSalary()` returnerar 0. |
| Felfall | `setSalary(-1)` | `IllegalArgumentException` kastas och lönen ändras inte. |

## Skriv ett enhetstest med JUnit 🛠️

Ett enhetstest är kod som testar en liten del av programmet, oftast en metod. JUnit är ett ramverk för enhetstester i Java. Det följer med Eclipse.

1. Högerklicka på projektet och välj **New → Source Folder**. Döp mappen till `test`, så att testerna skiljs från programmet.
2. Högerklicka på mappen `test` och välj **New → JUnit Test Case**. Välj **New JUnit Jupiter test** och döp klassen till `ShapeAreaTest`.[^jupiter]
3. Svara ja när Eclipse frågar om JUnit ska läggas till i projektet.
4. Skriv in testerna nedan.
5. Högerklicka på klassen och välj **Run As → JUnit Test**.

```java
import static org.junit.jupiter.api.Assertions.assertEquals;

import java.awt.Color;
import org.junit.jupiter.api.Test;

class ShapeAreaTest {
    @Test
    void rectangleAreaIsWidthTimesHeight() {
        Rectangle rectangle = new Rectangle(30, 50, 0, 0, Color.RED);

        double area = rectangle.getArea();

        assertEquals(1500, area);
    }

    @Test
    void circleAreaUsesHalfTheDiameter() {
        Circle circle = new Circle(101, 0, 0, Color.RED);

        double area = circle.getArea();

        assertEquals(8011.85, area, 0.01);
    }
}
```

Varje metod med `@Test` är ett eget test. Metodnamnet berättar vad som ska gälla. Testet har tre delar: förbered objekten, kör metoden och kontrollera resultatet. I `assertEquals` är det förväntade värdet det första argumentet och det verkliga värdet det andra.

Cirkelns area är ett avrundat decimaltal. Det tredje argumentet i `assertEquals` anger hur stor skillnad som godtas, här 0,01. Använd en sådan tolerans när du jämför beräknade värden av typen `double`.

Eclipse visar grönt när alla tester lyckas och rött när något misslyckas. Prova att ändra 1500 till 1501 och läs vad JUnit skriver. Ändra sedan tillbaka.

### Testa att ett undantag kastas

Med `assertThrows` kontrollerar du att koden kastar rätt undantag. Det första argumentet är undantagets klass, och det andra är ett lambdauttryck med koden som ska köras.

```java
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.Test;

class EmployeeTest {
    @Test
    void negativeSalaryIsRejected() {
        Employee employee = new Employee(30_000, "Robin Exempel", 30);

        assertThrows(IllegalArgumentException.class, () -> employee.setSalary(-1));

        assertEquals(30_000, employee.getSalary());
    }
}
```

### Vad tester inte visar

Gröna tester visar att koden klarar just de fall du har skrivit. De bevisar inte att programmet är felfritt. Hur ett spel ser ut och känns att spela behöver du fortfarande prova själv eller låta någon annan prova.

Den stora nyttan kommer när du ändrar i koden. Kör alla tester igen, så ser du direkt om något som fungerade tidigare har gått sönder.

## Tre sorters fel

| Sort | När märks det? | Exempel |
| --- | --- | --- |
| Syntaxfel | Koden bryter mot språkets regler och går inte att kompilera. | `int sum = 0` utan semikolon |
| Exekveringsfel | Programmet kompilerar, men ett undantag kastas när det körs. | `numbers[numbers.length]` läser utanför arrayen |
| Logiskt fel | Programmet körs utan felmeddelande men ger fel resultat. | `7 / 2` ger 3 när du väntar dig 3,5 |

Syntaxfel markerar Eclipse medan du skriver.[^kompilering] Logiska fel är svårast att upptäcka, eftersom inget säger ifrån. Där är testerna till störst hjälp.

## Läs en stackspårning

När ett undantag inte fångas skriver Java ut en stackspårning (stack trace). Programmet nedan försöker använda ett objekt som aldrig har skapats.

```java
public class CrashExample {
    private static String name;

    public static void main(String[] args) {
        printLength();
    }

    private static void printLength() {
        System.out.println(name.length());
    }
}
```

```text
Exception in thread "main" java.lang.NullPointerException: Cannot invoke "String.length()" because "CrashExample.name" is null
    at CrashExample.printLength(CrashExample.java:9)
    at CrashExample.main(CrashExample.java:5)
```

1. Läs första raden. Den säger vilket undantag som kastades och varför: `name` är `null`.
2. Leta uppifrån efter den första raden med en av dina egna klasser. Det är en bra plats att börja felsöka på, här rad 9. Kommer raderna ovanför från ett bibliotek kastades undantaget där, men ofta beror det på hur din kod anropade biblioteket.
3. Följ raderna nedåt för att se hur programmet kom dit. `printLength` anropades från `main` på rad 5.

Felet inträffade på rad 9, men orsaken finns på ett annat ställe. `name` fick aldrig något värde. I Eclipse kan du klicka på radnumret för att komma till koden.

## Felsök systematiskt

Att ändra på måfå tills det fungerar tar ofta längre tid och kan ge nya fel. Arbeta i stället så här:

1. **Återskapa felet.** Ta reda på exakt vilka värden som ger felet. Skriv gärna ett test som misslyckas.
2. **Avgränsa.** Vilken är den sista punkten där allt stämmer, och den första där det är fel?
3. **Gör ett antagande.** Skriv ner vad du tror är orsaken.
4. **Pröva antagandet.** Titta på variablernas värden i debuggern eller med en utskrift. Stämmer det inte gör du ett nytt antagande.
5. **Rätta orsaken.** Ändra en sak i taget.
6. **Testa igen.** Kör testet från steg 1 och alla andra tester.

### Använd debuggern 🛠️

Med debuggern stannar du programmet mitt i och ser vad variablerna innehåller. Filmen 🎞️ [M 3.5 Eclipses debugger](https://youtu.be/nEX2e9dcAuw) från Programmering 1 visar grunderna.

1. Dubbelklicka i marginalen till vänster om raden där du vill stanna. En brytpunkt (breakpoint) visas.
2. Välj **Run → Debug**. Programmet stannar innan raden med brytpunkten körs.
3. Läs värdena i vyn **Variables**.
4. Kör en rad i taget med **Step Over** (F6). Använd **Step Into** (F5) för att gå in i metoden som anropas.
5. Låt programmet köra vidare till nästa brytpunkt med **Resume** (F8).

Ett spel som ritar 30 bilder i sekunden når brytpunkten hela tiden. Högerklicka då på brytpunkten, välj **Breakpoint Properties** och ange ett villkor, till exempel `xPos < 0`, så att programmet bara stannar när något har gått fel.

## Förebygg fel

Det bästa är fel som aldrig uppstår, eller som upptäcks direkt.

- Skriv `@Override`, så säger kompilatorn till om metodnamnet är felstavat eller har fel parametrar.
- Gör fält `private`, och `final` när de inte ska ändras. Då finns det färre ställen där ett felaktigt värde kan komma in.
- Kontrollera argument tidigt och kasta ett undantag med ett tydligt meddelande, som i `setSalary`.
- Åtgärda kompilatorns varningar i stället för att vänja dig vid dem.
- Skriv korta metoder som gör en sak. De är lättare att testa och att felsöka.
- Ändra lite i taget och kör testerna ofta. Då blir det lättare att avgränsa orsaken till ett fel.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [Läsbar och testbar kod](../03-objektorienterad-programmering-del-1/objektorienterad-programmering.md#läsbar-och-testbar-kod) visar hur du skriver metoder som går att testa.

### Externa resurser

- 📖 [JUnits användarhandbok](https://docs.junit.org/current/user-guide/) beskriver hur du skriver och kör tester.
- 📖 [Assertions](https://docs.junit.org/current/api/org.junit.jupiter.api/org/junit/jupiter/api/Assertions.html) listar alla kontroller, till exempel `assertTrue` och `assertThrows`.

[^jupiter]: JUnit Jupiter är den del av JUnit som du skriver testerna med. I äldre versioner av Eclipse och i dialogrutor kan det stå **JUnit 5**. Tester i äldre exempel på nätet kan vara skrivna för JUnit 4, som importerar från `org.junit` i stället för `org.junit.jupiter.api`.

[^kompilering]: Eclipse markerar också andra kompileringsfel, till exempel en variabel som inte är deklarerad eller ett värde av fel typ. Koden följer då språkets grammatik men går ändå inte att kompilera.
