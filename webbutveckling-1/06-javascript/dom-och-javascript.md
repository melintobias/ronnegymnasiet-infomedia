**DOM** är en förkortning av Dokument Objekt Modellen och definierar objekt och egenskaper för alla html element. DOM är standardiserat av [<u>W3C</u>](https://www.w3.org/).

När webbläsaren läser in en html-sida så skapar den en dokumentobjektmodell av sidan i form av en trädstruktur.

<table style="width:96%;">
<colgroup>
<col style="width: 45%" />
<col style="width: 51%" />
</colgroup>
<tbody>
<tr>
<td><p><em>&lt;!DOCTYPE html&gt;</em></p>
<p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;title&gt;</strong></p>
<p>JavaScript och DOM</p>
<p><strong>&lt;/title&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Rubrik 1<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite text i ett stycke<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite mer text<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
<td><p><img src="../.img/06-javascript/dom-och-javascript-1.png" /></p></td>
</tr>
</tbody>
</table>

**\
JavaScript** är ett klientskriptspråk, detta innebär att webbläsaren exekverar programmet. Med JavaScript kan man dynamiskt påverka dokumentobjektens olika egenskaper samt avläsa händelse som “musklick”. JavaScript är en dialekt av det standardiserade språket ***ECMAScript**.* <span class="mark"></span>

<span class="mark">Se filmen "[<u>JavaScript och DOM Introduktion</u>](https://youtu.be/BuRAzVTySSs)".</span>

***<span class="mark">Syftet med detta moment är endast att ge en orientering på hur JavaScript kan användas och fungerar.</span>***

# 1 Funktioner/Metoder [![](../.img/06-javascript/dom-och-javascript-2.png)](https://youtu.be/cGwtrT4RTlE)

I JavaScript används funktioner, ***function***. Funktioners motsvarighet i Java heter ***metoder*** och fungerar på samma sätt. Kod som skrivs inuti en funktion körs endast då den anropas. Funktioner kan även ta emot parametrar och returnera värden.

Nedan följer 3 exempel med funktioner och hur dessa anropas. För att se hur dessa funktioner implementeras i praktiken kan ni se i filmen "[<u>Praktisk JavaScript 1</u>](https://youtu.be/cGwtrT4RTlE)" i planeringen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>/**</em></p>
<p><em>* funktion som skriver ut ett namn</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>printMyName</em>(){</p>
<p><em><strong>document</strong></em>.write(<strong>"Henrik Bygren"</strong>);</p>
<p>}</p>
<p><em>printMyName</em>(); <em>// funktionen printName anropas</em></p></td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>/**</em></p>
<p><em>* funktion som skriver ut ett namn</em></p>
<p><em>* tar emot parametern name</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>printName</em>(name){</p>
<p><em><strong>document</strong></em>.write(name + <strong>"&lt;br&gt;"</strong>);</p>
<p>}</p>
<p><em>printName</em>(<strong>"Lisa Larsson"</strong>); <em>// funktionen printName anropas</em></p></td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>/**</em></p>
<p><em>* funktion som adderar två tal och returnerar summan</em></p>
<p><em>* tar emot parametrarna t1 och t2.</em></p>
<p><em>* Dessa summeras och returneras</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>add</em>(t1, t2){</p>
<p><strong>let</strong> sum = t1 + t2;</p>
<p><strong>return</strong> sum;</p>
<p>}</p>
<p><em>// anropar funktionen add med talen 4 och 3</em></p>
<p><em>// resultatet sparas i variabeln summa.</em></p>
<p><strong>let <em>summa </em></strong>= <em>add</em>(4, 3);</p>
<p><em><strong>document</strong></em>.write(<em><strong>summa</strong></em>); <em>// skriver ut summan av talen 4 och 3.</em></p></td>
</tr>
</tbody>
</table>

# 2 JavaScript som påverkar DOM-objekt [![](../.img/06-javascript/dom-och-javascript-2.png)](https://youtu.be/Q_q3p4p-Ywg)

JavaScript kan infogas på samma sätt som css i ett html-dokument. Bäst är liksom *css* att läsa in koden från en separat fil i *head-taggen*.

Skapa ett nytt projekt eller katalog där du gör tester. Skapa en fil ***index.html***, om fantasin tryter så kopiera koden från färstasidan med följande tillägg i *head*. Se dock till att ha minst två p-element.

|                                               |
|:----------------------------------------------|
| **\<script** src="script.js"**\>\</script\>** |

## 2.1 Ändra ett elements innehåll

Skapa nu filen ***script.js*** med följande innehåll

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>function</strong> init<strong>(){</strong></p>
<p>document<strong>.</strong>getElementsByTagName<strong>(</strong>'p'<strong>)[0].</strong>innerHTML <strong>=</strong>"Punkt saknades..."<strong>;</strong></p>
<p><strong>}</strong></p>
<p>window<strong>.</strong>onload <strong>=</strong> init<strong>;</strong></p></td>
</tr>
</tbody>
</table>

Först skapar vi en funktion med namnet ***init***. Sista raden är viktig, då den ser till att anropa funktionen *init* då hela sidan är laddad av webbläsaren. Detta är viktigt eftersom vi inte kan påverka sidan innan alla html-element är inlästa (laddade).

I funktionen init skriver vi

|  |
|----|
| document**.**getElementsByTagName**(**'p'**)\[0\].**innerHTML **=**"Punkt saknades..."**;** |

Denna rad hämtar alla p-element och ändrar 1:a p-elementets innehåll till “Punkt saknades…". Där av **\[0\]** som talar om att det är det första p-elementet.

Ändra till **\[1\]** på samma rad. Vad händer, och varför?

Vanligt är att man ger de element man vill påverka ett index, ***id***. Sätt ett *id* på valfritt element. Jag väljer första p-taggen och sätter *id = “p1”*.

|                                                         |
|:--------------------------------------------------------|
| **\<p** id = 'p1'**\>**Lite text i ett stycke**\</p\>** |

För att ändra innehållet på p-elementet med *id=p1* skriver vi

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>function</strong> init<strong>(){</strong></p>
<p>document<strong>.</strong>getElementById<strong>(</strong>'p1'<strong>).</strong>innerHTML <strong>=</strong>"Punkt saknades..."<strong>;</strong></p>
<p><strong>}</strong></p>
<p>window<strong>.</strong>onload <strong>=</strong> init<strong>;</strong></p></td>
</tr>
</tbody>
</table>

I och med att ett ***id*** endast kan förekomma en gång till endast ett element så returneras objektet direkt och inte i en array.

## 2.2 Ändra ett elements stilmall

Det är möjligt att ändra ett elements stilmall m.h.a. JavaScript.

Skriv in följande i funktionen *init*

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>document<strong>.</strong>getElementById<strong>(</strong>"p1"<strong>).</strong>style<strong>.</strong>color <strong>=</strong> "Red"<strong>;</strong></p>
<p>document<strong>.</strong>getElementById<strong>(</strong>"p1"<strong>).</strong>style<strong>.</strong>background <strong>=</strong> "Green"<strong>;</strong></p>
<p>document<strong>.</strong>getElementById<strong>(</strong>"p1"<strong>).</strong>style<strong>.</strong>fontFamily <strong>=</strong> "Arial"<strong>;</strong></p>
<p>document<strong>.</strong>getElementsByTagName<strong>(</strong>"h1"<strong>)[0].</strong>style<strong>.</strong>fontSize <strong>=</strong> "small" <strong>;</strong></p></td>
</tr>
</tbody>
</table>

och testa sidan.

För att slippa skriva ***document.getElementById("p1")*** flera gånger kan man referera till elementet med en variabel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>let</strong> element <strong>=</strong> document<strong>.</strong>getElementById<strong>(</strong>"p1"<strong>);<br />
</strong></p>
<p>element<strong>.</strong>style<strong>.</strong>color <strong>=</strong> "Red"<strong>;</strong></p>
<p>element<strong>.</strong>style<strong>.</strong>background <strong>=</strong> "Green"<strong>;</strong></p>
<p>element<strong>.</strong>style<strong>.</strong>fontFamily <strong>=</strong> "Arial"<strong>;</strong></p></td>
</tr>
</tbody>
</table>

# 3 Händelselyssnare till DOM-objekt [![](../.img/06-javascript/dom-och-javascript-2.png)](https://youtu.be/7TFl8qlUtuE)

Till alla DOM-objekt går det att trigga händelse som utlöses beroende på vad som sker. Fram tills nu har vi kunnat utlösa en händelse, vid klick på länk, då en ny sida visas.

## 3.1 Olika typer av händelser

Nedan beskrivs några händelser

|              |                                |
|--------------|--------------------------------|
| **Attribut** | **Händelse**                   |
| click        | Musklick                       |
| dblclick     | Dubbelklick med musen          |
| keydown      | En knapp trycks ned            |
| keyup        | En knapp släpps upp            |
| submit       | När ett formulär skall skickas |
| mouseover    | Muspekaren går över objektet   |
| mouseleave   | Muspekaren lämnar objektet     |
| load         | Objektet har laddats           |

## 3.2 Skapa en händelsehanterare

Jag visar detta med några enkla exempel.

### 3.2.1 Händelsen onclick

Jag skapar ett program som ändrar textfärgen på elementet med id=’p1’ när man klickar på rubriken (id=’h1’). Lägg till *id=’h1’* på rubriken som skall utlösa händelsen.

**script.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>function</strong> init<strong>(){</strong></p>
<p>document<strong>.</strong>getElementById<strong>(</strong>"h1"<strong>).</strong>onclick <strong>=</strong> click<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>function</strong> click<strong>(){</strong></p>
<p>document<strong>.</strong>getElementById<strong>(</strong>"p1"<strong>).</strong>style<strong>.</strong>color <strong>=</strong> "Red"<strong>;</strong></p>
<p><strong>}</strong></p>
<p>window<strong>.</strong>onload <strong>=</strong> init<strong>;</strong></p></td>
</tr>
</tbody>
</table>

Längst ner hittar vi, window**.**onload **=** init, som också är en händelselyssnare. Här anges att funktionen *init* skall “köras” när sidan laddats klart (DOM-trädet).

I funktionen *init* skapar vi sedan händelsehanteraren för rubriken med id=’h1’ när händelsen “onclick” inträffar. Här anges också att funktionen “click” skall anropas vid klick-händelser.

### 3.2.2 Dynamisk meny

I momentet “Responsiv Webbdesign” skapade vi en meny som doldes för skärmar med låg upplösning. För att visa menyn “hovrade” man musen över en knapp. Detta skapade vi med hjälp av en lösning med *hover* i *css*.

Jag kommer visa en avskalad variant där en meny blir synlig då man klickar på en knapp och döljs nästa gång man klickar på knappen.

**index.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>&lt;!DOCTYPE html&gt;</em></p>
<p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;title&gt;</strong></p>
<p>JavaScript och DOM</p>
<p><strong>&lt;/title&gt;</strong></p>
<p><strong>&lt;link</strong> rel="stylesheet" href="css/styleSheet.css"<strong>&gt;</strong></p>
<p><strong>&lt;script</strong> src="script.js"<strong>&gt;&lt;/script&gt;</strong></p>
<p><strong>&lt;meta</strong> charset="utf-8"<strong>&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;header&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Dynamisk meny<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;h2&gt;</strong>Exempel 1<strong>&lt;/h2&gt;</strong></p>
<p><strong>&lt;nav&gt;</strong></p>
<p><strong>&lt;a</strong> id="topMenuButton" href="#"<strong>&gt;</strong>☰<strong>&lt;/a&gt;</strong></p>
<p><strong>&lt;ul</strong> id="topMenu"<strong>&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Hem<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>HTML<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>CSS<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Responsiv Webbdesign<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Mobile First<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Desktop First<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Kontakt<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;/ul&gt;</strong></p>
<p><strong>&lt;/nav&gt;</strong></p>
<p><strong>&lt;/header&gt;</strong></p>
<p><strong>&lt;main&gt;</strong></p>
<p><strong>&lt;section&gt;</strong></p>
<p><strong>&lt;img</strong> src="maskin.png" id = "largeImg" alt="Porträtt Henrik"<strong>&gt;</strong></p>
<p><strong>&lt;/section&gt;</strong></p>
<p><strong>&lt;/main&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
</tr>
</tbody>
</table>

**css/styleSheet.css**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>html</strong> <strong>{</strong></p>
<p><strong>font-size:</strong> <strong>62.5%;</strong></p>
<p><strong>}</strong></p>
<p><strong>body{</strong></p>
<p><strong>font-size:</strong> <strong>1.2</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>header</strong> <strong>nav</strong> <strong>ul{</strong></p>
<p><strong>display:</strong> <strong>none;</strong></p>
<p><strong>position:</strong> <strong>absolute;</strong></p>
<p><strong>padding:</strong> <strong>0;</strong></p>
<p><strong>}</strong></p>
<p><strong>header</strong> <strong>nav</strong> <strong>ul</strong> <strong>li{</strong></p>
<p><strong>list-style-type:</strong> <strong>none;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

**script.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>let showMenue = true;</strong></p>
<p><strong>function init(){</strong></p>
<p><strong>document.getElementById('topMenuButton').onclick = showHideMenu</strong></p>
<p><strong>}</strong></p>
<p><strong>function showHideMenu(e){</strong></p>
<p><strong>let element = document.getElementById('topMenu');</strong></p>
<p><strong>if(showMenue){</strong></p>
<p><strong>element.style.display ="block";</strong></p>
<p><strong>}else{</strong></p>
<p><strong>element.style.display ="none";</strong></p>
<p><strong>}</strong></p>
<p><strong>showMenue = !showMenue; <em>// byter tillstånd</em></strong></p>
<p><strong>}</strong></p>
<p><strong>window.onload = init;</strong></p></td>
</tr>
</tbody>
</table>

I css-filen är *ul* satt till att inte visas(**display:** **none**). Övrigt i css- och index-filen kommenterar jag inte, utan går direkt in på JavaScript-filen.

Överst deklareras en variabel ***showMenue*** med värdet *true*. Denna variabel håller koll på om menyn skall visas eller döljas.

|                           |
|---------------------------|
| **let showMenue = true;** |

Längst ner anges att funktionen ***init*** skall anropas när sidan har lästs in av webbläsaren.

|                           |
|---------------------------|
| **window.onload = init;** |

Funktionen *init* skapar en händelselyssnare till “knappen” med ***id=”topMenuButton”***. Här anges att funktionen ***showHideMenu*** skall anropas då man klickar på “knappen”.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function init(){</strong></p>
<p><strong>document.getElementById('topMenuButton').onclick = showHideMenu</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Vad händer då i funktionen ***showHideMenu***? Jo, här skapar vi en referens till vår lista (*ul*) med variabeln *element*. I *if-satsen* kontrollerar vi om variabeln ***showMenue*** är *true* eller *false*. Därefter bestäms om vår *ul* skall visas eller inte. Sist så byter ***showMenue*** sitt värde.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function showHideMenu(e){</strong></p>
<p><strong>let element = document.getElementById('topMenu');</strong></p>
<p><strong>if(showMenue){</strong></p>
<p><strong>element.style.display ="block";</strong></p>
<p><strong>}else{</strong></p>
<p><strong>element.style.display ="none";</strong></p>
<p><strong>}</strong></p>
<p><strong>showMenue = !showMenue; <em>// byter tillstånd</em></strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### 3.2.3 Bildvisare\* [![](../.img/06-javascript/dom-och-javascript-2.png)](https://youtu.be/GZfYuJ4o-n0)

Här visar jag en enkel bildvisare. När musen “hovrar” över de små bilderna (thumbs) visas dessa i bildvisaren ovanför. Skapa png-bilder med unika namn. De små bilderna skall ha samma namn som de stora men avslutas med “\_thumb.png”.

![](../.img/06-javascript/dom-och-javascript-1.png)

**index.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em><strong>&lt;!DOCTYPE html&gt;</strong></em></p>
<p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;meta charset="utf-8"&gt;</strong></p>
<p><strong>&lt;title&gt;Bildvisare&lt;/title&gt;</strong></p>
<p><strong>&lt;script src="script.js"&gt;&lt;/script&gt;</strong></p>
<p><strong>&lt;link rel="stylesheet" href="css/styleSheet.css"&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;header&gt;</strong></p>
<p><strong>&lt;h1&gt;Bildvisare&lt;/h1&gt;</strong></p>
<p><strong>&lt;/header&gt;</strong></p>
<p><strong>&lt;main&gt;</strong></p>
<p><strong>&lt;section id="imgViewer"&gt;</strong></p>
<p><strong>&lt;img src="images/maskin.png" id="largeImg" alt="Bildbehållare för bilderna i galleriet"&gt;</strong></p>
<p><strong>&lt;ul id="thumbs"&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;img src="images/maskin_thumb.png" alt="Turingmaskinen"&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;img src="images/HenrikBygren_thumb.png" alt="Bild på Henrik Bygren"&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;/ul&gt;</strong></p>
<p><strong>&lt;/section&gt;</strong></p>
<p><strong>&lt;/main&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
</tr>
</tbody>
</table>

**\
css/styleSheet.css**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>ul#thumbs{</strong></p>
<p><strong>padding: 0;</strong></p>
<p><strong>}</strong></p>
<p><strong>ul#thumbs li{</strong></p>
<p><strong>list-style-type: none;</strong></p>
<p><strong>display: inline-block;</strong></p>
<p><strong>border: 2px solid grey;</strong></p>
<p><strong>}</strong></p>
<p><strong>ul#thumbs li img{</strong></p>
<p><strong>display:block; <em>/** tar bort utrymmet i botten på bilden */</em></strong></p>
<p><strong>}</strong></p>
<p><strong>#largeImg{</strong></p>
<p><strong>border: 2px solid grey;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

**\**

**script.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function init(){</strong></p>
<p><strong>let element = document.getElementById('thumbs');</strong></p>
<p><strong>let imgList = element.getElementsByTagName('img');</strong></p>
<p><strong>for(let i = 0; i &lt;imgList.length; i++){</strong></p>
<p><strong>imgList[i].onmouseover = overImg;</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p>
<p><strong>function overImg(e){</strong></p>
<p><strong>let element = document.getElementById('largeImg');</strong></p>
<p><strong>let imgName = e.target.src.split("_")[0] + ".png";</strong></p>
<p><strong>element.src = imgName;</strong></p>
<p><strong>}</strong></p>
<p><strong>window.onload = init;</strong></p></td>
</tr>
</tbody>
</table>

Vi studerar filen ***script.js*** och börjar med funktionen ***init***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function init(){</strong></p>
<p><strong>let element = document.getElementById('thumbs');</strong></p>
<p><strong>let imgList = element.getElementsByTagName('img');</strong></p>
<p><strong>for(let i = 0; i &lt;imgList.length; i++){</strong></p>
<p><strong>imgList[i].onmouseover = overImg;</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Först skapas en referens, *element*, till DOM-objektet med id=”thumbs”. Detta är ett *ul*-element som. innehåller två listobjekt med varsin bild. ![](../.img/06-javascript/dom-och-javascript-1.png)

På den andra raden skapas en array, *imgList*, med alla bilder som finns i vår *ul* med *id=”thumbs”*.

Eftersom vi endast letar efter bilder i vår *ul* med *id=”thumbs”* så kan vi ha andra bilder på webbsidan utan att dessa läses in.

I for-loopen tilldelas varje bild en *händeselyssnare* för “*hover*”, då kommer funktionen ***overImg*** att anropas.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function overImg(e){</strong></p>
<p><strong>let element = document.getElementById('largeImg');</strong></p>
<p><strong>let imgName = e.target.src.split("_")[0] + ".png";</strong></p>
<p><strong>element.src = imgName;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

I funktionen ***overImg*** skapas en referens, ***element***, till vår stora bild med *id=”largeImg”*.

Rad två är lite mer komplicerad. Funktionens inparameter ***e*** kan vi använda för att få tag på det objekt som aktiverade händelsen, ***e.target***. Med **e.target.src.split("\_")\[0\]** delar vi upp namnet på sökvägen till bilden där “\_” är delaren. Första delen, position 0, blir då “images/maskin”. Därefter lägger vi till “.png”. Nu har vi sökvägen till motsvarande stor bild.

På sista raden byter vi till den nya bilden (largeImg) med informationen vi plockade fram ovan.

# 4 Formulär och JavaScript [![](../.img/06-javascript/dom-och-javascript-2.png)](https://youtu.be/fVACfq265L4)

Formulär används i html för att låta en användare mata in uppgifter. Förmågan att hantera uppgifter från formulär ligger utanför denna kurs. Detta kommer behandlas i kurserna Webbserverprogrammering 1 och Webbutveckling 2. Men, som Webbutvecklare bör man dock kunna skapa formulär med html och css.

## 4.1 Enkel kalkylator

### 4.1.1 Formuläret

Ett formulär avgränsas med taggarna

|                            |
|----------------------------|
| **\<form\> och \</form\>** |

Inuti formuläret kan man ha ett antal olika inmatningsrutor. Dessa är för tal. Finns även för text (**type="text"**).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;input type="number" id="x"&gt;</strong></p>
<p><strong>&lt;input type="number" id="y"&gt;</strong></p></td>
</tr>
</tbody>
</table>

Ett antal inmatningsrutor som hör ihop i ett formulär kan grupperas med elementet ***fieldset***. Här kan man även ange en rubrik för dessa med elementet ***legend***. Dessa element kan utelämnas.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;form id = "calcForm"&gt;</strong></p>
<p><strong>&lt;fieldset&gt;</strong></p>
<p><strong>&lt;legend&gt;Kalkylator&lt;/legend&gt;</strong></p>
<p><strong>&lt;input type="number" id="x"&gt; +</strong></p>
<p><strong>&lt;input type="number" id="y"&gt; =</strong></p>
<p><strong>&lt;output id="sum"&gt;&lt;/output&gt;</strong></p>
<p><strong>&lt;/fieldset&gt;</strong></p>
<p><strong>&lt;/form&gt;</strong></p></td>
</tr>
</tbody>
</table>

Här representerar elementet ***output*** resultatet av en beräkning.

### 4.1.2 JavaScript till vårt formulär

Vi kommer skapa en händelse för när något skrivs in i formulärets inmatningsrutor. Detta gör att beräkningen sker så fort något nytt börjar skrivas in i något av formulärets inmatningsrutor. Vi kommer endast beräkna summan av de två talen som skrivs in.

**script.js**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>function init(){</strong></p>
<p><strong>document.getElementById('calcForm').oninput = calc;</strong></p>
<p><strong>}</strong></p>
<p><strong>function calc(){</strong></p>
<p><strong>let x = document.getElementById('x').value;</strong></p>
<p><strong>let y = document.getElementById('y').value;</strong></p>
<p><strong>let sum = x + y;</strong></p>
<p><strong>document.getElementById('sum').value = sum;</strong></p>
<p><strong>}</strong></p>
<p><strong>window.onload = init;</strong></p></td>
</tr>
</tbody>
</table>
