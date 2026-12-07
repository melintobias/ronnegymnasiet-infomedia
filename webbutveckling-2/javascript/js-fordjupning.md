### Detta ska vi behärska utöver det vi lärt oss i webbutveckling 1

- skapa dokumentobjekt med JavaScript

- anonyma funktioner

- arrow-funktioner

- asynkrona funktioner (promise) med **await** och **async** för att hantera fetch-request

- JSON

- loopar med for-of forEach och map

- exportera och importera moduler

# Deklarera variabler

Regel: Använd **const** före **let** och undvik helt **var**.

**const:** Deklarerar en variabel som inte kan omtilldelas efter sin initiala tilldelning. Värdet som

**const** pekar på är inte nödvändigtvis oföränderligt (t.ex. kan objekt och arrayer som

deklarerats med **const** fortfarande ändras internt, men referensen kan inte ändras).

**let:** Tillåter omtilldelning av variabeln efter deklarationen. Använd **let** endast let då

variabeln skall kunna tilldelas nya värden eller referera till nytt objekt/array.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const parent = document.querySelector("ol");</p>
<p><mark>let parent = document.querySelector("ol");</mark></p>
<p>var parent = document.querySelector("ol");</p></td>
</tr>
</tbody>
</table>

# Skapa dokumentobjekt i JavaScript

## Läsa in dokumetobjekt

När man skapar ett nytt dokumentobjekt så måste det placeras inuti ett annat dokumentobjekt (parent). Det nya dokumentobjektet kallas då "child" i förhållande till det dokumentobjekt det placeras i.

Metoder att "läsa in" dokumentobjekt från en webbsida. Nästan uteslutande läser man in ett enskilt objekt (de gröna).

|  |  |
|----|:---|
| **Metod** | **Funktion** |
| document.getElementByID('x') | returnerar det objektet med **id="x"** |
| document.querySelector('x') | returnerar det första objektet som matchar x. Där x kan vara ett taggnamn, klassnamn, id eller annat attribut. |
| document.getElementsByClassName('x') | returnerar en ***array*** med alla element med klassnamnet x |
| document.getElementsByTagName('x') | returnerar en ***array*** med alla element med av taggen x. Där x kan vara, h1,p, section, div mm. |

## Skapa ett nytt element

Det går att skapa helt nya html-element med JavaScript. Vi kommer titta på hur man lägger till ett nytt "barn-element" (child) till ett befintligt element (parent) i koden.

Jag utgår från en numrerad lista, ***ol***, med ett antal list-element, ***li***. Tanken är att vi skall lägga till ett li-element sist i vår numrerad lista. JavaScript-koden ligger efter body i html-filen.

#### Exempel 🛠️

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
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;h2&gt;Lägg till element&lt;/h2&gt;</p>
<p>&lt;ol id="letterList"&gt;</p>
<p>&lt;li&gt;AAAA&lt;/li&gt;</p>
<p>&lt;li&gt;BBBB&lt;/li&gt;</p>
<p>&lt;li&gt;CCCC&lt;/li&gt;</p>
<p>&lt;li&gt;DDDD&lt;/li&gt;</p>
<p>&lt;li&gt;EEEE&lt;/li&gt;</p>
<p>&lt;/ol&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const parent = document.querySelector("ol");</p>
<p>const newChild = document.createElement("li");</p>
<p>const content = document.createTextNode("FFFF Nytt!"); // Skapar text till LI</p>
<p>newChild.appendChild(content); // Lägger till texten ovan.</p>
<p>parent.appendChild(newChild);</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Här använder jag ***document***.querySelector(**"ol"**). Detta är en metod som hämtar första förekomsten av ett visst element. På så sätt slipper jag använda ett ID och ***document***.getElementById(**"letterList"**).

Här är "ol" ***parent*** till "li". Man säger att "li" är ***child*** till "ol". På samma sätt blir ***content*** ett child-element till "li".

## Praktiska exempel med DOM och JavaScript

Vi lär oss detta genom att titta på några exempel

#### Exempel 1 🛠️

Vi ska skapa 3 nya p-element i main. Nedan visas sidan i en DOM-vy.

![](../img/javascript/js-fordjupning-1.png)

Här kommer **main** vara förälder (parent), till de 3 p-elementen som då blir deras barn (child). Vi kommer lägga 2 p-element i slutet av main och ett i början av main.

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
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;DOM&lt;/title&gt;</p>
<p>&lt;script src="js/createDOM.js"&gt;&lt;/script&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;header&gt;</p>
<p>&lt;h1&gt;Dynamisk DOM med JavaScript&lt;/h1&gt;</p>
<p>&lt;/header&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;p&gt;Lisa&lt;/p&gt;</p>
<p>&lt;h2&gt;DOM med JavaScript&lt;/h2&gt;</p>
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
<td><p>function init(){</p>
<p>createDOM();</p>
<p>}</p>
<p>function createDOM(){</p>
<p>const parent = document.querySelector('main');</p>
<p>// Skapar dynamiskt 3 p-element</p>
<p>const p1 = document.createElement("p");</p>
<p>const p2 = document.createElement("p");</p>
<p>const p3 = document.createElement("p");</p>
<p>// v1 innehåll</p>
<p>p1.innerText = 'Henrik med JS';</p>
<p>//v2 innehåll</p>
<p>p2.textContent = 'Bygren med JS';</p>
<p>//v3 innehåll</p>
<p>const txtNode = document.createTextNode('Lisa med JS');</p>
<p>p3.appendChild(txtNode);</p>
<p>// Lägger till p-elementen i main</p>
<p>parent.appendChild(p1); // sist</p>
<p>parent.appendChild(p2); // sist</p>
<p>parent.prepend(p3); // först</p>
<p>}</p>
<p>window.addEventListener('load', init);</p></td>
</tr>
</tbody>
</table>

#### Exempel 2 🛠️

Här skall vi skapa en tabell i main med 2 rader och 3 kolumner. Tabellen skall se ut som nedan.

![](../img/javascript/js-fordjupning-2.png)

Om vi enbart tittar på DOM från ***main***.

![](../img/javascript/js-fordjupning-1.png)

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
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Tabell med JS&lt;/title&gt;</p>
<p>&lt;!-- Testa även med createTabel_2.js--&gt;</p>
<p>&lt;script src="js/createTable.js"&gt;&lt;/script&gt;</p>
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

**createTable.js version 1\**
Bättre version följer...

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>function init() {</p>
<p>createTbl();</p>
<p>}</p>
<p>function createTbl() {</p>
<p>const main = document.querySelector('main');</p>
<p>const table = document.createElement('table');</p>
<p>// Rad 1</p>
<p>let tr = document.createElement('tr'); // <strong>let</strong> då <strong>tr</strong> omtilldelas längre ner</p>
<p>let td1 = document.createElement('td');</p>
<p>td1.textContent = 'A';</p>
<p>let td2 = document.createElement('td');</p>
<p>td2.textContent = 'B';</p>
<p>let td3 = document.createElement('td');</p>
<p>td3.textContent = 'C';</p>
<p>tr.appendChild(td1);</p>
<p>tr.appendChild(td2);</p>
<p>tr.appendChild(td3);</p>
<p>table.appendChild(tr);</p>
<p>// Rad 2</p>
<p>tr = document.createElement('tr');</p>
<p>td1 = document.createElement('td');</p>
<p>td1.textContent = 'D';</p>
<p>td2 = document.createElement('td');</p>
<p>td2.textContent = 'E';</p>
<p>td3 = document.createElement('td');</p>
<p>td3.textContent = 'F';</p>
<p>tr.appendChild(td1);</p>
<p>tr.appendChild(td2);</p>
<p>tr.appendChild(td3);</p>
<p>table.appendChild(tr);</p>
<p>// table till main</p>
<p>main.appendChild(table);</p>
<p>}</p>
<p>window.addEventListener('load', init);</p></td>
</tr>
</tbody>
</table>

**createTable.js version 2\**
Bättre version!!!

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>function init() {</p>
<p>createTbl();</p>
<p>}</p>
<p>function createTbl() {</p>
<p>const main = document.querySelector('main');</p>
<p>const table = document.createElement('table');</p>
<p>const content = ['A', 'B', 'C', 'D', 'E', 'F'];</p>
<p>let i = 0;</p>
<p>for (let row = 0; row &lt; 2; row++) {</p>
<p>let tr = document.createElement('tr');</p>
<p>for (let cell = 0; cell &lt; 3; cell++) {</p>
<p>const td = document.createElement('td');</p>
<p>td.innerText = content[i];</p>
<p>tr.appendChild(td);</p>
<p>i++;</p>
<p>}</p>
<p>table.appendChild(tr);</p>
<p>}</p>
<p>main.appendChild(table);</p>
<p>}</p>
<p>window.addEventListener('load', init);</p></td>
</tr>
</tbody>
</table>

\
=

# Funktioner

Funktioner kan skapas på flera olika sätt i JavaScript. Nedan visas några exempel på funktioner som är identiska men kodade på olika sätt. Resultaten skrivs ut i konsolen och här av underordnad betydelse.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>// Traditionell funktion</mark></p>
<p><mark>function <em>add_1</em>(t1, t2){</mark></p>
<p><mark>sum = t1 + t2;</mark></p>
<p><mark>return sum;</mark></p>
<p><mark>}</mark></p>
<p><mark>// Referens till anonym funktion</mark></p>
<p>const <mark><em>add_2</em> = function(t1, t2){</mark></p>
<p><mark>sum = t1 + t2;</mark></p>
<p><mark>return sum;</mark></p>
<p><mark>}</mark></p>
<p><mark>// Referens till arrow-funktion</mark></p>
<p>const <mark><em>add_3</em> = (t1, t2) =&gt; {</mark></p>
<p><mark>sum = t1 + t2;</mark></p>
<p><mark>return sum;</mark></p>
<p><mark>}</mark></p>
<p><mark>// Komprimerad variant om vi endast har en rad. Slipper {} och return.</mark></p>
<p>const <mark><em>add_4</em> = (t1, t2) =&gt; t1 + t2;</mark></p>
<p>const <mark>summa_1 = <em>add_1</em>(3, 4);</mark></p>
<p>const <mark>summa_2 = <em>add_2</em>(2, 3);</mark></p>
<p>const <mark>summa_3 = <em>add_3</em>(1, 1);</mark></p>
<p>const <mark>summa_4 = <em>add_4</em>(4, 5);</mark></p>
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
<td><p>function init(){</p>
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
<td><p>&lt;!DOCTYPE html&gt;</p>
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
<td><p>&lt;p id="p1"&gt;Clicka här!&lt;/p&gt;</p>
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
<p>const p1 = document.getElementById("p1");</p>
<p>p1.addEventListener('click', <mark>function<strong>(e)</strong>{</mark></p>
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
<p>const p1 = document.getElementById("p1");</p>
<p>p1.addEventListener('click', <mark><strong>(e) =&gt;</strong> { e.currentTarget.innerText = "Test";</mark></p>
<p><mark>}</mark>);</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

Om man enbart har ***en*** parameter, **(e) =\> { }**, till arrow-funktioner så behövs inga parenteser, **e =\> { }**. Om man däremot har fler parametrar (eller inga) till funktionen så krävs parenteser.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;p id="p1"&gt;Clicka här!&lt;/p&gt;</p>
<p>&lt;script&gt;</p>
<p>const p1 = document.getElementById("p1");</p>
<p>p1.addEventListener('click', <mark><strong>e =&gt;</strong> e.currentTarget.innerText = "Test"</mark>);</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

# Array och Repetitionssatser

## Array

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

## Loopar med array

Metoden "**document.getElementsByTagName**" returnerar ***alltid*** en array av html-element. Detta är naturligt då ett visst element kan förekomma flera gånger på samma sida. Även om det i vissa fall endast finns ett element av en viss typ så returneras en array. Elementet ligger då naturligtvis på position 0 och arrayen får längden (length) 1.

### for - loopen

#### Exempel **🛠️**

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

#### Exempel **🛠️**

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

\
=

# Asynkrona funktioner 

## Promise

***Promise*** är en klass i JavaScript vars instans utför ***asynkrona*** operationer och returnerar ett resultat eller ett fel (error). Vid ett ***synkront*** anrop, stannar programmet och inväntar resultatet från anropet, vilket kan ta tid och applikationen kan upplevas ”hänga sig”. Detta kallas ***Blocking***. Vid ett ***asynkront*** anrop fortsätter programmet exekvera kod utan att ”vänta på” resultatet. När väl resultatet kommer så hanteras det av en callback-funktion. På så sätt upplever man inte att programmet ”hänger” sig, ***Non Blocking***.

![](../img/javascript/js-fordjupning-3.png)

## async och await

I JavaScript finns den inbyggda funktionen ***fetch*** som är asynkron. Fetch hämtar data från API:n. Detta kommer vi arbeta med i nästa delmoment

Oftast används ***await*** före ett fetch-anrop. Då väntar programmet på resultatet från fetch utan att gå vidare och exekvera kod. Problemet är att när man använder ***await*** måste det ligga i en ***async*** function. Förenklat kan det se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>async</mark> function fetchCustomer() {</p>
<p>const url = "https://data.egyweb.se/api/company/readCustomer.php";</p>
<p>const customers = <mark>await</mark> fetch(url);</p>
<p>}</p>
<p>fetchCustomer(); // kör anropet av API:et</p>
</blockquote></td>
</tr>
</tbody>
</table>

Tyvärr kommer inte resultatet direkt från fetch utan man måste hämta det med ytterligare ett asynkront anrop som även detta är ett s.k. promise.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><mark>async</mark> function fetchCustomer() {</p>
<p>const url = "https://data.egyweb.se/api/company/readCustomer.php";</p>
<p>const response = <mark>await</mark> fetch(url);</p>
<p>const customers = <mark>await</mark> response.json();</p>
<p>for(const customer of customers){</p>
<p>console.log(customer.name);</p>
<p>}</p>
<p>}</p>
<p>fetchCustomer(); // kör anropet av API:et</p>
</blockquote></td>
</tr>
</tbody>
</table>

Resultatet skrivs ut i webbläsarens konsol (välj Inspektera i webbläsaren).

**Varför man skriver console.log(customer.name**) **kommer vi att behandla i nästa delmoment.**

\
-

# Moduler, export och import

I JavaScript använder man s.k. moduler för att bryta ner kod i olika filer. Moduler importeras från externa filer med nyckelordet ***import*** och exporteras med ***export***.

Moduler kan exporteras på två olika sätt. Med eller utan namn. Vid export av namngivna moduler kan flera moduler exporteras från en och samma fil. Icke namngivna moduler kan bara finnas i en fil per modul.

### Namngiven export och import\

**data.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export let <mark>data</mark> = [3, 4, 5, 6];</p>
<p>export function <mark>max</mark>(arr){</p>
<p>let max = arr[0];</p>
<p>for(let i = 1; i &lt; arr.length; i++){</p>
<p>if(max &lt; arr[i])</p>
<p>max = arr[i];</p>
<p>}</p>
<p>return max;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Import av modulerna ovan (ligger i samma katalog)

|  |
|----|
| import {<span class="mark">data</span>, <span class="mark">max</span>} from './data.js'; |

Namnen måste överensstämma i båda filerna.

### Icke namngiven export och import

Exporteras med nyckelordet ***default*** efter ***export***.

**data.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export default function <mark>max</mark>(arr){</p>
<p>let max = arr[0];</p>
<p>for(let i = 1; i &lt; arr.length; i++){</p>
<p>if(max &lt; arr[i])</p>
<p>max = arr[i];</p>
<p>}</p>
<p>return max;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Funktionen som exporteras kan vara anonym.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export default function(arr){</p>
<p>. . .</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Importen kan ske med valfritt namn på funktionen som importeras.

|                                                            |
|------------------------------------------------------------|
| import <span class="mark">maximun</span> from './data.js'; |

Här behövs inte klamrar runt namnet man importerar funktionen till.

Om man skall använda import skall script-taggen använda attributet ***type="module"***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script type="module"&gt;</p>
<p>import {data, max} from './js/data.js';</p>
<p>for(let nr of data){</p>
<p>console.log(nr);</p>
<p>}</p>
<p>console.log("Max: " + max(data));</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>
