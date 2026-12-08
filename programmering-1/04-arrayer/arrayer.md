**När en användare av våra program matar in uppgifter, sparar vi dessa i variabler. En variabel per inläst uppgift. I programmet Excel kan det matas in upp mot tusen olika värden i rutnätet, där varje värde måste sparas i datorns minne.**

**Med nuvarande kunskaper blir det oöverstigligt att spara den mängden data. Det är här begreppet arrayer kommer in och förenklar hanteringen av stora mängder data.**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>En array är en datastruktur som kan samla flera olika värden av samma datatyp. Varje värde identifieras med ett index. Första värdet har alltid index = 0. En variabel kan endast innehålla ett värde medans en array kan innehålla ett valfritt antal värden.</p>
<p>Andra namn för array är vektor, matris eller fält.</p></td>
</tr>
</tbody>
</table>

# 1 Vad är en array

För att förklara skillnaden mellan “vanliga” variabler och arrayer kan vi likna variabler vid boxar eller lådor. Dessa lådor tilldelas ett namn och ett innehåll.

![](../.img/04-arrayer/arrayer-1.png)

Detta motsvarar

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong> tal = 56;</p>
<p>//eller</p>
<p>int tal;</p>
<p>tal = 56;</p></td>
</tr>
</tbody>
</table>

![](../.img/04-arrayer/arrayer-1.png)

En array kan liknas vid en byrå med ett bestämt antal lådor. Varje låda har ett index, så att man kan särskilja de olika lådorna i byrån.

I Java skriver man

<table style="width:58%;">
<colgroup>
<col style="width: 58%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong>[] talArray = <strong>new</strong> <strong>int</strong>[5];</p>
<p>talArray[0] = 56;</p>
<p>talArray[1] = 12;</p>
<p>talArray[2] = 11;</p>
<p>talArray[3] = 20;</p>
<p>talArray[5] = 32;</p></td>
</tr>
</tbody>
</table>

om vi vill deklarera en array med 5 heltal med namnet *talArray*.

Efter deklarationen tilldelas varje “låda” ett värde. Det går även att deklarera och tilldela på en och samma rad.

|                                              |
|:---------------------------------------------|
| **int**\[\] talArray = {56, 12, 11, 20, 32}; |

För att skriva ut det 3:e talet skriver man.

|                                          |
|:-----------------------------------------|
| System.***out***.println(talArray\[2\]); |

Lägg märke till att de 3:e talet har index 2.

Array har en egenskap *length* som returnerar antalet element i arrayen som ett heltal.

|                                                            |
|:-----------------------------------------------------------|
| System.***out***.println(talArray.length); // Skriver ut 5 |

Sista elementen i *talArray* har positionen (talArray.length -1). Detta gäller för alla arrayer oavsett storlek eller typ.

# 2 In- och utmatning

Enklast att visa hur man sköter in- och utmatning av värden till/från en array är att titta på ett enkelt exempel.

#### Exempel 2.1

Programmet kommer läsa in fyra heltal och därefter skriva ut dessa.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ArrayTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>double</strong>[] talArray = <strong>new</strong> <strong>double</strong>[4];</p>
<p>System.<em><strong>out</strong></em>.println("Mata in 4:a flyttal");</p>
<p>talArray[0] = input.nextDouble();</p>
<p>talArray[1] = input.nextDouble();</p>
<p>talArray[2] = input.nextDouble();</p>
<p>talArray[3] = input.nextDouble();</p>
<p>System.<em><strong>out</strong></em>.println("Talen i vår array: " + talArray[0] +" "+</p>
<p>talArray[1] +" "+ talArray[2] +" "+ talArray[3]);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 3 Mer om felhantering

Ett vanligt fel som uppstår när man arbetar med arrayer, är att man använder ett index som inte finns. Ofta beroende på att man glömmer att det sista indexet = (anta element -1)

#### Exempel 3.1

Med detta exempel kan vi testa och åtgärda fel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ArrayException {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>String[] textArray = {"Henrik", "Ewa", "Linus", "Sara",</p>
<p>"Jessica"};</p>
<p>System.<em><strong>out</strong></em>.println("Vilket index i arrayen vill du skriva ut?</p>
<p>");</p>
<p><strong>int</strong> index = input.nextInt();</p>
<p>System.<em><strong>out</strong></em>.println("På index = " + index + " finns " +</p>
<p>textArray[index]);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Eftersom arrayen består av 5 textsträngar har den sista strängen index = 4. Om vi provar

att skriva in ett heltal ≥ 5 kommer felet

|                                |
|--------------------------------|
| ArrayIndexOutOfBoundsException |

uppstå.

För att åtgärda detta får vi använda try-catch-satsen runt sista raden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>try</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("På index = " + index + " finns " +</p>
<p>textArray[index]);</p>
<p>}<strong>catch</strong>(ArrayIndexOutOfBoundsException aiobe){</p>
<p>System.<em><strong>out</strong></em>.println("Felaktigt index!\nProva nytt index.");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Tyvärr kan även ett annat fel uppstå. Om man matar in 1,3 som index kommer programmet alstra felet

|                        |
|:-----------------------|
| InputMismatchException |

Detta beror på att programmet förväntar sig att det inmatade talet skall vara ett heltal och inget annat. För att tydliggöra detta för användaren kan man lägga till en catch-sats. Nu måste även raden för inläsningen av index vara inuti try-blocket.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>try</strong>{</p>
<p><strong>int</strong> index = input.nextInt();</p>
<p>System.<em><strong>out</strong></em>.println("På index = " + index + " finns " +</p>
<p>textArray[index]);</p>
<p>}<strong>catch</strong>(ArrayIndexOutOfBoundsException aiobe){</p>
<p>System.<em><strong>out</strong></em>.println("Index saknas!\nProva nytt index.");</p>
<p>}<strong>catch</strong>(InputMismatchException ime){</p>
<p>System.<em><strong>out</strong></em>.println("Felaktigt format på index!\nProva nytt index.");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Ett ytterligare alternativ, är att skapa **en** catch-sats som tar hand om alla de fel som kan alstras vid programkörningen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> ArrayException {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>String[] textArray = {"Henrik", "Ewa", "Linus", "Sara",</p>
<p>"Jessica"};</p>
<p>System.<em><strong>out</strong></em>.println("Vilket index i arrayen vill du skriva ut?</p>
<p>");</p>
<p><strong>try</strong>{</p>
<p><strong>int</strong> index = input.nextInt();</p>
<p>System.<em><strong>out</strong></em>.println("På index = " + index + " finns " +</p>
<p>textArray[index]);</p>
<p>}<strong>catch</strong>(Exception e){</p>
<p>System.<em><strong>out</strong></em>.println("Felaktigt index!\nProva nytt index.");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 3 Swap, byt plats på två element

Swap är det engelska ordet för byt. Ordet är en vanlig term inom programmering och datateknik. I vårt fall kommer det handla om att byta plats på två element i en array. Denna metod kommer vi ha nytta av när vi skall fördjupa oss i sorteringsalgoritmer.

#### Exempel 2.1

I detta exempel skall vi byta plats på första och sista elementet i en array. För att göra koden mer generell så kommer jag använda *length - 1* som index för sista elementet.

För att klara detta behöver vi skapa en temporär variabel som sparar värdet som ligger på position 0.

**Pseudokod för algoritmen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>temp = array[0]</p>
<p>array[0] = array[length -1]</p>
<p>array[length-1] = temp</p></td>
</tr>
</tbody>
</table>

![](../.img/04-arrayer/arrayer-1.png)

anledningen till att vi sparar *array\[0*\] i *temp*, är att dess värde skrivs över då vi kopierar värdet på sista elementet till *array\[0\]*.

Programmet i sin helhet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Swap {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong>[] array = {6, 3, 7, 1};</p>
<p>System.<em><strong>out</strong></em>.println("Före: array[0] = " + array[0] + ", " +</p>
<p>"array[length - 1] = " + array[array.length - 1]);</p>
<p><strong>int</strong> temp = array[0];</p>
<p>array[0] = array[array.length - 1];</p>
<p>array[array.length - 1] = temp;</p>
<p>System.<em><strong>out</strong></em>.println("Efter: array[0] = " + array[0] + ", " +</p>
<p>"array[length - 1] = " + array[array.length - 1]);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Även om vi ändrar storleken på arrayen så kommer vårt program att fungera. Detta beror bl.a. på raden

|                                         |
|-----------------------------------------|
| array\[0\] = array\[array.length - 1\]; |

Eftersom array.length är antalet positioner i arrayen kommer ***alltid*** sista positionen bli array.length - 1.

# 4 Stringklassen

Tidigare använde man ofta teckenarrayer för att spara text i olika programmeringsspråk. I Java skulle det kunna se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>char</strong>[] txt = input.next().toCharArray();</p>
<p>System.<em><strong>out</strong></em>.println((<strong>char</strong>[])txt);</p></td>
</tr>
</tbody>
</table>

I dag har de flesta programmeringsspråk någon form av behållare för text. Dessa textbehållare kallas för *abstrakta datatyper* (ADT). Med dessa följer ett antal metoder för att manipulera texträngar. Detta till skillnad mot de *primitiva datatyperna* som int, double och char.

Stringklassen är ingen regelrätt array utan en samlingsklass för tecken. Däremot har varje tecken ett eget index som vi kan nå med olika metoder beroende på vad vi vill göra.

Antag att vi har

|                              |
|:-----------------------------|
| String txt= "Henrik Bygren"; |

så kan bl.a. följande metoder användas.

<table style="width:96%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 25%" />
<col style="width: 37%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Metodanrop</strong></p></td>
<td style="text-align: left;"><p><strong>Returnerar</strong></p></td>
<td style="text-align: left;"><p><strong>Anmärkning</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>txt.charAt(2)</p></td>
<td style="text-align: left;"><p>n</p></td>
<td style="text-align: left;"><p>Tecknet med index 2.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>txt.length()</p></td>
<td style="text-align: left;"><p>13</p></td>
<td style="text-align: left;"><p>Antal tecken i strängen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>String [] txtArray = txt.split(" ");</p></td>
<td style="text-align: left;"><p>txtArray[0] = "Henrik"</p>
<p>txtArray[1] = "Bygren"</p></td>
<td style="text-align: left;"><p>Delar upp strängen med mellanslag som delare.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>txt.substring(0, 6);</p></td>
<td style="text-align: left;"><p>Henrik</p></td>
<td style="text-align: left;"><p>Från och med index 0 till 6.<br />
Tecken 6 är ej med!</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>txt.substring(7);</p></td>
<td style="text-align: left;"><p>Bygren</p></td>
<td style="text-align: left;"><p>Från och med tecken 7 och resterande tecken.</p></td>
</tr>
</tbody>
</table>

Fler metoder hittar du i [<u>Javas dokumentation</u>](https://docs.oracle.com/javase/8/docs/api/java/lang/String.html).

#### Exempel 4.1

Detta exempel visar hur metoderna i tabellen ovan fungerar. Det bästa sättet att lära sig är att testa programmet och byta ut olika värden på variabeln *txt* för att se vad som händer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> StringTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>String txt = "Henrik Bygren";</p>
<p>System.<em><strong>out</strong></em>.println(txt.charAt(2));</p>
<p>System.<em><strong>out</strong></em>.println(txt.length());</p>
<p>String [] txtArray = txt.split(" ");</p>
<p>System.<em><strong>out</strong></em>.println(txtArray[0] + ", " + txtArray[1]);</p>
<p>System.<em><strong>out</strong></em>.println(txt.substring(0,6));</p>
<p>System.<em><strong>out</strong></em>.println(txt.substring(7));</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>
