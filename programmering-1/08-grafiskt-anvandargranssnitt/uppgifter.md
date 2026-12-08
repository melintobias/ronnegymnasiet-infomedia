# Teoriuppgifter

1.  Vad betyder GUI?

2.  Vad innebär händelsestyrd programmering?

3.  Vad heter fönster-klassen i Swing.

4.  Vilken metoder använder man för att ändra en komponents text?

5.  Vilken metoder använder man för att hämta en komponents text?

6.  Hur omvandlar man text, String, till ett tal av datatypen double?

# Praktiska uppgifter

### Uppgift 1

Gör ett program som summerar två tal. Ditt GUI skall se ut som bilden visar.

![](../.img/08-grafiskt-anvandargranssnitt/uppgifter-1.png)

### Uppgift 2

Gör om [<u>uppgift 3</u>](https://docs.google.com/document/d/1Eo69xd-Aa2bDlYFMf5czhEMI4nu8ZrDjn-8kTBzrlwg/edit?usp=sharing) i momentet om metoder (M6) så att du får ett program med ett grafiskt användargränssnitt.

### ↑Uppgift 3

Utgå från exempel 3.1 med miniräknaren.

**OBS!** Denna uppgift är tidskrävande, men ger goda kunskaper i att programmera grafiska gränssnitt på avancerad nivå. Gör endast denna uppgift om du har tid över.

![](../.img/08-grafiskt-anvandargranssnitt/uppgifter-2.png)

Gör följande

- Minska storleken för knappen “0”.

- Lägg till en knapp för roten ur, √.

- Lägg till en knapp för att kvadrera, x².

- Skapa händelselyssnare till knapparna som beräknar och visar resultatet på skärmen

### ↑Uppgift 4

När vi gjorde miniräknaren påtalade jag att lösningen för att lägga till siffror på displayen kunde förbättras. Koden i händelselyssnarna för sifferknapparna 0 till 9 är i stort sett identiskt. Ni skall därför skapa en metod som sköter detta. Metoden skall ta emot en siffra och sedan skriva ut den på displayen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> digitToDisplay(<strong>int</strong> digit){</p>
<p>// Egen kod här!</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I sifferknapparnas händelselyssnare skall nu enbart anropa den nya metoden.

Exempel för knapp 7.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>buttonPanel.getB_7().addActionListener(<strong>new</strong> ActionListener() {</p>
<p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>digitToDisplay(7);</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>

### Uppgift 5

Gör ett program där man kan mata in personer med tillhörande information. När man trycker på knappen “Lägg till” skall informationen presenteras i en **JTextArea**. För att lägga till text i en **JTextArea** kan man använda metoden **append(String text)**.

![](../.img/08-grafiskt-anvandargranssnitt/uppgifter-3.png)

### ↗Uppgift 6

Denna uppgift bygger vidare på uppgift 4 i detta moment och samma uppgift i momentet “Klasser och Objekt”. Där skapade vi en klass Person enligt klassdiagrammet nedan.

![](../.img/08-grafiskt-anvandargranssnitt/uppgifter-4.png)

Kopiera in klassen Person till projektet i uppgift 4 i detta moment.

Skapa en array med plats för 100 objekt av klassen Person.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>private</strong> Person[] personArray = <strong>new</strong> Person[100];</p>
<p><strong>private</strong> <strong>int</strong> lastPos = 0;</p></td>
</tr>
</tbody>
</table>

När man klickar på knappen “Lägg till” skall ett nytt objekt av klassen Person skapas och läggas in i vår array på en ny position. **lastPos** håller reda på positionen för objekten i vår array.

Deklarationerna placeras före main-metoden.

Ingen synlig förändring sker av programmet, men vi kommer fortsätta med uppgiften i nästa avsnitt.
