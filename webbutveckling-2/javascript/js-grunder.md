**Momentet börjar med repetition av JavaScript från Webbutveckling 1 kursen. Om du behöver repetera mer Javascript finns det i [<u>planeringen för Webbutveckling 1</u>](https://docs.google.com/document/d/e/2PACX-1vRLJW7HpWTz_s5udj12GiLSgeEBowSaVVRnwsAGxxpaQylvYAtn6U5AnHQ5OowWJ50SsCoYmjGJc1Uo/pub).**

Detta ska vi behärska utöver det vi lärt oss i webbutveckling 1

- skapa dokumentobjekt med JavaScript

- anonyma funktioner

- arrow-funktioner

- loopa med for-of, forEach och map

# Dokument Objekt Modellen

## Filmer til avsnittet

![](../img/javascript/js-grunder-1.png) [DOM och JavaScript Grunder, Teori\
![](../img/javascript/js-grunder-1.png)](https://youtu.be/4nuiKkSSUn4) [DOM och JavaScript Grunder, Teori + exempel 1\
![](../img/javascript/js-grunder-1.png)](https://youtu.be/8c-hbmegwSw) [DOM och JavaScript grunder 3, exempel 2](https://youtu.be/_dKXdbX5xHM)

![](../img/javascript/js-grunder-1.png) [DOM och JavaScript grunder 4, exempel 3](https://youtu.be/Wwjssi5-3rA)

![](../img/javascript/js-grunder-1.png) [DOM och JavaScript grunder 5, exempel 4](https://youtu.be/btifa98wKoQ)

![](../img/javascript/js-grunder-1.png) [DOM och JavaScript grunder 6, exempel 5](https://youtu.be/-CJXgfZgN0k)

![](../img/javascript/js-grunder-1.png) [DOM och JavaScript grunder 7, exempel 6](https://youtu.be/pL8FTzOWpfU)

## DOM i praktiken

Ett html-dokument är uppbyggt av ett antal så kallade dokumentobjekt. Objekten kan beskrivas med en trädstruktur.

![](../img/javascript/js-grunder-2.png)

Förenklad html-kod som DOM-trädet ovan beskriver.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;title&gt;&lt;/title&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;&lt;/h1&gt;</strong></p>
<p><strong>&lt;table&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;&lt;/td&gt;&lt;td&gt;&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;&lt;/td&gt;&lt;td&gt;&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/table&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

# 

# Programmera i JavaScript

## Variabler

#### let

Variabler i JavaScript deklareras med nyckelordet ***let***. Det går att deklarera variabler utan nyckelordet let, men då blir dessa variabler globala. Detta bör undvikas!

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>let x = 5;</strong></p>
<p><strong>y = 3; // Bör undvikas!</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

|  |
|----|
| *Tidigare användes enbart **var** för att deklarera variabler. Nyckelordet skapade många problem och fel. **let** har andra [<u>egenskaper</u>](https://www.w3schools.com/js/js_let.asp) och fungerar mer naturligt.*![](../img/javascript/js-grunder-3.png) |

#### const

Om variabelns värde inte kommer ändras efter tilldelning bör man använda nyckelordet ***const*** i stället för ***let,*** vilket är vanligt i JavaScript.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>const x = 5;</strong></p>
<p><strong>x = 3; // Fungerar inte, då variabelns värde inte får ändras.</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Villkor, operatorer och loopar

Villkor, operatorer och loopar fungerar på samma sätt som i php och java.

**if-satsen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>if(x == 5){</strong></p>
<p><strong>alert("x == " + x);</strong></p>
<p><strong>}else{</strong></p>
<p><strong>alert("x != " + x);</strong></p>
<p><strong>}</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

**for-loopen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>for(let i = 0; i &lt; 5; i++){</strong></p>
<p><strong>alert("i == " + i);</strong></p>
<p><strong>}</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

**\
while-loopen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>let i = 0;</strong></p>
<p><strong>while(i &lt; 5){</strong></p>
<p><strong>alert("i == " + i);</strong></p>
<p><strong>i++</strong></p>
<p><strong>}</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

### Jämförelse operatorerna == eller ===

Om du använder === testar du även att båda sidor är av samma datatyp. 0 === ”0” är inte sant, men 0 == ”0” är sant.

## Utskrifter med JavaScript

Utskrifter kan ske på en mängd olika sätt i JavaScript. Här går jag igenom några metoder.

### I konsolen

Används ofta för att testa utan att webbsidan påverkas. För att se resultatet måste man i Chromium och Firefox högerklicka och välja Inspektera. Därefter välj Console.\
![](../img/javascript/js-grunder-4.png)

<table style="width:49%;">
<colgroup>
<col style="width: 49%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>&lt;script&gt;</strong></p>
<p><strong>let</strong> sum = 4 + 3;</p>
<p><strong>console.log("Summan = "</strong> + sum<strong>);</strong></p>
<p><strong>&lt;/script&gt;</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

### Direkt i koden

Om utskrift sker direkt i koden kan det se ut som följande.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>&lt;script&gt;</strong></p>
<p><strong>document.write("&lt;p&gt;Hello World!&lt;/p&gt;");</strong></p>
<p><strong>&lt;/script&gt;</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Utskriften sker där script-elementet är placerad.

### Meddelandefönster

Här öppnas ett separat fönster som man sedan får ”klicka ner”.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>alert("Meddelandefönster");</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

### Inuti ett element (läsa in och modifiera dokumentobjekt)

Detta bygger på att man först läser in ett specifikt html-element (dokumentobjekt).

#### Med unik ID, document.getElementById

Man kan skriva in eller över text i ett html-element med ett unikt id.

#### Exempel 🛠️

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;body&gt;</p>
<p>&lt;<strong>h1</strong>&gt;innerHTML&lt;/<strong>h1</strong>&gt;</p>
<p>&lt;<strong>p id="txtOne"</strong>&gt;Lite text ...&lt;/<strong>p</strong>&gt;</p>
<p>&lt;<strong>script</strong>&gt;</p>
<p><strong>let <em>element </em></strong>= <em><strong>document</strong></em>.getElementById(<strong>"txtOne"</strong>);</p>
<p><em><strong>element</strong></em>.<strong>innerHTML</strong> = <strong>"JavaScript skriver ut!"</strong>;</p>
<p>&lt;/<strong>script</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Att jag placerat scripten sist i koden och inte i headern eller separat fil beror på att elementet **\<p id=*"txtOne"*\>** först måste läsas in i webbläsaren innan koden körs. Detta problem kommer vi lösa senare då vi placerar all JavaScript-kod i separata filer

##### innerHTML 

Denna egenskap tillåter även att man skriver in html-element. Det finns andra varianter som endast tillåter text. Oftast är dessa att föredra.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;<strong>script</strong>&gt;</p>
<p><strong>let <em>element </em></strong>= <em><strong>document</strong></em>.getElementById(<strong>"txtOne"</strong>);</p>
<blockquote>
<p><em><strong>element</strong></em>.<strong>innerText</strong> = <strong>"JavaScript skriver ut!"</strong>; <em>// Version 1</em></p>
<p><em><strong>element</strong></em>.<strong>textContent</strong> = <strong>"JavaScript skriver ut!"</strong>; <em>// Version 2</em></p>
</blockquote>
<p>&lt;/<strong>script</strong>&gt;</p></td>
</tr>
</tbody>
</table>

#### \
För element av viss typ (tag name), document.getElementsByTagName

Lägg märke till plural s:et i metoden.

Eftersom en tagg inte behöver förekomma ensam på sidan så lagras elementen alltid som en array. Även om det bara förekommer ett element av den valda taggen.

.

#### Exempel 🛠️

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;<strong>body</strong>&gt;</p>
<p>&lt;<strong>h1</strong>&gt;innerHTML&lt;/<strong>h1</strong>&gt;</p>
<p>&lt;<strong>p</strong>&gt;Lite text 1&lt;/<strong>p</strong>&gt;</p>
<p>&lt;<strong>p</strong>&gt;Lite text 2&lt;/<strong>p</strong>&gt;</p>
<p>&lt;<strong>script</strong>&gt;</p>
<p><strong>let <em><mark>elementArray</mark> </em></strong>= <em><strong>document</strong></em>.getElementsByTagName(<strong>"p"</strong>);</p>
<p><em><strong><mark>elementArray</mark></strong></em>[0].<strong>innerText</strong> = <strong>"Första p-elementet"</strong>;</p>
<p><em><strong><mark>elementArray</mark></strong></em>[1].<strong>innerText</strong> = <strong>"Andra p-elementet"</strong>;</p>
<p>&lt;/<strong>script</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p></td>
</tr>
</tbody>
</table>

#### Andra alternativ, document.getElement…

|  |  |
|:---|:---|
| document.getElementsByClassName('x') | returnerar en ***array*** med alla element med klassnamnet x |
| document.querySelector('x') | returnerar det första objektet som matchar x. Där x kan vara ett taggnamn, klassnamn, id eller annat attribut. |
| document.getElementsByTagName('x') | returnerar en ***array*** med alla element med av taggen x. Där x kan vara, h1,p, section, div mm. |

### Skapa nytt element

Det går att skapa helt nya html-element med JavaScript. Vi kommer titta på hur man lägger till ett nytt "barn-element" (child) till ett befintligt element (parent) i koden.

Jag utgår från en numrerad lista, ***ol***, med ett antal list-element, ***li***. Tanken är att vi skall lägga till ett li-element sist i vår numrerad lista. JavaScript-koden ligger efter body i html-filen.

#### Exempel 🛠️

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!DOCTYPE <strong>html</strong>&gt;</p>
<p>&lt;<strong>html lang="sv"</strong>&gt;</p>
<p>&lt;<strong>head</strong>&gt;</p>
<p>&lt;<strong>meta charset="UTF-8"</strong>&gt;</p>
<p>&lt;/<strong>head</strong>&gt;</p>
<p>&lt;<strong>body</strong>&gt;</p>
<p>&lt;<strong>main</strong>&gt;</p>
<p>&lt;<strong>h2</strong>&gt;Lägg till element&lt;/<strong>h2</strong>&gt;</p>
<p>&lt;<strong>ol id = "letterList"</strong>&gt;</p>
<p>&lt;<strong>li</strong>&gt;AAAA&lt;/<strong>li</strong>&gt;</p>
<p>&lt;<strong>li</strong>&gt;BBBB&lt;/<strong>li</strong>&gt;</p>
<p>&lt;<strong>li</strong>&gt;CCCC&lt;/<strong>li</strong>&gt;</p>
<p>&lt;<strong>li</strong>&gt;DDDD&lt;/<strong>li</strong>&gt;</p>
<p>&lt;<strong>li</strong>&gt;EEEE&lt;/<strong>li</strong>&gt;</p>
<p>&lt;/<strong>ol</strong>&gt;</p>
<p>&lt;/<strong>main</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p>
<p>&lt;<strong>script</strong>&gt;</p>
<p><strong>let <em>parent </em></strong>= <em><strong>document</strong></em>.querySelector(<strong>"ol"</strong>);</p>
<p><strong>let <em>newChild </em></strong>= <em><strong>document</strong></em>.createElement(<strong>"li"</strong>);</p>
<p><strong>let</strong> <strong>content</strong> = <em><strong>document</strong></em>.createTextNode(<strong>"FFFF Nytt!"</strong>); <em>// För att skapa text till LI</em></p>
<p><em><strong>newChild</strong></em>.appendChild(<strong>content</strong>); <em>// Lägger till texten ovan.</em></p>
<p><em><strong>parent</strong></em>.appendChild(<em><strong>newChild</strong></em>);</p>
<p>&lt;/<strong>script</strong>&gt;</p>
<p>&lt;/<strong>html</strong>&gt;</p></td>
</tr>
</tbody>
</table>

Här använder jag ***document***.querySelector(**"ol"**). Detta är en metod som hämtar första förekomsten av ett visst element. På så sätt slipper jag använda ett ID eller alternativ läsa in ol som element i en array på position 0.

Här är "ol" ***parent*** till "li". Man säger hatt "li" är ***child*** till "ol". På samma sätt blir ***content*** ett child-element till "li".

Senare i momentet (längre ner) kommer vi fördjupa oss i hur man skapar dokumentobjekt. Detta kan upplevas som lite "knöligt" i JavaScript. Det är något som många frontendramverk förenklat hur man skapar dokumentobjekt.

## Förändra stilmallen för ett element

Det går att förändra stilmallen för olika html-element med hjälp av JavaScript.

### Exempel **🛠️\**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;style&lt;/h1&gt;</strong></p>
<p><strong>&lt;p id=<em>"texOne"</em>&gt;<u>Lite</u> text 1&lt;/p&gt;</strong></p>
<p><strong>&lt;script&gt;</strong></p>
</blockquote>
<p><strong>document.getElementById("texOne").style.color = "Red";</strong></p>
<p><strong>document.getElementById("texOne").style.background = "Green";</strong></p>
<p><strong>document.getElementById("texOne").style.fontFamily = "Arial";<br />
</strong></p>
<p><strong>document.getElementsByTagName("h1")[0].style.fontSize = "small" ;</strong></p>
<blockquote>
<p><strong>&lt;/script&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Om man i stilmallen skriver font-family blir detta oftast fontFamily i JavaScript.

En enklare variant är att referera till elementet med en variabel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;style&lt;/h1&gt;</strong></p>
<p><strong>&lt;p id=<em>"texOne"</em>&gt;<u>Lite</u> text 1&lt;/p&gt;</strong></p>
<p><strong>&lt;script&gt;</strong></p>
<p><strong>let <mark>element</mark> = getElementById("texOne");</strong></p>
</blockquote>
<p><strong><mark>element</mark>.style.color = "Red";</strong></p>
<p><strong><mark>element</mark>.style.background = "Green";</strong></p>
<p><strong><mark>element</mark>.style.fontFamily = "Arial";<br />
</strong></p>
<p><strong>document.getElementsByTagName("h1")[0].style.fontSize = "small" ;</strong></p>
<blockquote>
<p><strong>&lt;/script&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

## 

## Array och Repetitionssatser

### Array

I JavaScript fungerar detta på liknande sätt som i php.

Deklarationen av en array kan göras på olika sätt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>const arrayOne = new Array(); // Skapar tom array</strong></p>
<p><strong>const arrayTwo = []; // Skapar tom array</strong></p>
<p><strong>const arrayThree = [1,2,3,4]; // Skapar och initierar en array med tal</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Lägga till värden (sist) i en array.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>arrayOne.push(1);</strong></p>
<p><strong>arrayOne.push(2);</strong></p>
<p><strong>arrayOne.push(3);</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Utskrift av innehållet på en viss position i array:en.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>document.write(arrayOne[2]);</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

### Loopar med array

Metoden "**document.getElementsByTagName**" returnerar ***alltid*** en array av html-element. Detta är naturligt då ett visst element kan förekomma flera gånger på samma sida. Även om det i vissa fall endast finns ett element av en viss typ så returneras en array. Elementet ligger då naturligtvis på position 0 och arrayen får längden (length) 1.

### for - loopen

#### Exempel 🛠️

Exempel med for-loop

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;script&gt;</strong></p>
<p>const arrayOne = ["hello", "-","world","!"];</p>
<p>for(let i = 0; i&lt;arrayOne.length; i++){</p>
<p>document.write(arrayOne[i]);</p>
<p>}</p>
<p><strong>&lt;/script&gt;</strong></p></td>
</tr>
</tbody>
</table>

### for-of loopen

För er som gillar att använda foreach-alternativet så finns det även något liknande i JavaScript.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;script&gt;</strong></p>
<p>const arrayOne = ["hello", "-","world","!"];</p>
<p><strong>for(const item of arrayOne){</strong></p>
<p><strong>console.log(item);</strong></p>
<p><strong>}</strong></p>
<p><strong>&lt;/script&gt;</strong></p></td>
</tr>
</tbody>
</table>

#### Exempel 🛠️

Exempel med for-loop och ***document.getElementsByTagName***. JS-koden byter endast textfärgen på alla p-element på sidan.

#### 

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;<strong>body</strong>&gt;</p>
<p>&lt;<strong>h1</strong>&gt;innerHTML&lt;/<strong>h1</strong>&gt;</p>
<p>&lt;<strong>p</strong>&gt;Lite text 1&lt;/<strong>p</strong>&gt;</p>
<p>&lt;<strong>p</strong>&gt;Lite text 2&lt;/<strong>p</strong>&gt;</p>
<p>&lt;<strong>p</strong>&gt;Lite text 3&lt;/<strong>p</strong>&gt;</p>
<p>&lt;<strong>script</strong>&gt;</p>
<p><strong>const <em><mark>elementArray</mark> </em></strong>= <em><strong>document</strong></em>.getElementsByTagName(<strong>"p"</strong>);</p>
<blockquote>
<p><strong>for(const element of <em><mark>elementArray</mark></em>){</strong></p>
<p><strong><em><mark>element</mark></em>.style.color = "Red";</strong></p>
</blockquote>
<p><strong>}</strong></p>
<p>&lt;/<strong>script</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p></td>
</tr>
</tbody>
</table>

### Repetitionssatser med forEach och map

I JavaScripts klass Array finns det en komprimerad version av for-loopen, ***forEach***. Metoden ***map*** i klassen Array loopar även den igenom en array men med skillnaden att den skapar en ny array. Gemensamt för bägge är att varje element skickas som parameter till en bestämd funktion.

Map används mycket i ramverk/bibliotek som React.

### Exempel forEach och map tillsammans **🛠️**

Bägge metoderna tar som parameter en funktion som körs för varje position i arrayen. Skillnaden är att funktionen kopplad till map måste returnera då en ny array skapas.

Exemplet nedan visar hur vi bygger upp en ul-lista med olika namn som ligger i en array.

**test.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;Funktioner i JS&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p><em>&lt;!-- "ul" där vi med JS lägger till 5 namn placerade i "li" --&gt;</em></p>
<p>&lt;ul&gt;&lt;/ul&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const nameArr = ['Henrik', 'Eva', 'Jan', 'Lisa', 'René'];</p>
<p><em>// ------------ MAP ------------</em></p>
<p>const liArr = nameArr.map(name =&gt; {</p>
<p>let li = document.createElement('li');</p>
<p>li.textContent= name;</p>
<p>return li;</p>
<p>})</p>
<p>const ulFragment = document.createDocumentFragment();</p>
<p><em>// ------------ FOR-EACH ------------</em></p>
<p>liArr.forEach(li =&gt; ulFragment.appendChild(li));</p>
<p>const ul = document.querySelector('ul');</p>
<p>ul.appendChild(ulFragment);</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Samma exempel som ovan men med **for - of**.

**test.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;Funktioner i JS&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;!-- "ul" där vi med JS lägger till 5 namn placerade i "li" --&gt;</p>
<p>&lt;ul&gt;&lt;/ul&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const nameArr = ['Henrik', 'Eva', 'Jan', 'Lisa', 'René'];</p>
<p>const ulFragment = document.createDocumentFragment();</p>
<p>const ul = document.querySelector('ul');</p>
<p>// ------------ for-of ------------</p>
<p>for (const name of nameArr) {</p>
<p>const li = document.createElement('li');</p>
<p>li.textContent = name;</p>
<p>ulFragment.appendChild(li);</p>
<p>}</p>
<p>ul.appendChild(ulFragment);</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

## Funktioner

Vi tittar på funktioner i JavaScript för att kunna dra nytta av detta när vi går in på händelsehantering.

En funktion består av kodavsnitt som exekveras när ett anrop av funktionen sker. Om man vill att funktionen ska returnera ett värde så använder man nyckelordet "return".

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>&lt;script&gt;</strong></p>
<p><strong>function myFunction(){</strong></p>
<p><strong>kod…</strong></p>
<p><strong>return ….; // Endast om funktionen skall returnera något.</strong></p>
<p><strong>}</strong></p>
<p><strong>&lt;/script&gt;</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Anrop av funktionen sker genom att ange funktionens namn.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>&lt;script&gt;</strong></p>
<p><strong>myFunction();</strong></p>
<p><strong>&lt;/script&gt;</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

### \
Exempel **🛠️**

Jag börjar med att skapa en funktion, ***sum(x, y)***, som returnerar summan av de två tal som skickas till funktionen. Funktionen skapas i en separat fil.

**calc.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>function</strong> <em>sum</em>(x, y){</p>
<p><strong>let</strong> sum = x + y;</p>
<p><strong>return</strong> sum;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Html-filen läser in ***calc.js*** i ***head***. I ***body*** så skriver vi in JavaScript direkt i koden. Koden anropar funktionen sum med talen 5 och 3. Resultatet tas emot av variabeln ***summa***. Därefter skrivs resultatet ut på webbsidan.

**index.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE <strong>html</strong>&gt;</p>
<p>&lt;<strong>html lang="sv"</strong>&gt;</p>
<p>&lt;<strong>head</strong>&gt;</p>
<p>&lt;<strong>meta charset="UTF-8"</strong>&gt;</p>
<p>&lt;<strong>title</strong>&gt;Kalk&lt;/<strong>title</strong>&gt;</p>
<p><mark>&lt;<strong>script src="calc.js"</strong>&gt;&lt;/<strong>script</strong>&gt;</mark> <em>&lt;!-- Läser in js-filen --&gt;</em></p>
<p>&lt;/<strong>head</strong>&gt;</p>
<p>&lt;<strong>body</strong>&gt;</p>
<p>&lt;<strong>h1</strong>&gt;Kalkylator&lt;/<strong>h1</strong>&gt;</p>
<p>&lt;<strong>script</strong>&gt;</p>
<p><strong>let <em>summa </em></strong>= <em><strong>sum</strong></em>(3,5);</p>
<p><em><strong>document</strong></em>.write(<strong>"&lt;p&gt; summan = "</strong> + <em><strong>summa</strong></em> + <strong>"&lt;/p&gt;"</strong>);</p>
<p>&lt;/<strong>script</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p>
<p>&lt;/<strong>html</strong>&gt;</p></td>
</tr>
</tbody>
</table>

## 

## Händelsehantering och inläsning av data

Alla dokumentobjekt (html-element) kan utlösa händelser som sedan startar ett JavaScript i form av ett funktionsanrop. Nedan beskrivs några vanliga händelser som kan utlösas. Fler finner man på [<u>http://www.w3schools.com/tags/ref_eventattributes.asp</u>](http://www.w3schools.com/tags/ref_eventattributes.asp).

|              |                                |
|--------------|--------------------------------|
| **Attribut** | **Händelse**                   |
| click        | Musklick                       |
| dblclick     | Dubbelklick med musen          |
| keydown      | En knapp trycks ned            |
| keyup        | En knapp släpps upp            |
| submit       | När ett formulär skall skickas |
| mouseover    | Muspekaren går över objektet   |
| mouseout     | Muspekaren lämnar objektet     |
| load         | Objektet har laddats           |

För att skapa en händelselyssnare ska följande steg implementeras.

- Skapa den funktion som skall anropas då händelsen utlöses.

- Registrera så att rätt element känner av en viss händelse och anropar funktionen som skapades ovan.

Problemet kommer bli att man inte kan registrera några händelser innan hela sidan är laddad. Om vi har javascripten i en separat fil så kommer den laddas före själva sidan med alla dokumentobjekt.

För att lösa detta kan man skapa en händelsehanterare som exekverar när sidan är laddad. I funktionen kopplad till load-händelsen placeras sedan övriga händelsehanterare. Nedan följer en mall för detta

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>function</strong> <em>init</em>(){</p>
<p><em>// Registrera övriga händelser här</em></p>
<p>Objektet.addEventListener(<strong>"händelse"</strong>, funktionens_namn);</p>
<p>}</p>
<p><em><strong>window</strong></em>.addEventListener(<strong>"load"</strong>,<em>init</em>); <em>// Placeras längst ner i JavaScript-filen</em></p>
</blockquote></td>
</tr>
</tbody>
</table>

En händelse registreras på följande sätt

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>Objektet.addEventListener<strong>("händelse", funktionens_namn);</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

### 

### Praktiska exempel med händelsehantering

#### Exempel 1 🛠️

Vi skapar i detta exempel en sida där rubriken reagerar på ett ”klick” och byter innehåll.

Först skapar vi html-sidan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang=<em>"sv"</em>&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;title&gt;JavaScript&lt;/title&gt;</p>
<p>&lt;meta charset=<em>"UTF-8"</em>&gt;</p>
<p>&lt;script type=<em>"text/javascript"</em> src=<em>"script/script.js"</em>&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h2 id=<em>"headOne"</em>&gt;Klicka på rubriken&lt;/h2&gt;</p>
<p>&lt;p&gt;bla bla ...&lt;/p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Därefter skapar vi JavaScript-filen med namnet ***script.js*** och ligger i underkatalogen ***script***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><em>/**</em></p>
<p><em>* Anropas efter att sidan laddats klart. Se längst ner!</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>init</em>(){</p>
<p><strong>let</strong> element = <em><strong>document</strong></em>.getElementById(<strong>'headOne'</strong>);</p>
<p>element.addEventListener(<strong>"click"</strong>,<em>changeTxt</em>);</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* Anropas då man klickar på elementet med id = headOne</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>changeTxt</em>(e){</p>
<p><em><strong>document</strong></em>.getElementById(<strong>"headOne"</strong>).<strong>innerHTML</strong> = <strong>"Nytt innehåll"</strong>;</p>
<p><em>// Alternativ lösning. Bra om flera element delar samma funktion.</em></p>
<p>e.<strong>target</strong>.<strong>innerHTML</strong> = <strong>"Nytt innehåll"</strong>;</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* Skapar en händelselyssnare till sidan som skall anropa init()-</em></p>
<p><em>* funktionen ovan. Triggas när sidan laddat klart "load"</em></p>
<p><em>*/</em></p>
<p><em><strong>window</strong></em>.addEventListener(<strong>"load"</strong>,<em>init</em>);</p>
</blockquote></td>
</tr>
</tbody>
</table>

#### Exempel 2 🛠️

I detta exempel skapar vi ett formulär där ett värde kan matas in. När man klickar på knappen skall kvadraten på det inmatade talet beräknas och skrivas ut i ett div-element.

![](../img/javascript/js-grunder-5.png)

**Html-sidan**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang=<em>"sv"</em>&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;title&gt;JavaScript&lt;/title&gt;</p>
<p>&lt;meta charset=<em>"UTF-8"</em>&gt;</p>
<p>&lt;script type=<em>"text/javascript"</em> src=<em>"script/script.js"</em>&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;form&gt;</p>
<p>&lt;input type=<em>"text"</em> size=<em>"10"</em> id=<em>"digit"</em> value=<em>"10"</em>&gt;</p>
<p>&lt;button type=<em>"button"</em> id=<em>"calc"</em>&gt;Kvadrera&lt;/button&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;div id=<em>"result"</em>&gt;&lt;/div&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

I javascriptet skall vi hämta värdet från input-rutan. Detta gör man med

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong><em>document</em>.getElementById('digit').value</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Därefter skall värdet lagras i variabeln number. Eftersom allt som läses in tolkas som text måste vi omvandla till heltal. Detta gör vi med funktionen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong><em>parseInt</em>();</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Hela inläsningen ser då ut som nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>let number = <em>parseInt</em>(<em>document</em>.getElementById('digit').value);</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

Vår JavaScript-fil i sin helhet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><em><strong>/**</strong></em></p>
<p><em><strong>* Anropas efter att sidan laddats klart. Se längst ner!</strong></em></p>
<p><em><strong>*/</strong></em></p>
<p><strong>function <em>init</em>(){</strong></p>
<p><strong>let element = <em>document</em>.getElementById('calc');</strong></p>
<p><strong>element.addEventListener("click",<em>calculate</em>);</strong></p>
<p><strong>}</strong></p>
<p><em><strong>/**</strong></em></p>
<p><em><strong>* Anropas då man klickar på knapp med id = calc</strong></em></p>
<p><em><strong>*/</strong></em></p>
<p><strong>function <em>calculate</em>(e){</strong></p>
<p><strong>let number = <em>parseInt</em>(<em>document</em>.getElementById('digit').value);</strong></p>
<p><strong>number *= number;</strong></p>
<p><strong><em>document</em>.getElementById('result').innerHTML = number;</strong></p>
<p><strong>}</strong></p>
<p><em><strong>/**</strong></em></p>
<p><em><strong>* Skapar en händelselyssnare till sidan som skall anropa init()-</strong></em></p>
<p><em><strong>* funktionen ovan. Lyssnar när sidan laddat klart "load"</strong></em></p>
<p><em><strong>*/</strong></em></p>
<p><strong><em>window</em>.addEventListener("load",<em>init</em>);</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

#### Exempel 3 🛠️

Detta enkla exempel visar hur man kan kontrollera ett inmatningsfält i ett formulär. Om fältet är felaktigt ifyllt så skickas inte formulärdatan. Samtidigt skall bakgrunden på fältet färgas rött och en meddelanderuta visas (alert). Vi kommer bara kontrollera om fältet för e-post innehåller ett @ eller inte.

![](../img/javascript/js-grunder-6.png) ![](../img/javascript/js-grunder-7.png)

Html-sidan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang=<em>"sv"</em>&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;title&gt;JavaScript&lt;/title&gt;</p>
<p>&lt;meta charset=<em>"UTF-8"</em>&gt;</p>
<p>&lt;script type=<em>"text/javascript"</em> src=<em>"script/script.js"</em>&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;form id=<em>"myForm"</em> method = <em>"get"</em> action=<em>"nySida.php"</em>&gt;</p>
<p>&lt;label&gt;E-post: &lt;/label&gt;</p>
<p>&lt;input type=<em>"text"</em> size=<em>"10"</em> id=<em>"mail"</em>&gt;</p>
<p>&lt;button type=<em>"submit"</em>&gt;Skicka&lt;/button&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;div id=<em>"result"</em>&gt;&lt;/div&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att slippa fel kan man skapa sidan nySida.php

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;?php</strong></p>
<p><strong><em>header</em>('Content-type: text/plain; charset=utf-8');</strong></p>
<p><strong>echo "Din e-post: " . $_GET["mail"];</strong></p>
<p><strong>?&gt;</strong></p></td>
</tr>
</tbody>
</table>

I vår JavaScript-fil får vi nu utnyttja inparametern e till vår funktion. Börjar nu plocka bort kommentarer som nu känns överflödiga.

JavaScript-filen i sin helhet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>function</strong> <em>init</em>(){</p>
<p><strong>let</strong> element = <em><strong>document</strong></em>.getElementById(<strong>'myForm'</strong>);</p>
<p>element.addEventListener(<strong>"submit"</strong>,<em>evaluate</em>);</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* Anropas då formuläret (id = myForm) skall skickas.</em></p>
<p><em>* Om textfältet med id=mail inte innhåller @ så stannar</em></p>
<p><em>* Man kvar på sidan och text-fältet får röd bakgrundsfärg.</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>evaluate</em>(e){</p>
<p><strong>let</strong> text = <em><strong>document</strong></em>.getElementById(<strong>'mail'</strong>).<strong>value</strong>;</p>
<p><em>// indexOf() returnerar -1 om texten inte finns</em></p>
<p><strong>if</strong>(text.indexOf(<strong>"@"</strong>) == -1){</p>
<p><em>alert</em>(<strong>"Felaktig e-post!"</strong>);</p>
<p>e.preventDefault(); <em>// Ser till att vi stannar kvar på sidan</em></p>
<p><em>// Färgar bakgrunden röd</em></p>
<p><em><strong>document</strong></em>.getElementById(<strong>'mail'</strong>).<strong>style</strong>.<strong>background</strong> = <strong>"red"</strong>;</p>
<p>}</p>
<p>}</p>
<p><em><strong>window</strong></em>.addEventListener(<strong>"load"</strong>,<em>init</em>);</p>
</blockquote></td>
</tr>
</tbody>
</table>

Om man vill testa om ett fält är tomt kan man skriva i funktionen evaluate()

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>if(text.trim().length === 0)</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

#### Exempel 4 🛠️ 

Koppla flera element till samma händelsehanterare.

Om man klickar på ett av styckena skall texten i det stycket visas i div-elementet och inuti ett h1-h4 element.

Html-filen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang=<em>"sv"</em>&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;title&gt;JavaScript&lt;/title&gt;</p>
<p>&lt;meta charset=<em>"UTF-8"</em>&gt;</p>
<p>&lt;script type=<em>"text/javascript"</em> src=<em>"script/script.js"</em>&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;p id = <em>"p1"</em>&gt;Text 1&lt;/p&gt;</p>
<p>&lt;p id = <em>"p2"</em>&gt;Text 2&lt;/p&gt;</p>
<p>&lt;p id = <em>"p3"</em>&gt;Text 3&lt;/p&gt;</p>
<p>&lt;p id = <em>"p4"</em>&gt;Text 4&lt;/p&gt;</p>
<p>&lt;div id=<em>"display"</em>&gt;&lt;/div&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

JavaScriptfilen utnyttjar lite stränghantering för att klara uppgiften. Funktionen init() skulle kunna göras bättre.

JavaScript-filen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>function</strong> <em>init</em>(){</p>
<p><em><strong>document</strong></em>.getElementById(<strong>'p1'</strong>).addEventListener(<strong>"click"</strong>,<em>display</em>);</p>
<p><em><strong>document</strong></em>.getElementById(<strong>'p2'</strong>).addEventListener(<strong>"click"</strong>,<em>display</em>);</p>
<p><em><strong>document</strong></em>.getElementById(<strong>'p3'</strong>).addEventListener(<strong>"click"</strong>,<em>display</em>);</p>
<p><em><strong>document</strong></em>.getElementById(<strong>'p4'</strong>).addEventListener(<strong>"click"</strong>,<em>display</em>);</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* Anropas då man klickar på p-element med id = p1-4</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>display</em>(e){</p>
<p><strong>let</strong> txtToDisplay = e.<strong>currentTarget</strong>.<strong>innerHTML</strong>;</p>
<p><strong>let</strong> nr = <em>parseInt</em>(e.<strong>target</strong>.<strong>id</strong>.substring(1, 2));</p>
<p><em><strong>document</strong></em>.getElementById(<strong>'display'</strong>).<strong>innerHTML</strong> = <strong>"&lt;h"</strong>+nr+<strong>"&gt;"</strong> + txtToDisplay + <strong>"&lt;/h"</strong>+nr+<strong>"&gt;"</strong>;</p>
<p>}</p>
<p><em><strong>window</strong></em>.addEventListener(<strong>"load"</strong>,<em>init</em>);</p>
</blockquote></td>
</tr>
</tbody>
</table>

#### Exempel 5 🛠️

Detta exempel visar en mycket enkel bildvisare. Här kommer vi bara använda en bild, eller rättare sagt två.

När man klickar på miniatyrbilden skall en större bild visas på sidan.

- Döp en valfri bild till b1.png. Det går bra med jpg men ändra då namn till b1.jpg.

- Skapa en miniatyr av b1.png och döp den till b1thumb.png

- Spara bilderna i en underkatalog med namnet img.

Html-filen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang=<em>"sv"</em>&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;title&gt;JavaScript&lt;/title&gt;</p>
<p>&lt;meta charset=<em>"UTF-8"</em>&gt;</p>
<p>&lt;script src=<em>"script/script.js"</em>&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Bildvisare Enkel&lt;/h1&gt;</p>
<p>&lt;img id =<em>"i1"</em> src = <em>"img/b1thumb.png"</em> alt=<em>"Skidåkare!"</em>&gt;</p>
<p>&lt;div&gt;&lt;img id = <em>"imgView"</em>&gt;&lt;/img&gt;&lt;/div&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

JavaScript-filen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>let imageNormal = new Image();</p>
<p>imageNormal.src = "img/b1.png"</p>
<p>function init(){</p>
<p>let element = document.getElementById('i1');</p>
<p>element.addEventListener("click",changeImg);</p>
<p>}</p>
<p>/**</p>
<p>* Anropas då man klickar på elementet med id = i1</p>
<p>*/</p>
<p>function changeImg(e){</p>
<p>document.getElementById("imgView").src = imageNormal.src;</p>
<p>}</p>
<p>window.addEventListener("load",init);</p></td>
</tr>
</tbody>
</table>

#### Exempel 6A 🛠️

I detta exempel visar jag hur man kan expandera och minimera ett textavsnitt på liknande sätt som tidningen [<u>Omni.se</u>](https://omni.se/). När man öppnar sidan är artiklarna (article) klippta i höjdled, i mitt exempel 100px. När man klickar i översta artikeln expanderas den så att hela texten visas. När man klickar en andra gång så minimeras artikeln igen.

Detta gör vi enklast genom att ändra stilmallen för article med ***id='a_1'*** och dess\
***height= 100px/auto***.

Vi gör detta endast i första artikeln. I exempel 6B så visas hur detta fungerar för alla artiklar.

Html-filen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;title&gt;News-feed&lt;/title&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;script src="js/script.js"&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;h1&gt;Mer eller mindre text&lt;/h1&gt;</p>
<p>&lt;article id="a_1" style ="border: 1px solid black; height: 100px; overflow: hidden; width: 650px; margin:5px;"&gt;</p>
<p>&lt;h3 style="margin: 0"&gt;Lorem ipsum&lt;/h3&gt;</p>
<p>&lt;p&gt;Lorem ipsum dolor sit amet, consectetur adipiscing elit. Cras et luctus augue. Mauris facilisis dui non velit aliquet pretium. Aliquam ornare enim eget libero fringilla consectetur. In hac habitasse platea dictumst. Morbi nibh orci, condimentum in nibh id, tincidunt imperdiet metus. &lt;/p&gt;</p>
<p>&lt;p&gt;Suspendisse vulputate vitae erat dapibus posuere. Mauris facilisis dui non velit aliquet pretium. Aliquam ornare enim eget libero fringilla consectetur.&lt;/p&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;article style ="border: 1px solid black; height: 100px; overflow: hidden; width: 650px; margin:5px;"&gt;</p>
<p>&lt;h3 style="margin: 0"&gt;Suspendisse vulputate&lt;/h3&gt;</p>
<p>&lt;p&gt;Suspendisse vulputate vitae erat dapibus posuere. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Cras et luctus augue. Mauris facilisis dui non velit aliquet pretium. Aliquam ornare enim eget libero fringilla consectetur. In hac habitasse platea dictumst. Morbi nibh orci, condimentum in nibh id, tincidunt imperdiet metus. &lt;/p&gt;</p>
<p>&lt;p&gt;Suspendisse vulputate vitae erat dapibus posuere. Mauris facilisis dui non velit aliquet pretium. Aliquam ornare enim eget libero fringilla consectetur.&lt;/p&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;article style ="border: 1px solid black; height: 100px; overflow: hidden; width: 650px; margin:5px;"&gt;</p>
<p>&lt;h3 style="margin: 0"&gt;Mauris facilisis&lt;/h3&gt;</p>
<p>&lt;p&gt;Mauris facilisis dui non velit aliquet pretium. Suspendisse vulputate vitae erat dapibus posuere. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Cras et luctus augue. Mauris facilisis dui non velit aliquet pretium. Aliquam ornare enim eget libero fringilla consectetur. In hac habitasse platea dictumst. Morbi nibh orci, condimentum in nibh id, tincidunt imperdiet metus. &lt;/p&gt;</p>
<p>&lt;p&gt;Suspendisse vulputate vitae erat dapibus posuere. Mauris facilisis dui non velit aliquet pretium. Aliquam ornare enim eget libero fringilla consectetur.&lt;/p&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

JavaScript-filen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function</strong> <em>init</em>(){</p>
<blockquote>
<p><strong>let</strong> element= <em><strong>document</strong></em>.getElementById(<strong>'a_1'</strong>);</p>
<p>element.addEventListener(<strong>"click"</strong>,<em>expandCollapse</em>)</p>
</blockquote>
<p>}</p>
<p>function expandCollapse(e){</p>
<p>/**</p>
<p>* curretTarget ger det elment som är kopplad till händelselyssnaren</p>
<p>* target som används tidigare är det element som vi faktiskt</p>
<p>* klickade på.</p>
<p>* Prova genom att byta currentTarget till target</p>
<p>*/</p>
<p>let article = e.currentTarget;</p>
<p>if(article.style.height == '100px'){</p>
<p>article.style.height = 'auto';</p>
<p>}else{</p>
<p>article.style.height = '100px';</p>
<p>}</p>
<p>}</p>
<p>window.addEventListener("load",init);</p></td>
</tr>
</tbody>
</table>

#### 

#### Exempel 6B 🛠️

Nu skall samtliga artiklar skall ha samma egenskaper. Det är då ohållbart att utnyttja id för varje artikel. I stället läser vi in alla article i en array och tilldelar dessa samma händelse.

Vi behöver då endast göra förändring i funktionen ***init***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function init(){</strong></p>
<p><strong>// .getElementsByTagName läser alltid in i en array.</strong></p>
<p><strong>let elementArray = document.getElementsByTagName('article');</strong></p>
<p><strong>// Går igenom alla element i elemetArray och tildelar samma händelse-</strong></p>
<p><strong>// lyssnare.</strong></p>
<p><strong>for(let i = 0; i &lt; elementArray.length; i++){</strong></p>
<p><strong>elementArray[i].addEventListener("click",expandCollapse)</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

#### 

#### Exempel 6C 🛠️

I nuläget står css-egenskaperna för våra article-element i tagarna, vilket känns fel då alla har samma egenskap. Om vi istället flyttar detta till en separat fil får vi ett mindre problem med koden. Testa detta! Ni kommer upptäcka att ni måste klicka 2 ggr innan artikeln expanderas 1:a gången. Detta beror på att ***section.style.*** inte returnerar css-reglerna som står i separat fil.

För att lösa detta gör vi en mindre förändring i expandCollapse-funktionen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>function <em>expandCollapse</em>(e){</strong></p>
<p><em><strong>/**</strong></em></p>
<p><em><strong>* curretTarget ger det element som är kopplad till händelselyssnaren</strong></em></p>
<p><em><strong>* target som använts tidigare är det element som vi faktiskt</strong></em></p>
<p><em><strong>* klickade på.</strong></em></p>
<p><em><strong>* Prova genom att byta currentTarget till target</strong></em></p>
<p><em><strong>*/</strong></em></p>
<p><strong>let article = e.currentTarget;</strong></p>
<p><em><strong>// Tar reda på css-reglerna för elementet</strong></em></p>
<p><strong>let elementStyle = <em>getComputedStyle</em>(article);</strong></p>
<p><strong>if(elementStyle.height == '100px'){</strong></p>
<p><strong>article.style.height = 'auto';</strong></p>
<p><strong>}else{</strong></p>
<p><strong>article.style.height = '100px';</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p>
</blockquote></td>
</tr>
</tbody>
</table>

#### 

# Skapa html-element dynamiskt med JavaScript

Titeln skulle även kunnat heta "Skapa ***dokumentobjekt*** dynamiskt med JavaScript". Detta skulle tydligare visa kopplingen till DOM.

***Dynamisk*** innebär att html-elementen skapas när JavaScripten körs. Det vill säga sidan uppdateras med nytt innehåll och då även med nya html-element (dokumentobjekt).

## Filmer till avsnittet

![](../img/javascript/js-grunder-1.png) <span class="mark">[Dynamiska dokumentobjekt med JavaScript](https://youtu.be/qu3SCeSV6oI)</span>

## Praktiska exempel med dokumentobjekt och JavaScript

Vi lär oss detta genom att titta på några exempel

#### Exempel 1 **🛠️**

Vi ska skapa 3 nya p-element i main. Nedan visas sidan i en DOM-vy.

![](../img/javascript/js-grunder-2.png)

Här kommer **main** vara förälder (parent), till de 3 p-elementen som då blir dess barn (child). Vi kommer lägga 2 p-element i slute av main och ett i början av main.

Nedan beskrivs det vi skall göra i pseudokod

1.  Läs in main-elementet i "parent"

2.  Skapa 3 p-element (<span class="mark">*document*.createElement)</span>

3.  Skapa och lägga till innehåll i p-elementen (<span class="mark">innerText, textContent eller createTextNode</span>)

4.  Lägg till p-elementen under main, parent (<span class="mark">appendChild, prepend)</span>

**html 🛠️\**
Det **gråa** markerar vad som skall läggas till och var.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;DOM&lt;/title&gt;</p>
<p>&lt;script src="createDOM.js"&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;header&gt;</p>
<p>&lt;h1&gt;Dynamisk DOM med JavaScript&lt;/h1&gt;</p>
<p>&lt;/header&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;p&gt;Lisa&lt;/p&gt;</p>
<p>&lt;h1&gt;DOM med JavaScript&lt;/h1&gt;</p>
<p>&lt;p&gt;Henrik&lt;/p&gt;</p>
<p>&lt;p&gt;Bygren&lt;/p&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;footer&gt;</p>
<p>&lt;/footer&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**createDOM.js 🛠️\**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>function <em>init</em>(){</strong></p>
<p><strong><em>createDOM</em>();</strong></p>
<p><strong>}</strong></p>
<p><strong>function <em>createDOM</em>(){</strong></p>
<p><strong>let parent = <em>document</em>.querySelector('main');</strong></p>
<p><em><strong>// Skapar dynamiskt 3 p-element</strong></em></p>
<p><strong>let p1 = <em>document</em>.createElement("p");</strong></p>
<p><strong>let p2 = <em>document</em>.createElement("p");</strong></p>
<p><strong>let p3 = <em>document</em>.createElement("p");</strong></p>
<p><em><strong>// v1 innehåll</strong></em></p>
<p><strong>p1.innerText = 'Henrik';</strong></p>
<p><em><strong>//v2 innehåll</strong></em></p>
<p><strong>p2.textContent = 'Bygren';</strong></p>
<p><em><strong>//v3 innehåll</strong></em></p>
<p><strong>let txtNode = <em>document</em>.createTextNode('Lisa');</strong></p>
<p><strong>p3.appendChild(txtNode);</strong></p>
<p><em><strong>// Lägger till p-elementen i main</strong></em></p>
<p><strong>parent.appendChild(p1); <em>// sist</em></strong></p>
<p><strong>parent.appendChild(p2); <em>// sist</em></strong></p>
<p><strong>parent.prepend(p3); <em>// först</em></strong></p>
<p><strong>}</strong></p>
<p><strong><em>window</em>.addEventListener('load', <em>init</em>);</strong></p></td>
</tr>
</tbody>
</table>

#### Exempel 2 🛠️

Här skall vi skapa en tabell i main med 2 rader och 3 kolumner. Tabellen skall se ut som nedan.

![](../img/javascript/js-grunder-8.png)

Om vi enbart tittar på DOM från ***main***.

![](../img/javascript/js-grunder-2.png)

Här får vi först skapa en ***table*** som ett barn till ***main***. ***table*** kommer vara förälder till två barn, ***tr***. ***tr*** i sin tur kommer ha 3 barn vardera, ***td***.

Kortfattat kommer vi göra följande

1.  Skapa ett nytt element **table**.

2.  Skapa ett nytt element **tr**

3.  skapa 3 nya element **td**.

4.  lägg till de 3 **td** till **tr**.

5.  lägg till **tr** till **table**

6.  gör pkt 2-5 en gång till

7.  lägg till **table** till **main**.

**html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Tabell med JS&lt;/title&gt;</p>
<p>&lt;script src="createTabel.js"&gt;&lt;/script&gt;</p>
<p>&lt;style&gt;</p>
<p>table{</p>
<p>border-collapse: collapse;</p>
<p>}</p>
<p>td{</p>
<p>border:1px solid black;</p>
<p>}</p>
<p>&lt;/style&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;h1&gt;Tabell med JavaScript&lt;/h1&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**createTabel.js version 1\**
Bättre version följer...

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>function <em>init</em>(){</strong></p>
<p><strong><em>createTbl</em>();</strong></p>
<p><strong>}</strong></p>
<p><strong>function <em>createTbl</em>(){</strong></p>
<p><strong>let main = <em>document</em>.querySelector('main');</strong></p>
<p><strong>let table = <em>document</em>.createElement('table');</strong></p>
<p><em><strong>// Rad 1</strong></em></p>
<p><strong>let tr = <em>document</em>.createElement('tr');</strong></p>
<p><strong>let td1 = <em>document</em>.createElement('td');</strong></p>
<p><strong>td1.textContent = 'A';</strong></p>
<p><strong>let td2 = <em>document</em>.createElement('td');</strong></p>
<p><strong>td2.textContent = 'B';</strong></p>
<p><strong>let td3 = <em>document</em>.createElement('td');</strong></p>
<p><strong>td3.textContent = 'C';</strong></p>
<p><strong>tr.appendChild(td1);</strong></p>
<p><strong>tr.appendChild(td2);</strong></p>
<p><strong>tr.appendChild(td3);</strong></p>
<p><strong>table.appendChild(tr);</strong></p>
<p><em><strong>// Rad 2</strong></em></p>
<p><strong>tr = <em>document</em>.createElement('tr');</strong></p>
<p><strong>td1 = <em>document</em>.createElement('td');</strong></p>
<p><strong>td1.textContent = 'D';</strong></p>
<p><strong>td2 = <em>document</em>.createElement('td');</strong></p>
<p><strong>td2.textContent = 'E';</strong></p>
<p><strong>td3 = <em>document</em>.createElement('td');</strong></p>
<p><strong>td3.textContent = 'F';</strong></p>
<p><strong>tr.appendChild(td1);</strong></p>
<p><strong>tr.appendChild(td2);</strong></p>
<p><strong>tr.appendChild(td3);</strong></p>
<p><strong>table.appendChild(tr);</strong></p>
<p><em><strong>// table till main</strong></em></p>
<p><strong>main.appendChild(table);</strong></p>
<p><strong>}</strong></p>
<p><strong><em>window</em>.addEventListener('load', <em>init</em>);</strong></p></td>
</tr>
</tbody>
</table>

**createTabel.js version 2\**
Bättre version!!!

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function <em>init</em>(){</strong></p>
<p><strong><em>createTbl</em>();</strong></p>
<p><strong>}</strong></p>
<p><strong>function <em>createTbl</em>(){</strong></p>
<p><strong>let main = <em>document</em>.querySelector('main');</strong></p>
<p><strong>let table = <em>document</em>.createElement('table');</strong></p>
<p><strong>let content = ['A','B','C','D','E','F'];</strong></p>
<p><strong>let i = 0;</strong></p>
<p><strong>for(let row = 0; row &lt; 2; row++ ){</strong></p>
<p><strong>let tr = <em>document</em>.createElement('tr');</strong></p>
<p><strong>for(let cell = 0; cell &lt; 3; cell++){</strong></p>
<p><strong>let td = <em>document</em>.createElement('td');</strong></p>
<p><strong>td.innerText = content[i];</strong></p>
<p><strong>tr.appendChild(td);</strong></p>
<p><strong>i++;</strong></p>
<p><strong>}</strong></p>
<p><strong>table.appendChild(tr);</strong></p>
<p><strong>}</strong></p>
<p><strong>main.appendChild(table);</strong></p>
<p><strong>}</strong></p>
<p><strong><em>window</em>.addEventListener('load', <em>init</em>);</strong></p></td>
</tr>
</tbody>
</table>

\
-

# Mer om funktioner i JavaScript

## Filmer till avsnittet

![](../img/javascript/js-grunder-1.png) <span class="mark">[Mer om funktioner i JavaScript](https://youtu.be/0dW2bfmRoR4)</span>

## Anonyma- och arrowfunktioner

Funktioner kan skapas på flera olika sätt i JavaScript. Nedan visas några exempel på funktioner som är identiska men kodade på olika sätt. Resultaten skrivs ut i konsolen och här av underordnad betydelse.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><mark>// Traditionell funktion</mark></p>
<p><mark>function <em>add_1</em>(t1, t2){</mark></p>
<p><mark>sum = t1 + t2;</mark></p>
<p><mark>return sum;</mark></p>
<p><mark>}</mark></p>
<p><mark>// Referens till anonym funktion</mark></p>
<p><mark>let <em>add_2</em> = function(t1, t2){</mark></p>
<p><mark>sum = t1 + t2;</mark></p>
<p><mark>return sum;</mark></p>
<p><mark>}</mark></p>
<p><mark>// Referens till arrow-funktion</mark></p>
<p><mark>let <em>add_3</em> = (t1, t2) =&gt; {</mark></p>
<p><mark>sum = t1 + t2;</mark></p>
<p><mark>return sum;</mark></p>
<p><mark>}</mark></p>
<p><mark>// Komprimerad variant om vi endast har en rad. Slipper {} och return.</mark></p>
<p><mark>let <em>add_4</em> = (t1, t2) =&gt; t1 + t2;</mark></p>
<p><mark>let summa_1 = <em>add_1</em>(3, 4);</mark></p>
<p><mark>let summa_2 = <em>add_2</em>(2, 3);</mark></p>
<p><mark>let summa_3 = <em>add_3</em>(1, 1);</mark></p>
<p><mark>let summa_4 = <em>add_4</em>(4, 5);</mark></p>
<p><mark>console.log(summa_1 + ", " + summa_2 + ", " + summa_3 + ", " + summa_4);</mark></p></td>
</tr>
</tbody>
</table>

En och samma funktion kan skrivas på följande sätt som ett praktiskt exempel.

**script.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>function init(){</p>
<p>document.getElementById("p1").addEventListener("click", clickP1);</p>
<p>document.getElementById("p2").addEventListener("click", clickP2);</p>
<p>document.getElementById("p3").addEventListener("click", clickP3);</p>
<p><em>/** NY! Vanligast bland JS-programmerare. Här skapas en "anonym"</em></p>
<p><em>funktion */</em></p>
<p>document.getElementById("p4").addEventListener("click", function(e){</p>
<p>e.currentTarget.innerText = "Test 4";</p>
<p>});</p>
<p><em>/** NY! Vanligast bland JS-programmerare. Här skapas en "anonym" s.k</em></p>
<p><em>arrow-funktion */</em></p>
<p>document.getElementById("p5").addEventListener("click", (e) =&gt; {</p>
<p>e.currentTarget.innerText = "Test 5";</p>
<p>});</p>
<p>}</p>
<p><em>/** Så här har vi skapat funktioner fram tills nu */</em></p>
<p>function clickP1(e){</p>
<p>e.currentTarget.innerText = "Test 1";</p>
<p>}</p>
<p><em>/** NY! En variabel tilldelas en funktion */</em></p>
<p>let clickP2 = function(e){</p>
<p>e.currentTarget.innerText = "Test 2";</p>
<p>}</p>
<p><em>/** NY! En variabel tilldelas en s.k arrow-funktion */</em></p>
<p>let clickP3 = (e) =&gt; {</p>
<p>e.currentTarget.innerText = "Test 3";</p>
<p>}</p>
<p>window.addEventListener("load", init);</p></td>
</tr>
</tbody>
</table>

**test.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;script src="script.js"&gt;&lt;/script&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;JS Funktioner&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;p id="p1"&gt;Klicka här!&lt;/p&gt;</p>
<p>&lt;p id="p2"&gt;Klicka här!&lt;/p&gt;</p>
<p>&lt;p id="p3"&gt;Klicka här!&lt;/p&gt;</p>
<p>&lt;p id="p4"&gt;Klicka här!&lt;/p&gt;</p>
<p>&lt;p id="p5"&gt;Klicka här!&lt;/p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

### Anonyma- och arrow-funktioner 

Anonyma funktioner är en funktion som skriv där den skall användas, eller anropas, i koden.

När man skapa en händelselyssnare i JavaScript kopplar man en funktion som skall exekveras då händelsen triggas.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;p id="p1"&gt;Clicka här!&lt;/p&gt;</p>
<p>&lt;script&gt;</p>
<p>document.getElementById("p1").addEventListener('click', <strong><mark>clickP</mark></strong>);</p>
<p>function <strong><mark>clickP(e)</mark></strong>{</p>
<p>e.currentTarget.innerText = "Test";</p>
<p>}</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

Vanlig är att istället för att referera till en funktion så skriver man en anonym funktion direkt i händelsehanteraren. Fördelen är att koden kopplas direkt till just den händelsehanteraren.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;p id="p1"&gt;Clicka här!&lt;/p&gt;</p>
<p>&lt;script&gt;</p>
<p>document.getElementById("p1").addEventListener('click', <mark>function<strong>(e)</strong>{</mark></p>
<p><mark>e.currentTarget.innerText = "Test";</mark></p>
<p><mark>}</mark>);</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

I JavaScript finns även s.k. ***arrow-funktioner***. Dessa gör att vi kan förkorta ytterligare.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;p id="p1"&gt;Clicka här!&lt;/p&gt;</p>
<p>&lt;script&gt;</p>
<p>document.getElementById("p1").addEventListener('click', <mark><strong>(e) =&gt;</strong> {</mark></p>
<p><mark>e.currentTarget.innerText = "Test";</mark></p>
<p><mark>}</mark>);</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

Om man enbart har ***en*** parameter, **(e) =\> { }**, till arrow-funktioner så behövs inga parenteser, **e =\> { }**. Om man däremot har fler parametrar (eller inga) till funktionen så krävs parenteser.
