---
titel: Datastrukturer
kurs: programmering-1
moment: 09-datastrukturer
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, datastrukturer, arraylist, stack, kö, hashmap, filer, serialisering]
---

# Datastrukturer

_Programmering 1 · Moment 9 · Datastrukturer · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Vad är en datastruktur?

Java har ett antal samlingsklasser, datastrukturer, för att organisera data. Arrayen, som du redan har använt, är en effektiv och enkel datastruktur. De nya datastrukturerna kan ses som ett komplement till den.

Här används ordet *element* i stället för data eller objekt. Skillnaden är liten men finns. I vissa datastrukturer kan man till exempel lägga in `null`, och `null` är inget objekt.

Nackdelen med en vanlig array är att den har en fast storlek. Därför görs arrayer ofta onödigt stora för att allt säkert ska få plats. Det är också krångligt att lägga till och ta bort element mitt i en array.

Java har flera andra datastrukturer. Vilken du väljer beror på hur programmet ska hantera data, och valet påverkar hur effektivt programmet blir. Olika datastrukturer har olika styrkor och svagheter.

#### Några av Javas datastrukturer

- **ArrayList**
  - \+ Snabb att gå igenom och att hämta ett element med ett visst index. Växer automatiskt.
  - − Långsam att lägga till eller ta bort element i början eller mitten av listan.
- **HashMap**
  - \+ Snabb att lägga till, ta bort och hitta ett element med en nyckel.
  - − Elementen ligger inte i någon bestämd ordning.
- **Stack**
  Används när bara det senast inlagda elementet ska hämtas. Webbläsarens historik är ett exempel. När du backar hämtas den senast besökta sidan.
- **Queue (kö)**
  Används när det element som lades in först ska hämtas först. Det fungerar som kön till en konsert. Den som vill in ställer sig sist, och den som har stått längst i kön kommer in först.
  En del hävdar att personer med hög prioritet går före i kön till populära ställen. Det kallas en **prioritetskö** och finns också som datastruktur.

## ArrayList

`ArrayList` är ett alternativ till en vanlig array. Den stora fördelen är att storleken ändras automatiskt medan programmet körs.

En `ArrayList` skapas så här:

```text
ArrayList<klass som ska lagras> namn = new ArrayList<>();
```

En `ArrayList` för text, `String`, skapas så här:[^diamant]

```java
ArrayList<String> arrayList = new ArrayList<>();
```

Det skapar en tom lista med referensen `arrayList`. Vet du att listan ska rymma minst ett visst antal element kan du ange antalet inom parentesen, till exempel `new ArrayList<>(10)`. Då reserveras plats för tio element från början, vilket kan ge bättre prestanda.

Några av klassens metoder:

| Metod | Beskrivning |
| --- | --- |
| `add(e)` | Lägger till ett element sist i listan. |
| `add(index, e)` | Lägger till ett element på index `index`. |
| `clear()` | Tömmer listan. |
| `get(index)` | Returnerar elementet på index `index`. |
| `isEmpty()` | Returnerar `true` om listan är tom. |
| `remove(index)` | Tar bort elementet på index `index`. |
| `remove(object)` | Tar bort objektet ur listan. |
| `size()` | Returnerar antalet element i listan. |

Fler metoder finns i 📖 [API-dokumentationen för ArrayList](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html).

Så lägger du till en sträng i listan:

```java
arrayList.add("Text");
```

Med två argument anger du också en plats. Efter `names.add(1, "Ulf")` i listan `[Lisa, Jan, Eva]` är ordningen `[Lisa, Ulf, Jan, Eva]`. Element från och med index 1 flyttas ett steg åt höger.

Så kan du skriva ut alla element i listan:

```java
for (int i = 0; i < arrayList.size(); i++) {
    System.out.println(arrayList.get(i));
}
```

Primitiva datatyper kan inte lagras direkt. Då används typens motsvarande klass, till exempel `Integer` för `int` och `Double` för `double`. En lista med heltal skapas så här:

```java
ArrayList<Integer> numbers = new ArrayList<>();
```

#### Exempel: ord

Programmet läser in ord som användaren matar in och skriver sedan ut alla ord.

```java
import java.util.ArrayList;
import java.util.Scanner;

public class ArrayListTest {
    private final ArrayList<String> arrayList = new ArrayList<>();
    private final Scanner input = new Scanner(System.in);

    public void readWords() {
        String choice;
        do {
            System.out.println("Mata in ett ord:");
            String word = input.nextLine();
            arrayList.add(word);
            System.out.println("Skriv 'a' för att avsluta eller tryck Enter för att fortsätta.");
            choice = input.nextLine();
        } while (!choice.equalsIgnoreCase("a"));
    }

    public void printWords() {
        for (int i = 0; i < arrayList.size(); i++) {
            System.out.println(arrayList.get(i));
        }
    }

    public static void main(String[] args) {
        ArrayListTest test = new ArrayListTest();
        test.readWords();
        test.printWords();
    }
}
```

## Stack

I en stack lagras och hämtas data enligt principen **LIFO** (last in, first out), sist in först ut. Elementen läggs på varandra i en hög, och bara det översta, alltså det senast inlagda, kan hämtas och tas bort.

En webbläsare kan spara besökta adresser i en stack. När du backar hämtas och tas den senast inlagda adressen bort.

En stack har två viktiga operationer, **push** och **pop**. Push lägger ett nytt element överst i stacken, och pop hämtar och tar bort det översta elementet. I Java finns också **peek**, som hämtar det översta elementet utan att ta bort det.

Diagram efter Data stack.svg, Wikimedia Commons, allmän egendom.

```mermaid
block-beta
    columns 3
    ny["Element läggs till<br/>push"] space ut["Element tas bort<br/>pop"]
    space topp["Översta elementet"] space
    space e2["Element"] space
    space e3["Element"] space
    space e4["Element"] space
    space e5["Element"] space
    ny --> topp
    topp --> ut
```

Några av metoderna i klassen `Stack`:[^stack]

| Metod | Beskrivning |
| --- | --- |
| `empty()` | Returnerar `true` om stacken är tom. |
| `peek()` | Hämtar det översta elementet **utan att ta bort det**. |
| `pop()` | Hämtar det översta elementet **och tar bort det**. |
| `push(e)` | Lägger ett element överst i stacken. |
| `search(object)` | Returnerar objektets position räknat från toppen, där det översta har position 1, eller −1 om objektet saknas. |

#### Exempel: webbhistorik

```java
import java.util.Stack;

public class StackTest {

    public static void main(String[] args) {
        Stack<String> history = new Stack<>();
        history.push("skolverket.se");
        history.push("wikipedia.org");
        history.push("oracle.com");

        System.out.println("Nuvarande sida: " + history.peek()); // oracle.com
        history.pop();                                          // Backa en sida
        System.out.println("Efter bakåt: " + history.peek());    // wikipedia.org
    }
}
```

## Queue, kö

I en kö, **queue**, lagras och hämtas data enligt principen **FIFO** (first in, first out), först in först ut. Elementen ställer sig efter varandra, och bara det element som kom in först kan hämtas. Det fungerar som kön till kassan i en affär.

Ett program som lyssnar efter knapptryckningar kan lagra dem i en kö. Den knapptryckning som har legat längst i kön hanteras först.

En kö har två viktiga operationer, **enqueue** och **dequeue**. Enqueue lägger ett element sist i kön, och dequeue tar bort det första elementet. I Java heter de i stället **add** och **poll**.

Diagram efter Data Queue.svg, Wikimedia Commons, CC BY-SA 3.0.

```mermaid
flowchart LR
    in[Element] -->|add| bak
    subgraph ko[Kö]
        bak[Element längst bak] ~~~ e2[Element] ~~~ e3[Element] ~~~ e4[Element] ~~~ fram[Element längst fram]
    end
    fram -->|poll| ut[Element]
```

`Queue` är ett gränssnitt. En kö skapas därför med en klass som implementerar det, till exempel `ArrayDeque` eller `LinkedList`:

```java
Queue<String> queue = new ArrayDeque<>();
```

Några av metoderna i `Queue`:

| Metod | Beskrivning |
| --- | --- |
| `add(e)` | Lägger ett element sist i kön. |
| `peek()` | Hämtar det första elementet **utan att ta bort det**. |
| `poll()` | Hämtar det första elementet **och tar bort det**. |

#### Exempel: kassakö

```java
import java.util.ArrayDeque;
import java.util.Queue;

public class QueueTest {

    public static void main(String[] args) {
        Queue<String> queue = new ArrayDeque<>();
        queue.add("Anna");
        queue.add("Bo");
        queue.add("Cecilia");

        System.out.println("Först i kön: " + queue.peek()); // Anna
        System.out.println("Betjänas: " + queue.poll());    // Anna
        System.out.println("Först i kön: " + queue.peek()); // Bo
    }
}
```

## HashMap

En array sparar data på fasta index. En `HashMap` sparar i stället data med **nycklar** (keys). Nyckeln kan vara av olika typer, till exempel en sträng.

När du skapar en `HashMap` anger du först nyckelns typ och sedan klassen för värdena som ska lagras:

```text
HashMap<nyckelns typ, klass som ska lagras> namn = new HashMap<>();
```

En `HashMap` med text, `String`, som både nyckel och värde skapas så här:

```java
HashMap<String, String> customerMap = new HashMap<>();
```

Några av metoderna i `HashMap`:

| Metod | Beskrivning |
| --- | --- |
| `clear()` | Tar bort alla element. |
| `containsKey(key)` | Returnerar `true` om nyckeln finns. |
| `get(key)` | Returnerar elementet med nyckeln `key`. |
| `isEmpty()` | Returnerar `true` om samlingen är tom. |
| `put(key, e)` | Lägger till ett element med nyckeln `key`. Finns nyckeln redan ersätts det gamla elementet. |
| `remove(key)` | Tar bort elementet med nyckeln `key`. |
| `size()` | Returnerar antalet element. |

Fler metoder finns i 📖 [API-dokumentationen för HashMap](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html).

Så lägger du till en sträng med en sträng som nyckel:

```java
customerMap.put("19880201-XXXX", "Henrik Bygren");
```

Så kan du skriva ut alla element:

```java
for (String key : customerMap.keySet()) {
    System.out.println(key + ", " + customerMap.get(key));
}
```

Den här sortens `for`-slinga kallas ofta *for-each-slinga*. Första varvet får variabeln `key` den första nyckeln i `customerMap`, och koden i kodblocket körs. Andra varvet får `key` den andra nyckeln, och så vidare tills alla nycklar är genomgångna. En for-each-slinga fungerar också för arrayer och för `ArrayList`.[^foreach]

#### Exempel: kundregister

Programmet hanterar kunder och sparar namn och personnummer. Det ska kunna

- lägga till nya kunder,
- ta bort kunder och
- visa ett uppdaterat kundregister.

Programmet har ett grafiskt användargränssnitt. Se [Grafiskt användargränssnitt](../08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt.md).

1. Skapa ett nytt Javaprojekt och en ny WindowBuilder-klass, ***JFrame***. Kalla klassen `CustomerRegister`.
2. Designa fönstret som på bilden. Var noga med att namnge komponenterna som bilden visar.

   ![Fönstret Kundregister med textfälten tfSsn (personnummer) och tfName (namn), knapparna btnAdd (Lägg till) och btnDelete (Ta bort) och textytan txtCustomer.](../.img/09-datastrukturer/datastrukturer-kundregister.png)

3. Klicka på fliken ***Source*** och skapa en `HashMap` överst i klassen:

   ```java
   public class CustomerRegister extends JFrame {
       private HashMap<String, String> customerMap = new HashMap<>();
       ...
   ```

4. Skapa en händelselyssnare för knappen ***Lägg till***:

   ```java
   btnAdd.addActionListener(e -> {
       String key = tfSsn.getText();
       String value = tfName.getText();
       customerMap.put(key, value);
       txtCustomer.append(key + ", " + value + "\n");
       tfSsn.setText("");
       tfName.setText("");
   });
   ```

5. Skapa en metod som tömmer textytan `txtCustomer` och skriver ut allt i `customerMap`. Placera den ovanför `main`.

   ```java
   private void printCustomerList() {
       txtCustomer.setText("");
       for (String key : customerMap.keySet()) {
           String name = customerMap.get(key);
           txtCustomer.append(key + ", " + name + "\n");
       }
   }
   ```

6. Skapa en händelselyssnare för knappen ***Ta bort***:

   ```java
   btnDelete.addActionListener(e -> {
       String key = JOptionPane.showInputDialog(null,
               "Ange personnumret för kunden som ska tas bort.");
       customerMap.remove(key);
       printCustomerList();
   });
   ```

Nu bör programmet fungera enligt specifikationen. Tyvärr försvinner alla uppgifter när programmet stängs. Det åtgärdas i nästa avsnitt.

## Spara en datastruktur i en fil

I förra exemplet försvann innehållet i `customerMap` när programmet stängdes. Nu ska vi spara datastrukturen med dess innehåll i en fil och läsa in den igen när programmet startar.

Så sparar du `customerMap` i filen `customer.dat`:[^resurser]

**Spara**

```java
try (ObjectOutputStream oos = new ObjectOutputStream(new FileOutputStream("customer.dat"))) {
    oos.writeObject(customerMap);
} catch (IOException ex) {
    ex.printStackTrace();
}
```

Filen hamnar i programmets arbetskatalog, i Eclipse projektmappen. Koden måste ligga i ett `try-catch`-block eftersom det kan uppstå fel när man hanterar filer.

Så läser du in filen till `customerMap`:[^unchecked]

**Läsa in**

```java
try (ObjectInputStream ois = new ObjectInputStream(new FileInputStream("customer.dat"))) {
    @SuppressWarnings("unchecked")
    HashMap<String, String> saved = (HashMap<String, String>) ois.readObject();
    customerMap = saved;
} catch (IOException | ClassNotFoundException ex) {
    ex.printStackTrace();
}
```

Första gången programmet startar finns ingen fil. Då skrivs ett felmeddelande ut, men programmet fortsätter med en tom `customerMap`.

#### Exempel: spara kundregistret

Vi fortsätter med [exemplet med kundregister](#exempel-kundregister).

1. Markera JFrame-fönstret och högerklicka. Välj ***Add event handler › window › windowClosing***.

   ![Högerklicksmenyn med Add event handler, window och windowClosing.](../.img/09-datastrukturer/datastrukturer-windowclosing.png)

2. Skriv in koden för att spara i metoden som skapas.
3. Gör likadant med ***Add event handler › window › windowOpened***. Skriv in koden för att läsa in, följd av ett anrop av `printCustomerList()`.

#### Exempel: egna objekt i en HashMap

Nu ska objekt av en egen klass läggas i `customerMap`. Vi utgår från förra exemplet och klassen `Person` från [uppgift 4](../07-klasser-och-objekt/uppgifter.md#uppgift-4-) i momentet om klasser och objekt.

```mermaid
classDiagram
    class Person {
        -String name
        -String ssn
        -String phone
        +Person(String name, String ssn, String phone)
        +getName() String
        +getSsn() String
        +getPhone() String
        +setPhone(String phone) void
    }
```

> För att ett objekt ska kunna sparas i en fil och återskapas från den måste klassen implementera gränssnittet `Serializable`.

1. Lägg till klassen `Person` i projektet och skriv `implements Serializable` efter klassnamnet:

   ```java
   public class Person implements Serializable {
       private static final long serialVersionUID = 1L;
   ```

   Konstanten `serialVersionUID` är klassens versionsnummer vid serialisering. Utan den varnar Eclipse.

2. Ändra designen som på bilden. Det nya textfältet heter `tfPhone`.

   ![Fönstret Kundregister med textfälten Personnummer, Namn och Telefon (tfPhone) under varandra, knapparna Lägg till och Ta bort och textytan till höger.](../.img/09-datastrukturer/datastrukturer-kundregister-telefon.png)

3. Klicka på fliken ***Source*** och ändra `HashMap` överst i klassen:

   ```java
   public class CustomerRegister extends JFrame {
       private HashMap<String, Person> customerMap = new HashMap<>();
       ...
   ```

   Ändra också typen till `HashMap<String, Person>` i koden som läser in filen.

4. Ändra händelselyssnaren för ***Lägg till***:

   ```java
   btnAdd.addActionListener(e -> {
       String key = tfSsn.getText();
       Person customer = new Person(tfName.getText(), tfSsn.getText(), tfPhone.getText());
       customerMap.put(key, customer);
       txtCustomer.append(customer.getSsn() + ", " + customer.getName() + ", "
               + customer.getPhone() + "\n");
       tfSsn.setText("");
       tfName.setText("");
       tfPhone.setText("");
   });
   ```

5. Händelselyssnaren för ***Ta bort*** är densamma som förut.
6. Ändra metoden `printCustomerList`:

   ```java
   private void printCustomerList() {
       txtCustomer.setText("");
       for (String key : customerMap.keySet()) {
           Person customer = customerMap.get(key);
           txtCustomer.append(customer.getSsn() + ", " + customer.getName() + ", "
                   + customer.getPhone() + "\n");
       }
   }
   ```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [The Java Tutorials: Collections](https://docs.oracle.com/javase/tutorial/collections/index.html): Oracles genomgång av Javas samlingsklasser.

[^diamant]: Sedan Java 7 kan typen utelämnas efter `new`, så kallad diamantoperator (`<>`). Originalet skrev typen två gånger, till exempel `new ArrayList<String>()`.

[^stack]: Javas API-dokumentation rekommenderar gränssnittet `Deque`, till exempel `ArrayDeque`, framför den äldre klassen `Stack`. `ArrayDeque` har metoderna `push`, `pop` och `peek`. 📖 [API-dokumentationen för Stack](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Stack.html).

[^foreach]: 📖 [The Java Tutorials: The for Statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/for.html) beskriver for-each-slingan, som där kallas enhanced for.

[^resurser]: `try` med resurser inom parentes stänger filen automatiskt, även om ett fel uppstår. Det finns sedan Java 7. Originalet stängde strömmen med `close()` i `try`-blocket och fångade `Exception`. 📖 [The Java Tutorials: The try-with-resources Statement](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html).

[^unchecked]: `readObject` returnerar `Object`, så resultatet måste typomvandlas. Kompilatorn kan inte kontrollera typen inuti `HashMap` och varnar för det. `@SuppressWarnings("unchecked")` tar bort varningen. Originalet typomvandlade till `HashMap` utan typparametrar.
