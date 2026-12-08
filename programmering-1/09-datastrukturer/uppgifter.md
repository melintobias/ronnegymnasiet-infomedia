# Teoriuppgifter

1.  Vad är en **Datastruktur**?

2.  Beskriv kortfattat följande datastrukturer\
    a\) ArrayList\
    b\) Stack\
    c\) Queue\
    d\) HashMap

3.  Vilken datastruktur bör man välja om man prioriterar hastighet för att hitta ett specifikt element?

4.  Vilken datastruktur bör man välja om man ofta itererar genom sin datastruktur?

5.  Vad måste en klass implementera för att en instans av klassen skall kunna sparas i en fil?

# Praktiska uppgifter

### Uppgift 1

Skapa en metod som returnerar medelvärdet av talen i en ArrayList. Metodhuvudet skall se ut som nedan.

|                                                              |
|:-------------------------------------------------------------|
| **public** **double** average(ArrayList\<Double\> arrayList) |

Se även till att testa metoden.

### Uppgift 2

Skriv ett program som läser in ett antal heltal. Heltalen skall placeras dels i en stack och dels i en kö.

Därefter skall allt i stacken och kön tömmas och skrivas ut på skärmen.

För att skapa en kö i Java, som lagrar heltal, får man skriva

|                                                           |
|-----------------------------------------------------------|
| Queue\<Integer\> queue = **new** LinkedList\<Integer\>(); |

### ↗Uppgift 3

Gör ett program som läser in ISBN och titlar till böcker i en hashmap.

Följande krav gäller för programmet.

- Programmet skall ha en design enligt bilden nedan.\
  ![](../.img/09-datastrukturer/uppgifter-1.png)

- När man klickar på knappen “Lägg till” skall boken läggas in i hashmap:en med ISBN som nyckel. Dessutom skall ISBN och boktitel skrivas ut i den stora textytan.

- När man klickar på knappen “Sök på ISBN” skall en dialogruta med ett inmatningsfält visas där man kan mata in ett ISBN-nummer.\
  Resultatet av sökningen skall visas i den stora etiketten under knapparna. Boktiteln skall skrivas ut tillsammans med ISBN-nummret.\
  För att skapa och ta emot ISBN kan man skriv

|                                                                         |
|:------------------------------------------------------------------------|
| String isbn = JOptionPane.*showInputDialog*(**null**, "Ange ISBN -nr"); |

### ↑Uppgift 4

Uppgiften bygger vidare på uppgift 3.

Lägg till en knapp “Sök på titel”. När man klickar på knappen skall en dialogruta med ett inmatningsfält visas, där man kan mata in en boktitel.

Resultatet av sökningen skall visas i den stora etiketten under knapparna. Boktiteln skall skrivas ut tillsammans med ISBN-nummret.

**Tips!**\
Gör en for-loop som går igenom din hashmap. Jämför varje titel med den titel användaren matade in.

### \*Uppgift 5

Gör endast denna uppgift om du har tid över.

Fortsätt på uppgift 3 eller 4. Skapa en klass enligt klassdiagrammet nedan.

![](../.img/09-datastrukturer/uppgifter-2.png)

Följande förändringar av programmet skall göras.

- Vår hashmap skall nu deklareras som nedan, med reservation för namnet.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>private</strong> HashMap&lt;String, <strong>Book</strong>&gt; bookMap =</p>
<p><strong>new</strong> HashMap&lt;String, <strong>Book</strong>&gt;();</p></td>
</tr>
</tbody>
</table>

- Skapa ett nytt textfält för författare.

- När man lägger till en bok skall den sparas i en instans av klassen Book. Den skall även placeras i vår hashmap.

- När programmet avslutas skall vår hashmap sparas till en fil.

- När programmet startar skall vår hashmap läsa in från filen vi skapade i punkten ovan.
