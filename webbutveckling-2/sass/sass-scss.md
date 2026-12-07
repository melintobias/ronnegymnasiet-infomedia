# Varför SCSS

I det centrala innehållet för kursen står det "*Språk med stöd för variabler för att förenkla CSS-generering"*, vilket SCSS har. SCSS Skapar även en mer struktureras "css-kod", d.v.s. förenklar css-generieringen.

## SCSS, SASS eller LESS

SCSS är relativt ny och brukar ibland lite slarvigt benämnas SASS. SCSS är en vidareutveckling av SASS. Det finns även andra tekniker för detta ändamål som exempelvis LESS.

## Hur fungerar SCSS

CSS är en statisk fil som styr designen på våra sidor. Med SCSS kan vi använda variabler och funktioner/metoder för att skapa css-regler. Det går även att skriva css-reglerna på ett mer strukturerat sätt.

Nu kan inte html sidor läsa scss-filer. SCSS och SASS är så kallade **preprocessorer**. Det innebär att den scss-fil vi skapat måste först pre-processas med ett SCSS-programm till en ren css-fil som vi sedan kan länka in i vår html-sida.

## Installation av scss i VS Code

Installera paketet "Live Sass Compiler".

För att starta sass-kompileringen måste man klicka på "Watch Sass" längst ner i VS Code.

## Arbeta med SCSS/SASS

1.  Skapa nu en scss-fil med namnet ***style.scss*** med följande kod.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>$bgcolor</strong>: <strong>lightgray</strong>;<br />
<strong>$textcolor</strong>: <strong>darkblue</strong>;</p>
<p><strong>$fontsize</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>body</strong> {</p>
<p><strong>background-color</strong>: <strong>$bgcolor;</strong><br />
<strong>color</strong>: <strong>$textcolor</strong>;<br />
<strong>font-size</strong>: <strong>$fontsize</strong>;<br />
}</p></td>
</tr>
</tbody>
</table>

2.  Spara och kontrollera att filen ***style.css*** skapats korrekt. Det är denna fil som kan länkas in i html-filer. Så fort du ändrar i sass-filen och sparar kommer css-filen uppdateras med nytt innehåll.

3.  Om du skapar en index-fil i samma katalog som som ***style.scss*** så länkar du in ***style.css*** genom att skriva i head-taggen\
    \
    \<**link href="style.css" rel="stylesheet" type="text/css"**\>

## Grunderna i SCSS

|  |  |
|----|----|
| ![](sass-scss/media/image2.png) | [<u>Testa ett färdigt exempel online</u>](https://codesandbox.io/p/sandbox/frosty-currying-ng4t43?file=%2Fsrc%2Fsass%2Fstyle.scss%3A41%2C2&layout=%257B%2522sidebarPanel%2522%253A%2522EXPLORER%2522%252C%2522rootPanelGroup%2522%253A%257B%2522direction%2522%253A%2522horizontal%2522%252C%2522contentType%2522%253A%2522UNKNOWN%2522%252C%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522id%2522%253A%2522ROOT_LAYOUT%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522UNKNOWN%2522%252C%2522direction%2522%253A%2522vertical%2522%252C%2522id%2522%253A%2522clvbyfmmv00062v6fuqjaa98p%2522%252C%2522sizes%2522%253A%255B100%252C0%255D%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522EDITOR%2522%252C%2522direction%2522%253A%2522horizontal%2522%252C%2522id%2522%253A%2522EDITOR%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL%2522%252C%2522contentType%2522%253A%2522EDITOR%2522%252C%2522id%2522%253A%2522clvbyfmmu00022v6fu004gvnl%2522%257D%255D%257D%252C%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522SHELLS%2522%252C%2522direction%2522%253A%2522horizontal%2522%252C%2522id%2522%253A%2522SHELLS%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL%2522%252C%2522contentType%2522%253A%2522SHELLS%2522%252C%2522id%2522%253A%2522clvbyfmmu00032v6f5qikymh5%2522%257D%255D%252C%2522sizes%2522%253A%255B100%255D%257D%255D%257D%252C%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522DEVTOOLS%2522%252C%2522direction%2522%253A%2522vertical%2522%252C%2522id%2522%253A%2522DEVTOOLS%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL%2522%252C%2522contentType%2522%253A%2522DEVTOOLS%2522%252C%2522id%2522%253A%2522clvbyfmmu00052v6fhqlh8xd9%2522%257D%255D%252C%2522sizes%2522%253A%255B100%255D%257D%255D%252C%2522sizes%2522%253A%255B54.41406792568503%252C45.58593207431497%255D%257D%252C%2522tabbedPanels%2522%253A%257B%2522clvbyfmmu00022v6fu004gvnl%2522%253A%257B%2522tabs%2522%253A%255B%257B%2522id%2522%253A%2522clvbyfmmu00012v6f6oyd01nv%2522%252C%2522mode%2522%253A%2522permanent%2522%252C%2522type%2522%253A%2522FILE%2522%252C%2522filepath%2522%253A%2522%252Findex.html%2522%252C%2522state%2522%253A%2522IDLE%2522%257D%252C%257B%2522id%2522%253A%2522clvc2sbzn00022v6f5xjrc77e%2522%252C%2522mode%2522%253A%2522permanent%2522%252C%2522type%2522%253A%2522FILE%2522%252C%2522initialSelections%2522%253A%255B%257B%2522startLineNumber%2522%253A41%252C%2522startColumn%2522%253A2%252C%2522endLineNumber%2522%253A41%252C%2522endColumn%2522%253A2%257D%255D%252C%2522filepath%2522%253A%2522%252Fsrc%252Fsass%252Fstyle.scss%2522%252C%2522state%2522%253A%2522IDLE%2522%257D%255D%252C%2522id%2522%253A%2522clvbyfmmu00022v6fu004gvnl%2522%252C%2522activeTabId%2522%253A%2522clvc2sbzn00022v6f5xjrc77e%2522%257D%252C%2522clvbyfmmu00052v6fhqlh8xd9%2522%253A%257B%2522tabs%2522%253A%255B%257B%2522id%2522%253A%2522clvbyfmmu00042v6fy7qgmil9%2522%252C%2522mode%2522%253A%2522permanent%2522%252C%2522type%2522%253A%2522UNASSIGNED_PORT%2522%252C%2522port%2522%253A0%252C%2522path%2522%253A%2522%252F%2523%2522%257D%255D%252C%2522id%2522%253A%2522clvbyfmmu00052v6fhqlh8xd9%2522%252C%2522activeTabId%2522%253A%2522clvbyfmmu00042v6fy7qgmil9%2522%257D%252C%2522clvbyfmmu00032v6f5qikymh5%2522%253A%257B%2522tabs%2522%253A%255B%255D%252C%2522id%2522%253A%2522clvbyfmmu00032v6f5qikymh5%2522%257D%257D%252C%2522showDevtools%2522%253Atrue%252C%2522showShells%2522%253Afalse%252C%2522showSidebar%2522%253Atrue%252C%2522sidebarPanelSize%2522%253A15%257D) |

När man skriver i scss-filer går det bra att även skriva vanliga css-regler. Det går med andra ord bra att blanda css och scss.

I kursen kommer vi gå igenom grunderna i scss. Om du vill fördjupa dig i "SASS" eller SCSS kan du gå till [<u>https://sass-lang.com/guide</u>](https://sass-lang.com/guide)

Jag kommer gå igenom detta avsnitt med utgångspunkt från enkla kod-exempel.

### Variabler

Variabler namnges med \$-tecknet före. Synligheten fungerar på samma sätt som i PHP. Här har jag skapat globala variabler som fungerar till alla regler.

<table style="width:95%;">
<colgroup>
<col style="width: 95%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>$bgcolor</strong>: <strong>lightgray</strong>;<br />
<strong>$textcolor</strong>: <strong>darkblue</strong>;</p>
<p><strong>$fontsize</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>body</strong> {</p>
<p><strong>background-color</strong>: <strong>$bgcolor</strong><br />
<strong>color</strong>: <strong>$textcolor</strong>;<br />
<strong>font-size</strong>: <strong>$fontsize</strong>;<br />
}</p></td>
</tr>
</tbody>
</table>

Vinsten är om man har samma värden på flera olika ställen går det lätt att byta genom att ändra värdet på variabeln.

CSS har också stöd för variabler



:root {

--bgcolor: lightgray;

--textcolor: darkblue;

--fontsize: 1.2rem;

}

body {

background-color: var(--bgcolor);

color: var(--textcolor);

font-size: var(--fontsize);

}



### Nästlade regler

Detta gör att våra regler hålls ihop mycket bättre. Det blir enklare att se vilka regler som hör till vad

<table>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>SCSS</strong></p></td>
<td style="text-align: left;"><p>CSS</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>header</strong> {</p>
<p><strong>img</strong>{</p>
<p><strong>border</strong>: 1<strong>px solid red</strong>;</p>
<p>}</p>
<p><strong>nav</strong> {</p>
<p><strong>ul</strong> {</p>
<p><strong>li</strong> {</p>
<p><strong>display</strong>: <strong>inline-block</strong>;</p>
<p><strong>list-style-type</strong>: <strong>none</strong>;</p>
<p><strong>a</strong> {</p>
<p><strong>text-decoration</strong>: <strong>none</strong>;</p>
<p><strong>color</strong>: <strong>#0B770E</strong>;</p>
<p><strong>&amp;</strong>:<strong>hover</strong> {</p>
<p><strong>color</strong>: <strong>red</strong>;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
<td style="text-align: left;"><p><strong>header img</strong> {</p>
<p><strong>border</strong>: 1<strong>px solid red</strong>;</p>
<p>}</p>
<p><strong>header nav ul li</strong> {</p>
<p><strong>display</strong>: <strong>inline-block</strong>;</p>
<p><strong>list-style-type</strong>: <strong>none</strong>;</p>
<p>}</p>
<p><strong>header nav ul li a</strong> {</p>
<p><strong>text-decoration</strong>: <strong>none</strong>;</p>
<p><strong>color</strong>: <strong>#0B770E</strong>;</p>
<p>}</p>
<p><strong>header nav ul li a</strong>:<strong>hover</strong> {</p>
<p><strong>color</strong>: <strong>red</strong>;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Allt som tillhör header kommer nu vara samlat på ett och samma ställe. Lägg även märke till hur pseudoklasser används.

Detta är det som framförallt skapar bättre struktur.

### Arv med @extend

Om man har vissa regler som återkommer, kan man skapa en samling regler som sedan kan ärvas med nyckelordet ***@extend***.

<table>
<tbody>
<tr>
<td><p><strong>SCSS</strong></p></td>
<td><p>CSS</p></td>
</tr>
<tr>
<td><p>.<strong>basic-font</strong>{</p>
<p><strong>color</strong>: <strong>green</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>, <strong>sans-serif</strong>;</p>
<p>}</p>
<p><strong>p</strong>{</p>
<p><strong>@extend</strong> .<strong>basic-font</strong>;</p>
<p><strong>font-size</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.2<strong>rem</strong>;</p>
<p>}</p>
<p><strong>h1</strong>{</p>
<p><strong>@extend</strong> .<strong>basic-font</strong>;</p>
<p><strong>font-size</strong>: 2.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.5<strong>rem</strong> 0.4<strong>rem</strong> 0.8<strong>rem</strong> 0.4<strong>rem</strong>;</p>
<p>}</p></td>
<td><p>.<strong>basic-font</strong>, <strong>p</strong>, <strong>h1</strong> {</p>
<p><strong>color</strong>: <strong>green</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>, <strong>sans-serif</strong>;</p>
<p>}</p>
<p><strong>p</strong> {</p>
<p><strong>font-size</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.2<strong>rem</strong>;</p>
<p>}</p>
<p><strong>h1</strong> {</p>
<p><strong>font-size</strong>: 2.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.5<strong>rem</strong> 0.4<strong>rem</strong> 0.8<strong>rem</strong> 0.4<strong>rem</strong>;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Dela egenskaper med @mixin

Detta fungerar i enklaste fallet på liknande sätt som arv. Stora skillnaden med @mixin är att man även kan skicka med inparametrar som man gör till funktioner/metoder i programmering.

**Utan inparameter**

<table>
<tbody>
<tr>
<td><p><strong>SCSS</strong></p></td>
<td><p>CSS</p></td>
</tr>
<tr>
<td><p><strong>@mixin basic-font{</strong></p>
<p><strong>color: green;</strong></p>
<p><strong>font-family: Arial, Helvetica, sans-serif;</strong></p>
<p><strong>}</strong></p>
<p><strong>p{</strong></p>
<p><strong>@include basic-font;</strong></p>
<p><strong>font-size: 1.2rem;</strong></p>
<p><strong>margin: 0.2rem;</strong></p>
<p><strong>}</strong></p>
<p><strong>h1{</strong></p>
<p><strong>@include basic-font;</strong></p>
<p><strong>font-size: 2.2rem;</strong></p>
<p><strong>margin: 0.5rem 0.4rem 0.8rem 0.4rem;</strong></p>
<p><strong>}</strong></p></td>
<td><p><strong>p</strong> {</p>
<p><strong>color</strong>: <strong>green</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>, <strong>sans-serif</strong>;</p>
<p><strong>font-size</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.2<strong>rem</strong>;</p>
<p>}</p>
<p><strong>h1</strong> {</p>
<p><strong>color</strong>: <strong>green</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>, <strong>sans-serif</strong>;</p>
<p><strong>font-size</strong>: 2.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.5<strong>rem</strong> 0.4<strong>rem</strong> 0.8<strong>rem</strong> 0.4<strong>rem</strong>;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**Med inparameter**

<table>
<tbody>
<tr>
<td><p><strong>SCSS</strong></p></td>
<td><p>CSS</p></td>
</tr>
<tr>
<td><p><strong>@mixin basic-font</strong>(<strong>$color</strong>){</p>
<p><strong>color</strong>: <strong>$color</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>, <strong>sans-serif</strong>;</p>
<p>}</p>
<p><strong>p</strong>{</p>
<p><strong>@include basic-font</strong>(<strong>green</strong>);</p>
<p><strong>font-size</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.2<strong>rem</strong>;</p>
<p>}</p>
<p><strong>h1</strong>{</p>
<p><strong>@include basic-font</strong>(<strong>#aeaeae</strong>);</p>
<p><strong>font-size</strong>: 2.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.5<strong>rem</strong> 0.4<strong>rem</strong> 0.8<strong>rem</strong> 0.4<strong>rem</strong>;</p>
<p>}</p></td>
<td><p><strong>p</strong> {</p>
<p><strong>color</strong>: <strong>green</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>, <strong>sans-serif</strong>;</p>
<p><strong>font-size</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.2<strong>rem</strong>;</p>
<p>}</p>
<p><strong>h1</strong> {</p>
<p><strong>color</strong>: <strong>#aeaeae</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>, <strong>sans-serif</strong>;</p>
<p><strong>font-size</strong>: 2.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.5<strong>rem</strong> 0.4<strong>rem</strong> 0.8<strong>rem</strong> 0.4<strong>rem</strong>;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Inkludera scss filer med @import

För att få bättre struktur kan det vara bra att dela upp scss (och även css) i flera filer. Dessa filer kan importeras till en annan scssfil. Självklart kan man även importera de olika filerna direkt i html i head-taggen.

**header.scss**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>header</strong> {</p>
<p><strong>img</strong>{</p>
<p><strong>border</strong>: 1<strong>px solid red</strong>;</p>
<p>}</p>
<p><strong>nav</strong> {</p>
<p><strong>ul</strong> {</p>
<p><strong>li</strong> {</p>
<p><strong>display</strong>: <strong>inline-block</strong>;</p>
<p><strong>list-style-type</strong>: <strong>none</strong>;</p>
<p><strong>a</strong> {</p>
<p><strong>text-decoration</strong>: <strong>none</strong>;</p>
<p><strong>color</strong>: <strong>#0B770E</strong>;</p>
<p><strong>&amp;</strong>:<strong>hover</strong> {</p>
<p><strong>color</strong>: <strong>red</strong>;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Inkludera header.scss

<table>
<tbody>
<tr>
<td><p><strong>SCSS</strong></p></td>
<td><p><strong>CSS</strong></p></td>
</tr>
<tr>
<td><p><strong>@import "header";</strong></p>
<p><strong>$bgcolor: lightgray;</strong></p>
<p><strong>$textcolor: darkblue;</strong></p>
<p><strong>$fontsize: 1.2rem;</strong></p>
<p><strong>@mixin basic-font($color){</strong></p>
<p><strong>color: $color;</strong></p>
<p><strong>font-family: Arial, Helvetica, sans-serif;</strong></p>
<p><strong>}</strong></p>
<p><strong>p{</strong></p>
<p><strong>@include basic-font(green);</strong></p>
<p><strong>font-size: 1.2rem;</strong></p>
<p><strong>margin: 0.2rem;</strong></p>
<p><strong>}</strong></p>
<p><strong>h1{</strong></p>
<p><strong>@include basic-font(#aeaeae);</strong></p>
<p><strong>font-size: 2.2rem;</strong></p>
<p><strong>margin: 0.5rem 0.4rem 0.8rem 0.4rem;</strong></p>
<p><strong>}</strong></p>
<p><strong>html{</strong></p>
<p><strong>font-size: 62.5%;</strong></p>
<p><strong>}</strong></p>
<p><strong>body {</strong></p>
<p><strong>background-color: $bgcolor;</strong></p>
<p><strong>color: $textcolor;</strong></p>
<p><strong>font-size: $fontsize;</strong></p>
<p><strong>}</strong></p></td>
<td><p><strong>header img</strong> {</p>
<p><strong>border</strong>: 1<strong>px solid red</strong>;</p>
<p>}</p>
<p><strong>header nav ul li</strong> {</p>
<p><strong>display</strong>: <strong>inline-block</strong>;</p>
<p><strong>list-style-type</strong>: <strong>none</strong>; }</p>
<p><strong>header nav ul li a</strong> {</p>
<p><strong>text-decoration</strong>: <strong>none</strong>;</p>
<p><strong>color</strong>: <strong>#0B770E</strong>; }</p>
<p><strong>header nav ul li a</strong>:<strong>hover</strong> {</p>
<p><strong>color</strong>: <strong>red</strong>; }</p>
<p><strong>p</strong> {</p>
<p><strong>color</strong>: <strong>green</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>,</p>
<p><strong>sans-serif</strong>;</p>
<p><strong>font-size</strong>: 1.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.2<strong>rem</strong>; }</p>
<p><strong>h1</strong> {</p>
<p><strong>color</strong>: <strong>#aeaeae</strong>;</p>
<p><strong>font-family</strong>: <strong>Arial</strong>, <strong>Helvetica</strong>,</p>
<p><strong>sans-serif</strong>;</p>
<p><strong>font-size</strong>: 2.2<strong>rem</strong>;</p>
<p><strong>margin</strong>: 0.5<strong>rem</strong> 0.4<strong>rem</strong> 0.8<strong>rem</strong> 0.4<strong>rem</strong>; }</p>
<p><strong>html</strong> {</p>
<p><strong>font-size</strong>: 62.5%; }</p>
<p><strong>body</strong> {</p>
<p><strong>background-color</strong>: <strong>lightgray</strong>;</p>
<p><strong>color</strong>: <strong>darkblue</strong>;</p>
<p><strong>font-size</strong>: 1.2<strong>rem</strong>; }</p></td>
</tr>
</tbody>
</table>
