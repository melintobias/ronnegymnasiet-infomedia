**Fram till detta moment har all kod placerats i main-metoden. Vid utveckling av större program med upp mot tusen rader kod skulle detta vara ohållbart. Att skrolla fram och tillbaka för att hitta rätt kodavsnitt eller felsöka skulle bli outhärdligt. Det är här metoder kommer in i leken.**

# 1 Vad är metoder

Metoder

- delar upp programmet i mindre delar

- utför en bestämd uppgift

- kan ta emot data och returnera data

Man kan tänka sig metoder som svarta lådor. Lådorna kan anropas från huvudprogrammet. Ibland skickar man med värden till den svarta lådan, som den sedan kan bearbetas. Därefter kan lådan leverera tillbaka ett bearbetat värde till huvudprogrammet.

**Här är ett par exempel med black-box liknelsen.**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><ul>
<li><p>Lådan tar emot ett tal och levererar tillbaka kvadraten på talet<br />
<img src="../.img/06-metoder/metoder-1.png" /></p></li>
<li><p>Lådan tar emot två tal och levererar tillbaka det minsta talet.<br />
<img src="../.img/06-metoder/metoder-2.png" /></p></li>
<li><p>Lådan anropas och skriver då ut en meny på skärmen<br />
<img src="../.img/06-metoder/metoder-3.png" /></p></li>
</ul></td>
</tr>
</tbody>
</table>

# 

\
=

# 2 Hur skapas en metod

När man skapar en metod är det viktigt att metoden

- utför en bestämd sak, detta för att separera olika delar av programmet

- har ett namn som beskriver vad den gör

- har en kommentar som beskriver metoden

En metod i Java har grundstrukturen enligt nedan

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

Variablerna i parentesen kallas **parametrar** eller **argument.**

För att visa hur man skapar en metod tittar vi på ett exempel.

#### Exempel 2.1

Vi skall skapa en metod som kan kvadrera heltal. Denna metod skall ta emot ett heltal och sedan returnera ett annat heltal (kvadraten på det inskickade heltalet).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>static</strong> <strong>int</strong> square(<strong>int</strong> number){</p>
<p><strong>int</strong> sqr = number * number;</p>
<p><strong>return</strong> sqr;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Förklaring till koden för metoden

- **public static**\
  Förklaringen till varför vi skriver detta kommer i nästa moment, men skall vara med.

- **int** före metodnamnet, square\
  talar om vilken typ av värde som metoden returnerar. I detta fall ett heltal, int.

- **square**\
  namnet på metoden.

- **int number**\
  talar om att metoden tar emot ett heltal av typen int och lagrar värdet i variabeln, **parametern**, *number*. parametern *number* kan användas i metodens kod.

- **return sqr**\
  Här returneras värdet på variablen *sqr*.

Metoden placeras lämpligen före main-metoden.

# 3 Anrop av metoder

Metoden square i exempel 2.1 tar emot en parameter och returnerar ett heltal. Därför måste man deklarera en variabel som tar emot det returnerade värdet.

Ett anrop av metoden kan se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>int</strong> number = 5;</p>
<p><strong>int</strong> sqr = <em>square</em>(number);</p></td>
</tr>
</tbody>
</table>

![](../.img/06-metoder/metoder-4.png)

Efter anropet kommer variabeln *sqr* innehålla talet 25 (5<sup>2</sup> = 25).

#### Exempel 3.1

Fullständigt program med metod och metodanrop.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> SquareTest {</p>
<p>/**</p>
<p>* Metoden beräknar kvadraten på ett heltal</p>
<p>*/</p>
<p><strong>public</strong> <strong>static</strong> <strong>int</strong> square(<strong>int</strong> number){</p>
<p><strong>int</strong> square = number * number;</p>
<p><strong>return</strong> square;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner <u>input</u> = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println("Mata in ett heltal");</p>
<p><strong>int</strong> number = input.nextInt();</p>
<p><strong>int</strong> sqr = <em>square</em>(number);</p>
<p>System.<em><strong>out</strong></em>.println(number + "² = " + sqr);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 4 Metoder utan returtyp

|  |
|----|
| Om en metod inte skall returnera något värde kan man inte ange någon returtyp i metodhuvudet. istället använder man nyckelordet **void**. |

Exempel på metoder som inte returnerar något värde, är metoder som enbart sköter olika typer av utskrifter till skärmen.

En metod som endast skriver ut en meny varken returnerar något värde eller tar emot parametrar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>static</strong> <strong>void</strong> printMenu(){</p>
<p>System.<em><strong>out</strong></em>.println("[1] Skriv in ett tal");</p>
<p>System.<em><strong>out</strong></em>.println("[2] Summera");</p>
<p>System.<em><strong>out</strong></em>.println("[3] Beräkna medel");</p>
<p>System.<em><strong>out</strong></em>.println("[4] avsluta");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Exempel 4.1 

Metoden nedan skriver ut ett antal stjärnor på en rad. Antalet bestäms av parametern *nrOfStars*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>static</strong> <strong>void</strong> printStars(<strong>int</strong> nrOfStars){</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; nrOfStars; i++){</p>
<p>System.<em><strong>out</strong></em>.print('*');</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Anropet

|                  |
|:-----------------|
| *printStars*(6); |

från main-metoden ger utskriften

|              |
|--------------|
| \*\*\*\*\*\* |

## 

\
-

# 5 Metoder som anropar metoder

Självklart kan metoder anropa andra metoder i ett program. Vår main-metod är inte unik på det sättet.

Ibland kan det vara en fördel att dela upp ett problem i delproblem. I nästa exempel där vi skall skriva ut en rektangel, skall ett antal rader med ett visst antal ’\*’-tecken på varje rad skrivas ut.

Vi kan då börja med att skapa en metod, se *printStars* exempel 4.1, som skriver ut ett antal ‘\*’-tecen på en rad. Sedan i metoden för retangelutskriften, *printRectangle*, behöver vi bara anropa den metoden för varje ny rad som skall skrivas ut.

#### Exempel 5.1

Detta exemplet skall skriva ut en rektangel med stjärnor. Eftersom vi har metoden *printStars* ([<u>exempel 4.1</u>](#7bcn5rs9yfnt)), skapar jag en ny metod som anropar *printStars* för varje rad som skall skrivas ut.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> RectangleTest {</p>
<p>/** Skriver ut en rad med stjärnor */</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> printStars(<strong>int</strong> nrOfStars){</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; nrOfStars; i++){</p>
<p>System.<em><strong>out</strong></em>.print('*');</p>
<p>}</p>
<p>}</p>
<p>/** Skriver ut en rektangel med stjärnor */</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> printRectangle(<strong>int</strong> width, <strong>int</strong> height){</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; height; i++){</p>
<p><em>printStars</em>(width);</p>
<p>System.<em><strong>out</strong></em>.println(); // Radbrytning för ny rad.</p>
<p>}</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println("Ange höjd och bredd på en rektangel du</p>
<p>vill rita: ");</p>
<p><strong>int</strong> height = input.nextInt();</p>
<p><strong>int</strong> width = input.nextInt();</p>
<p><em>printRectangle</em>(width, height);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Efter en körning av programmet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>Ange höjd och bredd på en rektangel du vill rita:</p>
<p>3 5</p>
<p>*****</p>
<p>*****</p>
<p>*****</p></td>
</tr>
</tbody>
</table>

# 6 Variablers livslängd och synlighet, scope

|  |
|----|
| Variabler existerar bara inom sitt **scope**. I Java innebär detta att variablerna endast existerar inom ett block av kod. Dessa block avgränsas med { och }. Variabler existerar även i underblock. En metod är ett eget scope. Därför kan vi deklarera variabler med samma namn på två olika ställen i koden. |

Om vi tittar på exempel 3.1 ser vi att variabeln *number* deklareras på två olika ställen. Dels i main och dels som parameter till vår metod. Detta går bra eftersom variablerna tillhör olika scope.

**Exempel på variablers synlighet**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> Scope { // Scope 0</p>
<p>static <strong>int</strong> var_0; // Synlig överallt, även i metoder</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {// Scope 1</p>
<p><strong>int</strong> var_1; // Synlig i hela main d.v.s. scope 1, 2, 3A, 3 B. Inte Synlig i metoder</p>
<p>{// Scope 2</p>
<p><strong>int</strong> var_2; // Synlig i scope 2, 3A, 3 B</p>
<p>{// Scope 3A</p>
<p><strong>int</strong> var_3a; // Synlig i endast 3A</p>
<p>}//--- END 3A ---</p>
<p>{// Scope 3B</p>
<p><strong>int</strong> var_3b; // Synlig i endast 3A</p>
<p>}//--- END 3B ---</p>
<p>}//--- END 2 ---</p>
<p>}//--- END 1 ---</p>
<p>}//--- END 0 ---</p></td>
</tr>
</tbody>
</table>

## 5.1 Klassvariabler

I exemplet med variablers synlighet ovan, deklareras variabeln **var_0** med **static**. Detta måste man göra med variabler som inte ligger i någon metod. Dessa variabler kallas klassvariabler. Vi kommer att förklara varför vi använder *static* i nästa moment. Klassvariabler är synliga i hela klassen, även i metoder.

# 6 Array som parameter till metoder

|  |
|----|
| Eftersom en array kan uppta ett stort minnesutrymme. Därför skickas endast adressen till minnet där arrayen ligger. Det man skickar som värde till metoden kallas för en **referens**. Det innebär att, ändrar man arrayen inuti metoden så ändrar man även arrayen i main. Detta eftersom det är **samma array**. |

Nästa exempel förklara skillnaden mellan att skicka en array som parameter och en vanlig variabel

#### Exempel 6.1

Programmet består av två metoder. Bägge metoderna skall försöka byta värde på parametern till metoden. I fallet med array skall innehåll på position 2 bytas.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> ArrayReference {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> changeValue(<strong>int</strong> tal){</p>
<p>tal = 100;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> changeArrayValue(<strong>int</strong>[] array){</p>
<p>array[2] = 100;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong> tal = 5;</p>
<p><strong>int</strong>[] talArray = {1,2,3,4,5};</p>
<p>System.<em><strong>out</strong></em>.println("Före anrop är tal = " + tal);</p>
<p>System.<em><strong>out</strong></em>.println("Före anrop är talArray[2] = " +</p>
<p>talArray[2]);</p>
<p><em>changeValue</em>(tal);</p>
<p><em>changeArrayValue</em>(talArray);</p>
<p>System.<em><strong>out</strong></em>.println("\nEfter anrop är tal = " + tal);</p>
<p>System.<em><strong>out</strong></em>.println("Efter anrop är talArray[2] = " +</p>
<p>talArray[2]);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Utskrift efter körning.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Före anrop är tal = <mark>5</mark></p>
<p>Före anrop är talArray[2] = <strong><mark>3</mark></strong></p>
<p>Efter anrop är tal = <mark>5</mark> // Behåller sitt värde</p>
<p>Efter anrop är talArray[2] = <strong><mark>100</mark></strong> // Nytt värde från metoden</p></td>
</tr>
</tbody>
</table>

Här syns det att variabeln *tal* som deklareras i *main* inte är samma variabel som används som parameter till metoden *changeValue*. Trots att dessa har samma namn. I utskriften ser vi att *tal* behåller sitt värde. När *changeValue* anropas, är det **värdet** i variabeln *tal* som skickas till metodens parameter.

När vi anropar *changeArrayValue* så skickas inga värden, endast en **referens** till arrayen. Detta innebär att när vi ändrar *array* i metoden så ändras även *talArray* i main.

#### Exempel 6.2

I detta exempel skall vi beräkna medelvärdet för de tal flyttal som ligger i en array. För att beräkna medelvärdet gör man följande

1.  Beräknar summan av alla tal i arrayen

2.  Delar summan av talen med antalet tal i arrayen

Här kan vi dela upp problemet i två delar. En metod summerar alla tal i arrayen som sedan metoden som beräknar medelvärdet använder.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> AverageTest {</p>
<p>/** Summerar innehållet i en array */</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> sum(<strong>double</strong>[] array){</p>
<p><strong>double</strong> sum = 0;</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; array.length; i++){</p>
<p>sum += array[i];</p>
<p>}</p>
<p><strong>return</strong> sum;</p>
<p>}</p>
<p>/** Beräknar medelvärdet av en arrays innehåll */</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> average(<strong>double</strong>[] array){</p>
<p><strong>double</strong> average = <em>sum</em>(array)/array.length;</p>
<p><strong>return</strong> average;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>double</strong>[] talArray = {1.3, 4,55, 6.9, 3.4};</p>
<p>System.<em><strong>out</strong></em>.println("Medel = " + <em>average</em>(talArray));</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Självklart hade man kunnat lösa problemet med en enda metod.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>static</strong> <strong>double</strong> average(<strong>double</strong>[] array){</p>
<p><strong>double</strong> sum = 0;</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; array.length; i++){</p>
<p>sum += array[i];</p>
<p>}</p>
<p><strong>return</strong> <em>sum</em>(array)/array.length;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Nästa exempel skickas en array som referens till en metod utan att veta hur många positioner som används av arrayen.

Vi tittar på detta med två olika metoder.

Exempel 6.3

Om vi vill läsa in ett okänt antal värden kan vi deklarera en array med många positioner. Därefter skapar vi en heltalsvariabel *length* som vi ökar med 1 varje gång ett nytt värde placeras i arrayen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>double</strong>[] talArray = <strong>new</strong> <strong>double</strong>[100];</p>
<p><strong>int</strong> length = 0;</p></td>
</tr>
</tbody>
</table>

Vi utgår från programmet i exempel 5.2.1.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> AverageTest {</p>
<p>/** Beräknar medelvärdet av en arrays innehåll */</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> average(<strong>double</strong>[] array, <strong>int</strong> length){</p>
<p><strong>double</strong> sum = 0;</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; length; i++){</p>
<p>sum += array[i];</p>
<p>}</p>
<p><strong>return</strong> sum/length;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>double</strong>[] talArray = <strong>new</strong> <strong>double</strong>[100];</p>
<p><strong>int</strong> length = 0;</p>
<p><strong>double</strong> value;</p>
<p>System.<em><strong>out</strong></em>.println("Mata in ett antal tal som medelvärde</p>
<p>skall beräknas på. Avsluta med -1");</p>
<p><strong>do</strong>{</p>
<p>value = input.nextDouble();</p>
<p><strong>if</strong>(value &gt;= 0){</p>
<p>talArray[length] = value;</p>
<p>length++;</p>
<p>}</p>
<p>}<strong>while</strong>(value &gt;= 0);</p>
<p>System.<em><strong>out</strong></em>.println("Medel = " + <em>average</em>(talArray, length));</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

En alternativ lösning, dock sämre. Är att göra variabeln *lenght* global och giltig överallt i klassen. För att göra detta placerar vi *length* utanför alla metoder med tillägget ***static*** längst upp under klassdeklarationen. Vi har skapat en klassmedlem.

Nu behöver vi inte ha *length* som parameter till metoden *average* då den nu är synlig i hela klassen..

Nedan visas en förkortad version av vårt exempel för att visa förändringarna

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> AverageTest {</p>
<p>/** Deklaration av vår klassvariabel, giltig i hela klassen */</p>
<p><mark><strong>int</strong> <strong>static</strong> length = 0;</mark></p>
<p>/** Beräknar medelvärdet av en arrays innehåll */</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> average(<mark><strong>double</strong>[] array</mark>){</p>
<p><strong>double</strong> sum = 0;</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; array.length; i++){</p>
<p>sum += array[i];</p>
<p>}</p>
<p><strong>return</strong> sum/length;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>// Bortagen kod</p>
<p>System.<em><strong>out</strong></em>.println("Medel = " + <mark><em>average</em>(talArray)</mark>);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 7 Kommentera och dokumentera

Om man kommenterar metoder och klasser korrekt enligt JavaDoc-standarden, så kan Eclipse (Java) skapa en dokumentation över klasser och metoder. Korrekta kommentarer ger även standardiserad dokumentation.

Till vår hjälp har vi ett antal JavaDoc-taggar.

|  |  |
|:--:|:--:|
| **Taggar** | **Beskrivning** |
| @author | Namnet på utvecklaren. |
| @param | För att beskriva en parameter till en funktion. |
| @return | Beskrivning vad metoden returnerar |
| @see | Anger en koppling till en annan metod eller klass. Om en metod använder en annan metod skall den nämnas här. |
| @since | När klassen skapades |
| @version | Version av koden. Uppdateras då ändringar görs. |

En kommentar skall följa följande form för en klassdeklaration

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>/**</p>
<p>* En beskrivning av klasssen</p>
<p>*</p>
<p>* <strong>@author</strong> Ditt namn</p>
<p>* <strong>@since</strong> Datum när klassen skapades</p>
<p>* <strong>@version</strong> Versionsnummer eller datum</p>
<p>*/</p></td>
</tr>
</tbody>
</table>

För en metod kan det se ut som nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>/**</p>
<p>* Metoden beräknar kvadraten på ett heltal</p>
<p>* <strong>@param</strong> number talet som skall kvadreras</p>
<p>* <strong>@return</strong> kvadraten på tal</p>
<p>*/</p></td>
</tr>
</tbody>
</table>

#### Exempel 6.1

Här visas ett fullständigt exempel med kommentarer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>/**</p>
<p>* Klassen testar metod för medelvärdesberäkning</p>
<p>*</p>
<p>* @author Henrik Bygren</p>
<p>* @since 2016-04-01</p>
<p>* @version 1.0</p>
<p>*/</p>
<p><strong>public</strong> <strong>class</strong> AverageTest {</p>
<p>/**</p>
<p>* Summerar innehållet i en array</p>
<p>*</p>
<p>* <strong>@param</strong> array Arrayen som skall summeras</p>
<p>* <strong>@param</strong> length Antal värden som används i arrayen</p>
<p>* <strong>@return</strong> summan av alla värden i arrayen</p>
<p>*/</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> sum(<strong>double</strong>[] array, <strong>int</strong> length){</p>
<p><strong>double</strong> sum = 0;</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; length; i++){</p>
<p>sum += array[i];</p>
<p>}</p>
<p><strong>return</strong> sum;</p>
<p>}</p>
<p>/**</p>
<p>* Beräknar medelvärdet av en arrays innehåll</p>
<p>*</p>
<p>* <strong>@param</strong> array Arrayen där medelvärdet skall beräknas</p>
<p>* <strong>@param</strong> length Antal värden som används i arrayen</p>
<p>* <strong>@return</strong> medelvärdet av alla värden i arrayen</p>
<p>* <strong>@see</strong> #sum(double[], int)</p>
<p>*/</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> average(<strong>double</strong>[] array, <strong>int</strong> length){</p>
<p><strong>double</strong> average = <em>sum</em>(array, length)/length;</p>
<p><strong>return</strong> average;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>// För kod se exempel 5.2.1</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

För att skapa en javadokumentation av klassen med dess metoder väljer man

**Project \> Generate Javadoc…**

Följ anvisningarna och spara.

Resultatet blir en webbsida där klassen är dokumenterad efter kommentarerna.

|                                       |
|---------------------------------------|
| ![](../.img/06-metoder/metoder-5.png) |
