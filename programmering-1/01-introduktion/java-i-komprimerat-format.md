# Strukturer

## Grundstrukturen för program

I programmering, oavsett programmeringsspråk, finns ett antal strukturer som används vid konstruktion av program. Kan vi dessa kan vi programmera, enkelt!

- **Inmatning\**
  För att kunna utföra en uppgift behöver programmet information. Det kan vara från skärmen, sensorer eller en fil.

- **Utmatning\**
  Resultatet av programmet! Kan vara ett tal, text, bild, en motor som startar.

- **Sekventiell exekvering\**
  Exekverar instruktioner, en efter en.

- **Villkorsstyrd exekvering\**
  Utifrån ett villkor, hoppar över eller exekverar ett visst antal instruktioner.

- **Repetition\**
  Repeterar ett antal instruktioner, oftast med viss variation av den data som behandlas.

- **Återanvändning\**
  Ett antal instruktioner i en sekvens kan skrivas separat och namnges för att kunna anropas flera gånger från programmet.

## Grundstommen till ett Javaprogram

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>/**<br />
* Klassen skall ha samma namn som filen (ClassName.java)<br />
* Klassnamn börjar ALLTID med stor bokstav<br />
*/<br />
public class ClassName {<br />
<br />
public static void main(String[] args) {<br />
// Här börjar programmet köras<br />
<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Inmatning

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>Scanner input = new Scanner(System.in);<br />
<br />
String name = input.nextLine(); // Läser in en string<br />
int intNumber = input.nextInt(); // Läser in ett heltal<br />
double number = input.nextDouble(); // Läser in ett flyttal</p>
</blockquote></td>
</tr>
</tbody>
</table>

## Utmatning

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>System.out.println("Utmatning av text till konsolen");<br />
System.out.println("Hej " + name);<br />
System.out.println("number = " + number);<br />
System.out.println("" + intNumber); // Om bara ett tal skall skrivas ut</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Kommentarer

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>// Kommentar börjar med två slash och avslutas vid radslut<br />
// eller<br />
/*<br />
Här är kommentar över flera rader.<br />
Börjar med slash stjärna och avslutas med stjärna slash.<br />
*/</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Villkor och kodblock

### if - else

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public static void main(String[] args) {<br />
Scanner input = new Scanner(System.in);<br />
<br />
System.out.println("Skatteberäkning");<br />
<br />
System.out.println("Ange din årsinkomst: ");<br />
double salary = input.nextDouble();<br />
<br />
double tax = 0;<br />
<br />
if(salary &gt; 420000){<br />
tax = 0.43*salary;<br />
}else{<br />
tax = 0.31*salary;<br />
}<br />
<br />
System.out.println("Skatt = " + tax);<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

### if-else-if

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public static void main(String[] args) {<br />
Scanner input = new Scanner(System.in);<br />
<br />
System.out.println("Ange resultatet: ");<br />
int score = input.nextInt();<br />
<br />
char letter;<br />
<br />
if(score &gt;= 90){<br />
letter = 'A';<br />
}else if(score &gt;= 80){<br />
letter = 'B';<br />
}else if(score &gt;= 70){<br />
letter = 'C';<br />
}else if(score &gt;= 60){<br />
letter = 'D';<br />
}else if(score &gt;= 50){<br />
letter = 'E';<br />
}else{<br />
letter = 'F';<br />
}<br />
<br />
System.out.println("Betyg = " + letter);<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

### switch-case

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public static void main(String[] args) {<br />
int day = 3;<br />
<br />
String weekDayString;<br />
<br />
switch (day) {<br />
case 1: weekDayString = "Måndag";<br />
break;<br />
case 2: weekDayString = "Tisdag";<br />
break;<br />
case 3: weekDayString = "Onsdag";<br />
break;<br />
case 4: weekDayString = "Torsdag";<br />
break;<br />
case 5: weekDayString = "Fredag";<br />
break;<br />
case 6: weekDayString = "Lördag";<br />
break;<br />
case 7: weekDayString = "Söndag";<br />
break;<br />
default: weekDayString = "Felaktig inmatning";<br />
break;<br />
}<br />
System.out.println(weekDayString);<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Felhantering

### try - catch

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class TryCatch {</p>
<p>public static void main(String[] args) {</p>
<p>int taljare = 10;</p>
<p>int namnare = 0;</p>
<p>try {</p>
<p>int kvot = taljare / namnare;</p>
<p>System.<em>out</em>.println("Kvoten = " + kvot);</p>
<p>} catch(Exception e) {</p>
<p>System.<em>out</em>.println("Division med 0!");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class TryCatch {</p>
<p>public static void main(String[] args) {</p>
<p>Scanner input = new Scanner(System.in);</p>
<p>try {</p>
<p>int taljare = input.nextInt();</p>
<p>int namnare = input.nextInt();</p>
<p>int kvot = taljare / namnare;</p>
<p>System.out.println("Kvoten = " + kvot);</p>
<p>}catch(ArithmeticException ae) {</p>
<p>System.out.println("Division med 0!");</p>
<p>}catch(InputMismatchException ime) {</p>
<p>System.out.println("Felaktigt format på det inmatade talet!");</p>
<p>}catch (Exception e) { // Övriga fel!</p>
<p>System.out.println("Något gick fel!");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## Repetition

### while

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public static void main(String[] args){<br />
<br />
int i = 1;<br />
<br />
while(i &lt; 4){<br />
System.out.println("Sats 1 " + "repetition: " + i);<br />
System.out.println("Sats 2 " + "repetition: " + i);<br />
System.out.println("Sats 3 " + "repetition: " + i +"\n");<br />
<br />
i++;<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

### do-while

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public static void main(String[] args){<br />
<br />
int i = 1;<br />
<br />
do{<br />
System.out.println("Sats 1 " + "repetition: " + i);<br />
System.out.println("Sats 2 " + "repetition: " + i);<br />
System.out.println("Sats 3 " + "repetition: " + i +"\n");<br />
<br />
i++;<br />
}while(i &lt; 4);<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

### for

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public static void main(String[] args){<br />
<br />
int start = 0, stop = 10, steg = 2;<br />
<br />
for(int i = start; i &lt; stop; i += steg){ // stop ej med!!<br />
System.out.println("i = " + i);<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Array

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public static void main(String[] args){<br />
<br />
int[] array = new int[5]; // Skapar tom array med plats för 5 int<br />
<br />
array[0] = 56; // Lägger till 56 på position 0<br />
array[1] = 12; // Lägger till 12 på position 1<br />
array[2] = 11; // Lägger till 11 på position 2<br />
array[3] = 20; // Lägger till 20 på position 3<br />
array[4] = 32; // Lägger till 32 på position 4<br />
<br />
// Alternativt int[] array = {56, 12, 11, 20, 32};<br />
<br />
System.out.println("" + array[2]); // Skriver ut 11<br />
<br />
// Gå igenom hela arrayen<br />
for(int i = 0; i &lt; array.length; i++){<br />
System.out.println("" + array[i]);<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Metoder

**En metod i Java har grundstrukturen enligt nedan**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>static</strong> <strong>returtyp</strong> metodNamn(<strong>typ</strong> variabelnamn, <strong>typ</strong> variabelnamn, ...){</p>
<p>// Kod</p>
<p>return värde eller variabel;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### \
Metod som returnerar

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public class TestClass {<br />
// Metod<br />
public static int square(int number){<br />
int sqr = number * number;<br />
return sqr;<br />
}<br />
<br />
public static void main(String[] args){<br />
int number = 10;</mark></p>
<p><mark>// Anrop av metod, sqr tilldelas returvärdet<br />
int sqr = square(number);</mark></p>
<p><mark>}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

### \
Metod som inte returnerar

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public class TestClass {<br />
<br />
public static void printStars(int nrOfStars){<br />
for(int i = 0; i &lt; nrOfStars; i++){<br />
System.out.print('*');<br />
}<br />
}<br />
<br />
public static void main(String[] args){<br />
printStars(6);<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

### \
Metod som anropar metod

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public class RectangleTest {<br />
/** Skriver ut en rad med stjärnor */<br />
public static void printStars(int nrOfStars){<br />
for(int i = 0; i &lt; nrOfStars; i++){<br />
System.out.print('*');<br />
}<br />
}<br />
<br />
/** Skriver ut en rektangel med stjärnor */<br />
public static void printRectangle(int width, int height){<br />
for(int i = 0; i &lt; height; i++){<br />
printStars(width);<br />
System.out.println(); // Radbrytning för ny rad.<br />
}<br />
}<br />
<br />
public static void main(String[] args) {<br />
Scanner input = new Scanner(System.in);<br />
<br />
System.out.println("Ange höjd och bredd på en rektangel du<br />
vill rita: ");<br />
int height = input.nextInt();<br />
int width = input.nextInt();<br />
<br />
printRectangle(width, height);<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## OOP

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public class Person {<br />
// Instansvariabler<br />
private String name;<br />
private int age;<br />
<br />
/** Konstruktor */<br />
public Person(String name, int age){<br />
this.name = name;<br />
this.age = age;<br />
}<br />
<br />
/** Åtkomstmetod, set-metod */<br />
public void setAge(int age){<br />
this.age = age;<br />
}<br />
<br />
/** Åtkomstmetod, get-metod */<br />
public int getAge(){<br />
return this.age;<br />
}<br />
<br />
public void printInfo(){<br />
System.out.println("Namn: " + name);<br />
System.out.println("Ålder: " + age);<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public class TestClass {<br />
<br />
public static void main(String[] args) {<br />
Scanner input = new Scanner(System.in);<br />
<br />
Person person = new Person("Henrik", 53);<br />
<br />
person.setAge(22); // Ändrar age till 22<br />
person.printInfo(); // Anropar metoden printInfo<br />
<br />
System.out.println(person.getAge()); // Skriver ut ålder<br />
<br />
Person[] personArray = new Person[3]; // Array med 3 personer<br />
<br />
// Läser in personer i arrayen<br />
for(int i = 0; i &lt; personArray.length; i++){<br />
System.out.println("Namn: ");<br />
String name = input.next();<br />
<br />
System.out.println("Ålder: ");<br />
int age = input.nextInt();<br />
<br />
personArray[i] = new Person(name, age);<br />
}<br />
<br />
// Skriver ut alla personer i arrayen<br />
for(int i = 0; i &lt; personArray.length; i++){<br />
personArray[i].printInfo();<br />
}<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Datastrukturer

### ArrayList

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public class ArrayListTest {<br />
private ArrayList&lt;String&gt; arrayList = new ArrayList&lt;&gt;();<br />
private Scanner input = new Scanner(System.in);<br />
<br />
public ArrayListTest(){<br />
readWords();<br />
printWords();<br />
}<br />
<br />
public void readWords(){<br />
String choise;<br />
<br />
do{<br />
System.out.println("Mata in ett ord: ");<br />
String word = input.nextLine();<br />
<br />
arrayList.add(word);<br />
<br />
System.out.println("Avsluta med 'a' forsätt, tryck enter");<br />
choise = input.nextLine();<br />
<br />
}while(!choise.equalsIgnoreCase("a"));<br />
}<br />
<br />
public void printWords(){<br />
for(int i = 0; i &lt; arrayList.size(); i++){<br />
System.out.println(arrayList.get(i));<br />
}<br />
}<br />
<br />
public static void main(String[] args) {<br />
new ArrayListTest();<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

### \
HashMap

När man skapar en HashMap anges nyckelns typ följt av vilken klass objekten som skall lagras tillhör.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>HashMap&lt;nyckelns typ, klass som HashMap skall lagra&gt; namnPåReferensenTillHashMap<br />
= <strong>new</strong> HashMap&lt;&gt;();</td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>public class TestClass {<br />
<br />
public static void main(String[] args) {<br />
HashMap&lt;String, String&gt; hashMap = new HashMap&lt;&gt;();<br />
<br />
hashMap.put("19880201-1212", "Henrik Bygren");<br />
hashMap.put("19561123-2344", "Ewa Larsson");<br />
hashMap.put("19941011-4684", "Pia Olsson");<br />
<br />
// Loopar igenom en hashmap<br />
for (String key : hashMap.keySet()) {<br />
System.out.println(key + ", " + hashMap.get(key));<br />
}<br />
}<br />
}</mark></p>
</blockquote></td>
</tr>
</tbody>
</table>

# Datatyper

|  |  |  |  |
|----|----|----|----|
| **Typ** | **Benämns** | **Exempel** | **Anmärkning** |
| Sträng | string | String name = **"Henrik";** | Text som skrivs mellan “ och “. |
| Tecken | char | char letter = ‘A’; | skrivs mellan ‘ och ‘. |
| Heltal | integer | int age = 53; |  |
| Decimaltal | double | double length = 1.78; | Använd punkt som decimaltecken. |

# Operatorer

### Tilldelningsoperatorer

|              |                             |             |                    |
|--------------|-----------------------------|-------------|--------------------|
| **Operator** | **Beskrivning**             | **Exempel** | **Ekvivalent med** |
| =            | Tilldelning                 | x = 3;      |                    |
| +=           | Ökar variabelns värde       | x += 4;     | x = x + 4;         |
| -=           | Minskar variabelns värde    | x -= 4;     | x = x - 1;         |
| \*=          | Multiplicerar med variabeln | x \*= 4:    | x = x \* 4;        |
| /=           | Dividerar variabeln         | x /= 4;     | x = x / 4;         |
| ++           | Ökar variabeln med 1        | x++;        | x = x + 1;         |
| --           | Minskar variabeln med 1     | x--;        | x = x - 1;         |

### Aritmetiska operatorer

Förutom operatorerna +, - ,\* och / för de fyra räknesätten finns även.

|              |                               |             |
|--------------|-------------------------------|-------------|
| **Operator** | **Beskrivning**               | **Exempel** |
| /            | heltalsdivision om **int**    | 5 / 3 ⇒ 1   |
| %            | Modulus, rest vid heltals div | 5 % 3 ⇒ 2   |

### Jämförande operatorer

|                          |                        |          |
|--------------------------|:----------------------:|:--------:|
| **Betydelse**            | **Matematiskt tecken** | **Java** |
| Mindre än                |           \<           |    \<    |
| Större än                |           \>           |    \>    |
| Mindre än eller lika med |           ≤            |   \<=    |
| Större än eller lika med |           ≥            |   \>=    |
| Lika med                 |           =            |    ==    |
| Skilt från               |           ≠            |    !=    |

### Logiska operatorer

|  |  |  |
|:--:|:--:|:--:|
| **Operator** | **Beskrivning** | **Exempel (a = True, b = False)** |
| && | Båda villkoren skall skall vara sanna. | (a && b) ⇒ False |
| \|\| | Om något av villkoren är sanna blir uttrycket sant. | (a \|\| b) ⇒ True |
| ! | Icke, sant om villkoret är falskt. | !(a && b) ⇒True |

# Bli en bättre programmerare

För att bli en bra programmerare skall man kunna tillämpa programmeringen. Förmågan för detta kallas ***computational thinking.***

## Vad är computational thinking (CT) 

Computational thinking eller “datalogiskt tänkande” som det brukar översättas till, är en problemlösningsstrategi anpassad till datavetenskapen.

**Datalogiskt tänkande kan beskrivas med**[^1]

- *Nedbrytning* - bryta ner ett komplext problem i mindre, mer hanterbara delar.

- *Mönsterigenkänning* - letar efter likheter mellan och inom problem.

- *Abstraktion* - att fokus på den viktiga informationen och ignorera irrelevanta detaljer.

- *Algoritmer* - utveckla steg-för-steg lösningar, eller regler att följa vid problemlösning.

[^1]: [<u>http://www.bbc.co.uk/education/guides/zp92mp3/revision</u>](http://www.bbc.co.uk/education/guides/zp92mp3/revision)
