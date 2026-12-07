# Spelprogrammering med JavaScript och html5

I det centrala innehållet läggs vikt på interaktiv grafik och ljud. Ett roligt sätt att lära sig detta är genom att skapa ett spel.

Vi kommer arbeta med canvas-elementet i html och JavaScript för att bygga upp ett enkelt spel. Vi gör ett liknande spel som i Programmering 2.

Detta moment bygger till stora delar på ett antal filmer.

|  |  |
|----|----|
| **Filmer** | **Länkar** |
| Del 1 | [<u>https://youtu.be/kmw2MtPcq7U</u>](https://youtu.be/kmw2MtPcq7U) |
| Del 2 | [<u>https://youtu.be/MmHF8cY_40Q</u>](https://youtu.be/MmHF8cY_40Q) |
| Del 3 | [<u>https://youtu.be/t7ZFo37ItxQ</u>](https://youtu.be/t7ZFo37ItxQ) |
| Del 4 | [<u>https://youtu.be/e-MUVRBjutg</u>](https://youtu.be/e-MUVRBjutg) |
| Del 5 AlienAttack i snabbversion | [<u>https://youtu.be/\_YBgQP0uGjs</u>](https://youtu.be/_YBgQP0uGjs) |

# Grundstommen till ett spel

För att visa grunderna i spelprogrammering kommer vi här titta på ett mycket enkelt exempel på ett fungerande spel.

Spelet består av en fågel på vit bakgrund som kan röra sig i 4:a riktningar m.h.a. piltangenterna.

## Spelytan, canvas

Canvas-elementet är kanske den största nyheten i html5. På en canvas, rityta, kan man skapa allt från enkla figurer till avancerade spel.

Vår html kommer i princip endast bestå av ett element, canvas-elementet. Detta är själva spelytan där all animering/grafik visas.

Skapa en ny katalog där du sparar html-filen nedan.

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
<p>&lt;<strong>script src="game.js"</strong>&gt;&lt;/<strong>script</strong>&gt;</p>
<p>&lt;<strong>title</strong>&gt;Simple Game&lt;/<strong>title</strong>&gt;</p>
<p>&lt;/<strong>head</strong>&gt;</p>
<p>&lt;<strong>body</strong>&gt;</p>
<p>&lt;<strong>h1</strong>&gt;Simple Game&lt;/<strong>h1</strong>&gt;</p>
<p>&lt;<strong>p</strong>&gt;Detta är en VIEW&lt;/<strong>p</strong>&gt;</p>
<p>&lt;<strong>canvas id="gameCanvas" width="550" height="450" style="border</strong>: 1<strong>px solid black</strong>;<strong>"</strong>&gt;</p>
<p>Din webbläsare stödjer inte HTML5 canvas tag.&lt;/<strong>canvas</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p>
<p>&lt;/<strong>html</strong>&gt;</p></td>
</tr>
</tbody>
</table>

## Spelfigur

Vårt spel kommer till en början bestå av endast en spelfigur. Spelfiguren är endast en bild.

- hämta bilderna från\
  [<u>https://drive.google.com/file/d/0BwuO1EwfSGcNeFd3bzFib0RHYVk/view?usp=sharing&resourcekey=0-3KdN0kFzwBUFMrsUmDtsRg</u>](https://drive.google.com/file/d/0BwuO1EwfSGcNeFd3bzFib0RHYVk/view?usp=sharing&resourcekey=0-3KdN0kFzwBUFMrsUmDtsRg)

- Skapa en underkatalog ***img*** och lägg in ***bird.png*** i den nyskapade katalogen ***img***.

## Spelprogrammering med JavaScript

Vi kommer först titta på struktur och bitar av kod för att lösa specifika problem. I slutet tittar vi på helheten.

JavaScript-filen kommer ligga i samma katalog som html-filen i mina exempel. Filen har jag döpt till ***game.js***.

### Ladda in bilder till spelet

Detta sker längst upp i filen.

Vi kommer ange x- och y-positionen på bilden i vår canvas-

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>// Laddar in bilder till spelet</em></p>
<p><strong>let <em>birdImg </em></strong>= <strong>new <em>Image</em></strong>();</p>
<p><em><strong>birdImg</strong></em>.<strong>src</strong> = <strong>"img/bird.png"</strong>;</p>
<p><em>// Position</em></p>
<p><strong>let <em>xPos </em></strong>= 260, <em><strong>yPos</strong></em> = 220;</p></td>
</tr>
</tbody>
</table>

### Initiera spelet med init()-funktionen

Av samma anledning som tidigare måste html-elementen först laddas in innan vi kan börja rendera vårt spel. Man kan tänka sig att vår funktion ***init()*** fungerar som main-metoden i Java. Det är här allt startar.

Först skapar vi ***tangentbordslyssnare*** när tangenter trycks ner eller släpps upp. Här anropas funktionerna ***keyDown*** och *keyup*. Dessa skapas senare.

Därefter anropas spelloppen, ***gameLoop()***. Denna har vi inte heller implementerat ännu.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>/** Körs då sidan är laddad */</em></p>
<p><strong>function</strong> <em>init</em>(){</p>
<p><em><strong>document</strong></em>.addEventListener(<strong>"keydown"</strong>, <em>keyDown</em>, <strong>false</strong>);</p>
<p><em><strong>document</strong></em>.addEventListener(<strong>"keyup"</strong>, <em>keyUp</em>, <strong>false</strong>);</p>
<p><em>gameLoop</em>();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Vi får inte glömma att skapa ett ***anrop av init() när sidan laddats in***. Detta görs lämpligen sist i filen.

|                                                   |
|---------------------------------------------------|
| ***window***.addEventListener(**"load"**,*init*); |

### Händelsehantering

Vi kommer lagra de tangenters "sifferkod" som trycks ner i en array. Tricket är att sifferkoden blir ett index till arrayen. Vi skapar helt enkelt en position i arrayen där positionen är tangentens "sifferkod". När tangenten släpps up tar vi bort från index:et från arrayen.

För att kontrollerar om en tangent trycks ner behövs enbart undersöka om den "positionen" finns i array:en.

Array:en ***keysDown*** deklareras längs upp i filen efter vår bild.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>//Lagrar tangent-händelser</em></p>
<p><strong>let <em>keysDown </em></strong>= {};</p></td>
</tr>
</tbody>
</table>

Därefter skall vi skapa funktionerna till händelsehanterarna som vi skapade i ***init()*** funktionen, keyDown och *keyUp* . Dessa placeras efter init().

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>/** Sparar undan en tangentryckning för bearbetning */</em></p>
<p><strong>function</strong> <em>keyDown</em>(e){</p>
<p><em><strong>keysDown</strong></em>[e.<strong>key</strong>] = <strong>true</strong>;</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* Tar bort händelsen när knappen släpps. Detta så inte händelsen</em></p>
<p><em>* ligger kvar och återupprepas.</em></p>
<p><em>* Fågeln skulle då flytta sig hela tiden efter ett tryck.</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>keyUp</em>(e){</p>
<p><strong>delete <em>keysDown</em></strong>[e.<strong>key</strong>];</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Spelloopen

Spellopen, ***gameLoop***, anropas sist i ***init()***. En spelloop skall uppdatera samt render ny grafik. Den kommer endast anropa två andra funktioner, ***update*** och ***render***, som vi skapar senare. En spelloop skall under hela spelets gång köra sin kod om och om igen tills spelet avslutas. I JavaScript görs detta genom att sist i gameLoop anropa sig själv med ***requestAnimationFrame***. Metoden gör att ***gameLoop*** anropas och körs när webbläsaren är redo för att rendera ny grafik

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>/** Spellopen */</em></p>
<p><strong>function</strong> <em>gameLoop</em>() {</p>
<p><em>update</em>();</p>
<p><em>render</em>();</p>
<p><em>// Bytt till requestAnimFrame istället för setInterval</em></p>
<p><em>requestAnimationFrame</em>(<strong>function</strong>() {</p>
<p><em>gameLoop</em>();</p>
<p>});</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Uppdatera spelet

I ***gameLoop*** anropas funktionen ***update()***. Den har till syfte att uppdatera spelet. I detta fall fågelns position i x- och y-led.

Vi gör detta genom att kontrollera om någon tangent är nedtryckt. Detta genom att kontrollera om tangentens kod finns som index i vår array ***keysDown***. Om så är fallet ändrar vi på fågelns position beroende på vilken tangent som är nedtryckt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>/** Uppdaterar läget på fågeln */</em></p>
<p><strong>function</strong> <em>update</em>(){</p>
<p><strong>if</strong> (<strong>'ArrowLeft'</strong> <strong>in <em>keysDown</em></strong>) { <em>// Vänster</em></p>
<p><em><strong>xPos</strong></em> -= 5;</p>
<p>}</p>
<p><strong>if</strong> (<strong>'ArrowRight'</strong> <strong>in <em>keysDown</em></strong>) { <em>// Höger</em></p>
<p><em><strong>xPos</strong></em> += 5;</p>
<p>}</p>
<p><strong>if</strong> (<strong>'ArrowUp'</strong> <strong>in <em>keysDown</em></strong>) { <em>// Upp</em></p>
<p><em><strong>yPos</strong></em> -= 5;</p>
<p>}</p>
<p><strong>if</strong> (<strong>'ArrowDown'</strong> <strong>in <em>keysDown</em></strong>) { <em>// Ner</em></p>
<p><em><strong>yPos</strong></em> += 5;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Sättet att kontroller om exempelvis ***40*** är ett index i ***keysDown*** ser lite annorlunda ut från det vi är vana med. Detta skulle kunna ersättas med

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>if</strong> (<em><strong>keysDown</strong></em>[<strong>'ArrowDown'</strong>]) { <em>// Ner</em></p>
<p><em><strong>yPos</strong></em> += 5;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Rendera grafiken

Grafiken renderas genom att

1.  Skap en referens, ***canvas***, till vårt canvas-element med ***document.getElementById***.\
    <span class="mark">**let** canvas = ***document***.getElementById(**'gameCanvas'**);\
    </span>

2.  Hämtar vår canvas grafikobjekt. M.h.a. detta objekt kan vi rendera på canvasen.\
    <span class="mark">**let** ctx = canvas.getContext( **'2d'** );\
    </span>

3.  Sparar "inställningar" för vår canvas. Ej nödvändigt i våra spel men kan komma till nytta om du går vidare i spelprogrammering.\
    <span class="mark">ctx.save();\
    </span>

4.  Fyll hela canvasen med vit bakgrundsfärg. Detta gör att föregående rendering raderas.\
    <span class="mark">ctx.**fillStyle** = **"white"**;\
    ctx.fillRect(0,0,canvas.**width**, canvas.**height**);\
    </span>

5.  Rendera vår fågel på dess x- och y-position.\
    <span class="mark">ctx.drawImage(***birdImg***, ***xPos***, ***yPos***);\
    </span>

6.  Återställer vår canvas "inställningar", se punkt 3. Denna rad är inte heller nödvändig.\
    ctx.restore();

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>/** Renderar canvasen */</em></p>
<p><strong>function</strong> <em>render</em>(){</p>
<p><strong>let</strong> canvas = <em><strong>document</strong></em>.getElementById(<strong>'gameCanvas'</strong>);</p>
<p><strong>let</strong> ctx = canvas.getContext( <strong>'2d'</strong> );</p>
<p><em>// Ser till att radera med vit bakgrund som det sedan skall ritas på</em></p>
<p>ctx.save();</p>
<p>ctx.<strong>fillStyle</strong> = <strong>"white"</strong>;</p>
<p>ctx.fillRect(0,0,canvas.<strong>width</strong>, canvas.<strong>height</strong>);</p>
<p>ctx.drawImage(<em><strong>birdImg</strong></em>, <em><strong>xPos</strong></em>, <em><strong>yPos</strong></em>);</p>
<p>ctx.restore();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### \

### Spelet i sin helhet

Här beskrivs i vilken ordning koden körs. Siffror anger i vilken ordning koden körs. Eftersom Vissa anrop sker via tangentbordet eller ständigt från gameLoop, där anges inget ordningsnummer av förklarliga skäl.

![](../.img/04-interaktiv-grafik/interaktiv-grafik-1.png)

# Kommentarer till filmerna

De flesta förändringar som du hittar här bygger på den nya standarden för EcmaScript 6 (2015).

## Film 1

I filmerna används ***e.keyCode*** för att detektera tangenter på tangentbordet med en sifferkod. Numera är detta "deprecated". I stället används ***e.key*** som returnerar tangenten som en sträng. Detta innebär vissa förändringar i film-koden. Lyckligtvis fungerar den äldre varianten fortfarande.

## Film 2 och 3

### Klassen Sprite

I filmen skapar jag en Sprite-klass enligt en äldre metod.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em><strong>/**</strong></em></p>
<p><em><strong>* Sprite-klass för spelfigurer</strong></em></p>
<p><em><strong>*</strong></em></p>
<p><em><strong>* @param x x-läget</strong></em></p>
<p><em><strong>* @param y y-läget</strong></em></p>
<p><em><strong>* @param img Bild som representerar spelfiguren</strong></em></p>
<p><em><strong>* @param speed Rörelsehastighet i px/s</strong></em></p>
<p><em><strong>*/</strong></em></p>
<p><strong>function</strong> <em>Sprite</em>(x, y, img, speed) {</p>
<p><strong>this</strong>.<strong>x</strong> = x;</p>
<p><strong>this</strong>.<strong>y</strong> = y;</p>
<p><strong>this</strong>.<strong>img</strong> = img;</p>
<p><strong>this</strong>.<strong>speed</strong> = speed;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Även om detta fungerar bör man arbeta efter den senaste standarden i JavaScript. Klassen skall då se ut som nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em><strong>/**</strong></em></p>
<p><em><strong>* Sprite-klass för spelfigurer</strong></em></p>
<p><em><strong>*/</strong></em></p>
<p><strong>class</strong> Sprite {</p>
<p><em>/**</em></p>
<p><em>* Konstruktor</em></p>
<p><em>* <strong>@param</strong> x x-läget</em></p>
<p><em>* <strong>@param</strong> y y-läget</em></p>
<p><em>* <strong>@param</strong> img Bild som representerar spelfiguren</em></p>
<p><em>* <strong>@param</strong> speed Rörelsehastighet i px/s</em></p>
<p><em>*/</em></p>
<p>constructor(x, y, img, speed){</p>
<p><strong>this</strong>.<strong>x</strong> = x;</p>
<p><strong>this</strong>.<strong>y</strong> = y;</p>
<p><strong>this</strong>.<strong>img</strong> = img;</p>
<p><strong>this</strong>.<strong>speed</strong> = speed;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Vill man skapa en **draw-metod** kan man göra detta enligt nedan. Tänk på att ändra i funktionen **render**.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em><strong>/**</strong></em></p>
<p><em><strong>* Sprite-klass för spelfigurer</strong></em></p>
<p><em><strong>*/</strong></em></p>
<p><strong>class</strong> Sprite {</p>
<p><em>/**</em></p>
<p><em>* Konstruktor</em></p>
<p><em>* <strong>@param</strong> x x-läget</em></p>
<p><em>* <strong>@param</strong> y y-läget</em></p>
<p><em>* <strong>@param</strong> img Bild som representerar spelfiguren</em></p>
<p><em>* <strong>@param</strong> speed Rörelsehastighet i px/s</em></p>
<p><em>*/</em></p>
<p>constructor(x, y, img, speed){</p>
<p><strong>this</strong>.<strong>x</strong> = x;</p>
<p><strong>this</strong>.<strong>y</strong> = y;</p>
<p><strong>this</strong>.<strong>img</strong> = img;</p>
<p><strong>this</strong>.<strong>speed</strong> = speed;</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* Renderar bilden på canvas</em></p>
<p><em>* <strong>@param</strong> ctx Canvasens grafikobjekt</em></p>
<p><em>*/</em></p>
<p>draw(ctx){</p>
<p>ctx.drawImage(<strong>this</strong>.<strong>img</strong>, <strong>this</strong>.<strong>x</strong>, <strong>this</strong>.<strong>y</strong>);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## Film 4 och 5

### Klassen Box enkel OOP

I filmen skapas en bas-klass Box som sedan används i övriga klasser. Detta är oxå gjort enligt äldre standard.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>/**</em></p>
<p><em>* För att spara kod!</em></p>
<p><em>* Gemensam för alla figurer som rör sig.</em></p>
<p><em>*</em></p>
<p><em>* <strong>@param</strong> x Läge i x-led</em></p>
<p><em>* <strong>@param</strong> y Läge i x-led</em></p>
<p><em>* <strong>@param</strong> img Figur som representerar figuren</em></p>
<p><em>* <strong>@param</strong> speed Hastigheten i px/s</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>Box</em>(x,y,img, speed){</p>
<p><strong>this</strong>.<strong>x</strong> = x;</p>
<p><strong>this</strong>.<strong>y</strong> = y;</p>
<p><strong>this</strong>.<strong>img</strong> = img;</p>
<p><strong>this</strong>.<strong>speed</strong> = speed; <em>// Hastighet i px/s</em></p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* De olika figurerna</em></p>
<p><em>*/</em></p>
<p><strong>function</strong> <em>Ship</em>(x,y,img, speed){</p>
<p><strong>this</strong>.<strong>box</strong> = <strong>new</strong> <em>Box</em>(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>shootEnabeld</strong> = <strong>true</strong>;</p>
<p>}</p>
<p><strong>function</strong> <em>Enemy</em>(x,y,img, speed){</p>
<p><strong>this</strong>.<strong>box</strong> = <strong>new</strong> <em>Box</em>(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>alive</strong> = <strong>true</strong>;</p>
<p>}</p>
<p><strong>function</strong> <em>Shot</em>(x,y,img, speed){</p>
<p><strong>this</strong>.<strong>box</strong> = <strong>new</strong> <em>Box</em>(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>action</strong> = <strong>false</strong>;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Enligt nyare standard bör vi koda enligt nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>/**</em></p>
<p><em>* För att spara kod!</em></p>
<p><em>* Gemensam för alla figurer som rör sig.</em></p>
<p><em>*</em></p>
<p><em>* <strong>@param</strong> x Läge i x-led</em></p>
<p><em>* <strong>@param</strong> y Läge i x-led</em></p>
<p><em>* <strong>@param</strong> img Figur som representerar figuren</em></p>
<p><em>* <strong>@param</strong> speed Hastigheten i px/s</em></p>
<p><em>*/</em></p>
<p><strong>class</strong> Box {</p>
<p>constructor(x,y,img, speed) {</p>
<p><strong>this</strong>.<strong>x</strong> = x;</p>
<p><strong>this</strong>.<strong>y</strong> = y;</p>
<p><strong>this</strong>.<strong>img</strong> = img;</p>
<p><strong>this</strong>.<strong>speed</strong> = speed; <em>// Hastighet i px/s</em></p>
<p>}</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* De olika figurerna</em></p>
<p><em>*/</em></p>
<p><strong>class</strong> Ship {</p>
<p>constructor(x,y,img, speed){</p>
<p><strong>this</strong>.<strong>box</strong> = <strong>new</strong> Box(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>shootEnabeld</strong> = <strong>true</strong>;</p>
<p>}</p>
<p>}</p>
<p><strong>class</strong> Enemy{</p>
<p>constructor(x,y,img, speed){</p>
<p><strong>this</strong>.<strong>box</strong> = <strong>new</strong> Box(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>alive</strong> = <strong>true</strong>;</p>
<p>}</p>
<p>}</p>
<p><strong>class</strong> Shot{</p>
<p>constructor(x,y,img, speed){</p>
<p><strong>this</strong>.<strong>box</strong> = <strong>new</strong> Box(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>action</strong> = <strong>false</strong>;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Klassen Box med arv[^1]

När vi gör om klasserna ovan kommer vi även behöva ändra i spellogiken (load.js).

Vi döper även om klassen Box till Sprite eftersom det nu blir mer passande.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>/**</em></p>
<p><em>* Gemensam för alla figurer som rör sig.</em></p>
<p><em>*</em></p>
<p><em>* <strong>@param</strong> x Läge i x-led</em></p>
<p><em>* <strong>@param</strong> y Läge i x-led</em></p>
<p><em>* <strong>@param</strong> img Figur som representerar figuren</em></p>
<p><em>* <strong>@param</strong> speed Hastigheten i px/s</em></p>
<p><em>*/</em></p>
<p><strong>class</strong> Sprite {</p>
<p>constructor(x,y,img, speed) {</p>
<p><strong>this</strong>.<strong>x</strong> = x;</p>
<p><strong>this</strong>.<strong>y</strong> = y;</p>
<p><strong>this</strong>.<strong>img</strong> = img;</p>
<p><strong>this</strong>.<strong>speed</strong> = speed; <em>// Hastighet i px/s</em></p>
<p>}</p>
<p>}</p>
<p><em>/**</em></p>
<p><em>* De olika figurerna</em></p>
<p><em>*/</em></p>
<p><strong>class</strong> Ship <strong>extends</strong> Sprite{</p>
<p>constructor(x,y,img, speed){</p>
<p><strong>super</strong>(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>shootEnabeld</strong> = <strong>true</strong>;</p>
<p>}</p>
<p>}</p>
<p><strong>class</strong> Enemy <strong>extends</strong> Sprite{</p>
<p>constructor(x,y,img, speed){</p>
<p><strong>super</strong>(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>alive</strong> = <strong>true</strong>;</p>
<p>}</p>
<p>}</p>
<p><strong>class</strong> Shot <strong>extends</strong> Sprite{</p>
<p>constructor(x,y,img, speed){</p>
<p><strong>super</strong>(x,y,img, speed);</p>
<p><strong>this</strong>.<strong>action</strong> = <strong>false</strong>;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

För att rätta i load.js är det enklast att utnyttja "Find/Replace". Sök efter ".box" och ersätt med inget, d.v.s. inget innehåll i ersätt-rutan.

[^1]: Endast om du läser Programmering 2
