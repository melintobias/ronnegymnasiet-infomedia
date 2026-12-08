**Detta projekt utgår från kunskaperna i spelprogrammering i moment 2 och OOP i moment 3.**

## Entity - en behållare för spelfigurer

### Uppgiften

Att skapa en klass ***Entity***. Denna klass skall ersätta klassen ***ImgContainer*** i det spel ni gjorde under moment 2 (Spelprogrammering 1). Med vissa små förändringar skall spelet därefter fungera som tidigare.

### Förberedelse

Börja med att kopiera projektet i moment 2 där spelet finns. Klistra in det med nytt namn. På så sätt får ni ett nytt projekt med det viktigaste innehållet. Ta bort onödiga filer som inte hör till spelet.

### Entity klassen

Klassen skall implementera gränssnittet ***Drawable*** eftersom den skall kunna renderas med en instans av ***GameScreen***.

#### Instansvariabler

|         |          |                         |
|:--------|:---------|:------------------------|
| **Typ** | **Namn** | **Funktion**            |
| Image   | img      | Bild på spelfigur       |
| double  | x        | Spelfigurens x-position |
| double  | y        | Spelfigurens y-position |

#### Konstruktor

Koden skall ni implementera själva.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> Entity(Image img, int x, int y) {</p>
<p>// Egen kod</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Metoder

- Åtkomstmetoder för x- och y-positionen.

- ***Nödvändig*** metod för att göra renderingen möjlig. Rendering av en bild sker med nedanstående kodrad.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><blockquote>
<p>g.drawImage(img, (<strong>int</strong>)x, (<strong>int</strong>)y, <strong>null</strong>);</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Spelet Game.java

Med ***Game.java*** syftar jag på spelet ni gjorde i moment 2.

Följande förändringar skall göras

- Ändra <span class="mark">**private** ImgContainer player; till **private** Entity player;</span>

- <span class="mark">loadImages-metoden</span>

<table style="width:92%;">
<colgroup>
<col style="width: 92%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public void</strong> loadImages(){</p>
<p>// Laddar in bild som ligger i katalogen resources</p>
<p>Image img = <strong>new</strong> ImageIcon(getClass().getResource(<strong>"/playerImg.png"</strong>)).getImage();</p>
<p>player = <strong>new</strong> Entity(img, 384, 284);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Vad skall jag kunna vid den muntliga redovisningen

Förklara med hjälp av koden ni skrivit

- Instansvariabler

- Konstruktor

- Nyckelordet ***this***

- Metoder

- Åtkomstmetoder och varför dessa är nödvändiga

- Vad innebär det att implementera ett gränssnitt

- Skillnad mellan klass och instans av en klass.

- Polymorfism

Samt naturligtvis hur koden samspelar i programmet.
