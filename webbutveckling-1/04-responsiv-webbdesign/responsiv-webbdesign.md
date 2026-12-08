**Responsiv webbdesign handlar om att en webbplats skall visas på ett så tydligt och bra sätt som möjligt oberoende vilken bildskärm eller webbläsare besökaren använder. Framför allt så behöver vi kunna visa sidan på en surfplatta, mobil eller en ny dator med högupplöst skärm. Detta <span class="mark">utan att funktionaliteten och användarvänligheten av sidan nämnvärt försämras.</span>**

# 1 Responsiva tekniker

Tekniken bygger ofta på begreppet *fluid grid*. Detta så att webbplatsen enkel kan förändras beroende på användarens skärmbredd. Beroende på skärmbredden tillåter man olika antal kolumner som innehållet presenteras på.

Centralt begrepp i responsiv webbdesign är *mobile first* och *content first*. Dessa för att först skapa en sida som fungerar på en mobiltelefon och där innehållet är prioriterat.

## 1.1 Fluid-grid![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-1.png)

Denna teknik bygger på att man delar in “sidan” i ett antal lika stora kolumner Nedan visas hur sidan delas upp i 12 kolumner. Sektionerna tar upp olika många kolumner beroende på skärmens upplösning.

Skärmupplösning \< 768 px. DEFAULT typ Mobil

<table style="width:75%;">
<colgroup>
<col style="width: 4%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><p>1</p></td>
<td style="text-align: center;"><p>2</p></td>
<td style="text-align: center;"><p>3</p></td>
<td style="text-align: center;"><p>4</p></td>
<td style="text-align: center;"><p>5</p></td>
<td style="text-align: center;"><p>6</p></td>
<td style="text-align: center;"><p>7</p></td>
<td style="text-align: center;"><p>8</p></td>
<td style="text-align: center;"><p>9</p></td>
<td style="text-align: center;"><p>10</p></td>
<td style="text-align: center;"><p>11</p></td>
<td style="text-align: center;"><p>12</p></td>
</tr>
<tr>
<td colspan="12" style="text-align: center;"><p><strong>Sektion 1</strong></p>
<p>Upptar 12 kolumner</p></td>
</tr>
<tr>
<td colspan="12" style="text-align: center;"></td>
</tr>
<tr>
<td colspan="12" style="text-align: center;"><p><strong>Sektion 2</strong></p>
<p>Upptar 12 kolumner</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>1</p></td>
<td style="text-align: center;"><p>2</p></td>
<td style="text-align: center;"><p>3</p></td>
<td style="text-align: center;"><p>4</p></td>
<td style="text-align: center;"><p>5</p></td>
<td style="text-align: center;"><p>6</p></td>
<td style="text-align: center;"><p>7</p></td>
<td style="text-align: center;"><p>8</p></td>
<td style="text-align: center;"><p>9</p></td>
<td style="text-align: center;"><p>10</p></td>
<td style="text-align: center;"><p>11</p></td>
<td style="text-align: center;"><p>12</p></td>
</tr>
</tbody>
</table>

Skärmupplösning ≥ 768 px. Typ läsplatta eller större

<table style="width:83%;">
<colgroup>
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><p>1</p></td>
<td style="text-align: center;"><p>2</p></td>
<td style="text-align: center;"><p>3</p></td>
<td style="text-align: center;"><p>4</p></td>
<td style="text-align: center;"><p>5</p></td>
<td style="text-align: center;"><p>6</p></td>
<td style="text-align: center;"><p>7</p></td>
<td style="text-align: center;"><p>8</p></td>
<td style="text-align: center;"><p>9</p></td>
<td style="text-align: center;"><p>10</p></td>
<td style="text-align: center;"><p>11</p></td>
<td style="text-align: center;"><p>12</p></td>
</tr>
<tr>
<td colspan="4" style="text-align: center;"><p><strong>Sektion 1</strong></p>
<p>Upptar 4 kolumner</p></td>
<td colspan="8" style="text-align: center;"><p><strong>Sektion 2</strong></p>
<p>Upptar 8 kolumner</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>1</p></td>
<td style="text-align: center;"><p>2</p></td>
<td style="text-align: center;"><p>3</p></td>
<td style="text-align: center;"><p>4</p></td>
<td style="text-align: center;"><p>5</p></td>
<td style="text-align: center;"><p>6</p></td>
<td style="text-align: center;"><p>7</p></td>
<td style="text-align: center;"><p>8</p></td>
<td style="text-align: center;"><p>9</p></td>
<td style="text-align: center;"><p>10</p></td>
<td style="text-align: center;"><p>11</p></td>
<td style="text-align: center;"><p>12</p></td>
</tr>
</tbody>
</table>

Skärmupplösning ≥ 980 px. Typ lågupplöst datorskärm eller större.

<table style="width:99%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 6%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><p>1</p></td>
<td style="text-align: center;"><p>2</p></td>
<td style="text-align: center;"><p>3</p></td>
<td style="text-align: center;"><p>4</p></td>
<td style="text-align: center;"><p>5</p></td>
<td style="text-align: center;"><p>6</p></td>
<td style="text-align: center;"><p>7</p></td>
<td style="text-align: center;"><p>8</p></td>
<td style="text-align: center;"><p>9</p></td>
<td style="text-align: center;"><p>10</p></td>
<td style="text-align: center;"><p>11</p></td>
<td style="text-align: center;"><p>12</p></td>
</tr>
<tr>
<td colspan="3" style="text-align: center;"><p><strong>Sektion 1</strong></p>
<p>Upptar 3 kolumner</p></td>
<td colspan="9" style="text-align: center;"><p><strong>Sektion 2</strong></p>
<p>Upptar 9 kolumner</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>1</p></td>
<td style="text-align: center;"><p>2</p></td>
<td style="text-align: center;"><p>3</p></td>
<td style="text-align: center;"><p>4</p></td>
<td style="text-align: center;"><p>5</p></td>
<td style="text-align: center;"><p>6</p></td>
<td style="text-align: center;"><p>7</p></td>
<td style="text-align: center;"><p>8</p></td>
<td style="text-align: center;"><p>9</p></td>
<td style="text-align: center;"><p>10</p></td>
<td style="text-align: center;"><p>11</p></td>
<td style="text-align: center;"><p>12</p></td>
</tr>
</tbody>
</table>

När sidan planeras formger man olika objekt så att dessa upptar olika antal kolumner beroende på skärmupplösning. Grid betyder rutnät. När man designar sin sida kan det vara bra att utgå från ett rutnät där man placerar in sina olika objekt. Detta kan med fördel göras för hand med papper och penna eller i ett enkelt ritprogram. Rutnätet skulle kunna se ut som nedan

|       |       |       |       |       |       |       |       |       |        |        |        |
|:-----:|:-----:|:-----:|:-----:|:-----:|:-----:|:-----:|:-----:|:-----:|:------:|:------:|:------:|
| **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** | **9** | **10** | **11** | **12** |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
|       |       |       |       |       |       |       |       |       |        |        |        |
| **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** | **9** | **10** | **11** | **12** |

Bilden bör naturligtvis ha betydligt fler rader. Men jag har skalat bort dessa p.g.a. platsbrist. Det kan dessutom vara lämpligt att lägga in marginaler mellan rutorna.

Det är sedan i css-filen som kolumner skapas för olika skärmar.

## 1.2 Mobile-first[^1]

<span class="mark">Mobile first innebär att du startar designprocessen genom att designa för mobilen. När detta är gjort, är det enkelt ändra designen för enheter met högre skärmupplösning och prestanda.\
\
Tanken är att om du begränsar dig till mobila enheter med små skärmar, kommer du bli tvungen att fatta beslut om vad som verkligen är viktigt, och var fokus skall ligga. Genom att göra detta, kommer du tvingas fatta beslut som du inte skulle behöva göra som när man utformar för en desktopskärm. Resultatet blir oftast en renare och mer användbar design.\
\
Det är lättare att översätta en mobile-first design till en desktop, men oftast oerhört svårt att översätta en desktop-first design till mobilen.</span>

## 1.3 Desktop first

Vid Desktop-first utgår man från en desktopskärm i designprocessen.

Enligt vad jag skrivit ovan ovan borde jag skippa detta avsnitt. Det är dock inte alla som anser att mobile-first är den ultimata designprocessen.

### När och varför bör man använda denna designmetod

- För att skapa en mer kreativ design av webbplatsen.

- Vissa sidor besöks oftast eller används mestadels av desktop-datorer. Till exempel så är det vanligt att användare kollar intressanta produkter på mobilen men handlar från sin desktop-dator.

## 1.4 Designa för olika enheter

När man planerar sin design av en ny webbplats brukar man utgå från 12, 16 eller 24 kolumner. Enklast är att arbeta med papper och penna eller ett enkelt ritprogram (fungerar naturligtvis även med avancerade ritprogram). Se till att ha ett rutnät med de antal kolumner som skall användas för webbplatsens design.

Det finns mängder med mallar på Internet i olika format. Jag har skapat några enkla varianter med 12 kolumner.

![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-2.png) [<u>Desktop, 12 kolumner</u>](https://docs.google.com/document/d/1j06KxkfDFmIPpYYdo8oVZsz8WRcTpIHZAYa4pCeCK9I/edit?usp=sharing)

![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-2.png) [<u>Padda och Mobil, 12 kolumner (2 sidor)</u>](https://docs.google.com/document/d/1iIolSeJPnyAjaD0-msO6VfyJRXnr4r_y_CC5k-XHn1I/edit?usp=sharing)

![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-3.png) ![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-4.png)\
Desktop Läsplatta/Padda

## 1.5 CSS-grid

**CSS-grid** är en relativt ny teknik för att dela in en sida eller delar av sidan i ett rutmönster. Tekniken är mycket kraftfull och kan användas till mycket vad gäller utformning av sidor. Jag kommer utnyttja CSS-grid för att visa hur ***fluid-grid-tekniken*** fungerar vid responsiv webbdesign.

Sist i momentet kan du hitta länkar om du vill fördjupa dig ytterligare i denna eller andra alternativa tekniker.

# 2 Responsiv design, genom ett exempel

Jag går här igenom teknikerna mobile-first och fluid-grid. Grundkoden till exemplet finns att hämta via länken nedan.

All CSS som berör rutnätet kommer jag skriva i en separat fil som heter ***gridCSS.css***. Detta för att få bättre struktur på koden.

![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-5.png) [<u>Exempelkod</u>](https://drive.google.com/file/d/1fTokCSxJpuisn2OsoI5vok7XZ8P4NcRH/view?usp=sharing)

## 2.1 Designen i olika enheter

Jag kommer designa för tre olika typer av skärmar.

Efter varje förändring vi gör är det viktigt att testa resultatet i webbläsaren.

<table style="width:96%;">
<colgroup>
<col style="width: 39%" />
<col style="width: 57%" />
</colgroup>
<tbody>
<tr>
<td><h3 id="mobil-768px">Mobil (&lt;768px)</h3></td>
<td><h3 id="tablet-768px">Tablet (&gt;768px)</h3></td>
</tr>
<tr>
<td><p><img src="../.img/04-responsiv-webbdesign/responsiv-webbdesign-6.png" /></p></td>
<td><p><img src="../.img/04-responsiv-webbdesign/responsiv-webbdesign-7.png" /></p></td>
</tr>
<tr>
<td colspan="2"><h3 id="desktop-980px">Desktop (&gt;980px)</h3></td>
</tr>
<tr>
<td colspan="2"><p><img src="../.img/04-responsiv-webbdesign/responsiv-webbdesign-8.png" /></p></td>
</tr>
</tbody>
</table>

## 2.1 Viewport första steget

Det finns ett par problem med framför allt mobiler som vi enkelt kan lösa med en rad kod. Bland annat är en mobils pixeltäthet annorlunda än en dator. Detta leder ofta till att sidan visas med extremt litet typsnitt på text eller behövs scrollas i sidled.

Vi löser detta med meta-taggen *viewport* som skall ligga i *head-elementet*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;meta</strong> name="viewport" content="width=device-width, initial-scale=1"<strong>&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p></td>
</tr>
</tbody>
</table>

Testa utseendet med och utan viewport.

Läs mer här : [<u>https://developer.mozilla.org/en-US/docs/Mozilla/Mobile/Viewport_meta_tag</u>](https://developer.mozilla.org/en-US/docs/Mozilla/Mobile/Viewport_meta_tag)

## 2.2 Grunden för mobilen, kolumner

Jag kommer visa hur man bygger upp ett kolumnsystem med 6 kolumner och för enheter med skärmupplösning \>768px och \>980px. Självfallet skall detta även göras för \<768px och \>1200px samt med 12, 16 eller 24 kolumner. Principen är dock densamma och gör att det blir lättare att följa och förstå tekniken.

### Main som rutnät

För att dela in main-elementet i ett rutnät med följande egenskaper

- 12 rutor som är inbördes lika breda

- Minsta radhöjd är 10 rem eller anpassas efter innehållet

- Avstånd mellan kolumnerna skall vara 1 rem.

skriver man i ***gridCSS.css***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>main{</strong></p>
<p><strong>display: grid;</strong></p>
<p><strong>grid-template-columns: repeat(6,1fr);</strong></p>
<p><strong>grid-auto-rows: minmax(10rem,auto);</strong></p>
<p><strong>grid-gap: 1rem;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### Klasser för olika kolumnbredder

Här skapar jag helt enkelt 6 olika bredder. Bredden anger hur många kolumner ett element skall uppta. Detta anges med egenskapen ***span***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em><strong>/* MOBILE */</strong></em></p>
<p><strong>.col-1 {grid-column: span 1;}</strong></p>
<p><strong>.col-2 {grid-column: span 2;}</strong></p>
<p><strong>.col-3 {grid-column: span 3;}</strong></p>
<p><strong>.col-4 {grid-column: span 4;}</strong></p>
<p><strong>.col-5 {grid-column: span 5;}</strong></p>
<p><strong>.col-6 {grid-column: span 6;}</strong></p></td>
</tr>
</tbody>
</table>

För att olika sektioner skall få olika bakgrundsfärger har jag skapat följande klasser i ***styleSheet.css.*** Detta ligger **inte** i gridCSS.css filen eftersom detta inte är specifikt för rutnätet.

|                                                     |
|-----------------------------------------------------|
| **section.green, .red, .blue, .yellow och .silver** |

För att tilldela två olika css-klasser skriver jag för första sektionen

|                                       |
|---------------------------------------|
| **\<section** class="col-3 red"**\>** |

Detta innebär att sektionen kommer uppta 3 kolumner, 50%, och få röd bakgrundsfärg.

Jag lägger även till klasser i samma css-fil så att en sektion kan sträcka sig över mer än en rad.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em><strong>/* row-span gemensam för alla upplösningar. */</strong></em></p>
<p><strong>.row-2{grid-row: span 2;}</strong></p>
<p><strong>.row-3{grid-row: span 3;}</strong></p>
<p><strong>.row-4{grid-row: span 4;}</strong></p>
<p><strong>.row-5{grid-row: span 5;}</strong></p></td>
</tr>
</tbody>
</table>

Om vi vill att den andra sektionen (med silver som bakgrundsfärg) skall uppta 3 kolumner och 2 rader skriver man i html-koden

|                                            |
|--------------------------------------------|
| **\<section class="col-3 row-2 silver"\>** |

Det är viktigt att anpassa de två nästkommande sektionerna så att de passar in

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;section class="col-3 blue"&gt;</strong></p>
<p><strong>&lt;section class="col-3 yellow"&gt;</strong></p></td>
</tr>
</tbody>
</table>

Se bilden nedan.

![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-9.png)

### Default för section

Eftersom 100% bredd bör vara grundinställningen för mobiler skriver jag in detta i reglerna för section-elementet i main.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>main section {</strong></p>
<p><strong>grid-column: span 6; <em>/* Default för mobil. Upptar hela bredden. */</em></strong></p>
<p><strong>padding: 0.5rem;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Nu behöver man inte ange någon kolumnbredd för sektioner som skall uppta hela skärmbredden, d.v.s. 6 kolumner. Detta gäller enbart för "mobiler".

## 2.3 Menyn

För att göra webbplatsens meny tydlig på mobila enheter skapar vi en klassisk mobilmeny som expanderar när man klickar på menysymbolen ☰. Att tillverka en sådan meny med ren css är lite småklurigt.

I vår html-kod ser menyn ut som den brukar göra

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;nav id="topNav"&gt;</strong></p>
<p><strong>&lt;a id="topMenuButton" href="#"&gt;☰&lt;/a&gt;</strong></p>
<p><strong>&lt;ul&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a href="#"&gt;Hem&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a href="#"&gt;HTML&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a href="#"&gt;CSS&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a href="#"&gt;Responsiv Webbdesign&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a href="#"&gt;Mobile First&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a href="#"&gt;Desktop First&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a href="#"&gt;Kontakt&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;/ul&gt;</strong></p>
<p><strong>&lt;/nav&gt;</strong></p></td>
</tr>
</tbody>
</table>

### Tillägg till css-filen, styleSheet.css

#### Placering

Vi börjar med att placera navigeringen i övre högra hörnet. Detta görs genom att sätta positioneringen till *absolut*. Därefter anger vi hur långt från hörnet den skall placeras.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>nav{</strong></p>
<p><strong>background-color: black;</strong></p>
<p><strong>position: absolute;</strong></p>
<p><strong>top: 1rem;</strong></p>
<p><strong>right: 1rem;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

#### Knappen

Nästa steg blir att snygga till knappen (☰) med kantlinjer och rundade hörn. även en tydlig effekt med att bakgrunden blir grå då man håller musen över knappen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>#topMenuButton{</strong></p>
<p><strong>float: right;</strong></p>
<p><strong>padding: 0.5rem 0.8rem 0.5rem 0.8rem;</strong></p>
<p><strong>text-decoration: none;</strong></p>
<p><strong>color: white;</strong></p>
<p><strong>border: 0.1rem solid grey;</strong></p>
<p><strong>border-radius: 0.4rem;</strong></p>
<p><strong>}</strong></p>
<p><strong>a:hover#topMenuButton{</strong></p>
<p><strong>background-color: grey;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

#### Dölj menyn

I utgångsläget skall inte listan med menyvalen synas. Därför sätter vi *display* till *none* för *ul*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>nav ul, nav:active ul {</strong></p>
<p><strong>display: none;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

#### Visa menyn när musen ligger över knappen

Nu kommer css-tricket som skapar vår dynamiska meny.

Det är vårt *ul-element* som skall bli synligt. Detta åstadkommer vi med *nav*’s *pseudoklass* *hover*. När musen ligger över den synliga knappen som ligger i *nav* låter vi en *ul* som tillhör *nav:hover* bli synlig.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>nav:hover ul {</strong></p>
<p><strong>display: inline-block;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

#### Snygga till menyn

Här låter jag koden tala sitt egna språk.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>nav ul li{</strong></p>
<p><strong>display: block;</strong></p>
<p><strong>list-style-type: none;</strong></p>
<p><strong>color: white;</strong></p>
<p><strong>padding: 1rem;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav ul li a {</strong></p>
<p><strong>display: block;</strong></p>
<p><strong>color: white;</strong></p>
<p><strong>padding: 0.5rem;</strong></p>
<p><strong>text-decoration: none;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav ul li a:hover {</strong></p>
<p><strong>background-color: grey;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

TESTA!

## 2.4 Designa för "paddan"

### @media

Vi kommer nu använda en ny css-regel, *@media*. Denna kommer vi använda för att skapa nya egenskaper till regler beroende på skärmens upplösning.

För att skapa regler för skärmar med en upplösning \>768px skriver man i ***styleSheet.css***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>@media (min-width: 768px){</strong></p>
<p><strong>regel: egenskap;</strong></p>
<p><strong>regel: egenskap;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Det är viktigt att placera våra ny css-regler innanför *@media-blocket*. Det är också viktigt att placera de nya reglerna i slutet av css-filen. Detta för att vi kommer “skriva över regler” för mobilen.

### Menyn

I detta läget kommer jag plocka fram menyn och placera den horisontellt under sidans rubrik i headern. Detta gör jag genom att skriva om menyns css-regler. Det nya reglerna som bygger upp menyn har vi gjort i moment 3 därför kommenterar jag inte dessa i någon större utsträckning.

Först måste vi återställa *nav’s* positionering till sitt “defaultvärde” samt plocka bort knappen(☰).

Vi gör detta i ***styleSheet.css*** eftersom detta inte är relaterat till rutsystemet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>@media (min-width: 768px){</strong></p>
<p><strong>#topMenuButton{</strong></p>
<p><strong>display: none;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav{</strong></p>
<p><strong>position: static;</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Därefter kan vi bygga upp vår meny.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>nav ul, nav:active ul {</strong></p>
<p><strong>display:block;</strong></p>
<p><strong>padding-left: 1rem;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav ul li{</strong></p>
<p><strong>display: inline-block;</strong></p>
<p><strong>padding-left: 0;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav ul li a {</strong></p>
<p><strong>border: 0.1rem solid grey;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav ul li a:hover {</strong></p>
<p><strong>background-color: grey;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Nu kan du lägga till css-regler så att menyn får en design som passar din sida.

### Sektioner, kolumner och rader

Eftersom detta är kopplat till rutsystemet skall nedanstående css-regler skrivas i ***gridCSS.css***.

Då besökaren/klienten är en "padda" eller "tablet" bör vi designa om sidan. Nu behöver inte varje sektion uppta hela bredden, 6 kolumner.

I princip skriver vi in samma som för mobilen med tillägget "t" på egenskapernas namn för kolumnbredd. Vi måste dock först nollställa eventuella "row-span".

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>@media (min-width: 768px){</strong></p>
<p><strong>[class*='col-t-']{ <em>/* Reset av row-span*/</em></strong></p>
<p><strong>grid-row: span 1;</strong></p>
<p><strong>}</strong></p>
<p><strong>.col-t-1 {grid-column: span 1;}</strong></p>
<p><strong>.col-t-2 {grid-column: span 2;}</strong></p>
<p><strong>.col-t-3 {grid-column: span 3;}</strong></p>
<p><strong>.col-t-4 {grid-column: span 4;}</strong></p>
<p><strong>.col-t-5 {grid-column: span 5;}</strong></p>
<p><strong>.col-t-6 {grid-column: span 6;}</strong></p>
<p><strong>.row-t-2{grid-row: span 2;}</strong></p>
<p><strong>.row-t-3{grid-row: span 3;}</strong></p>
<p><strong>.row-t-4{grid-row: span 4;}</strong></p>
<p><strong>.row-t-5{grid-row: span 5;}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Om vi ändrar i index.html för de 2 första sektionerna till

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;section class="col-6 col-t-2 red"&gt;</strong></p>
<p><strong>&lt;section class="col-6 col-t-4 silver"&gt;</strong></p></td>
</tr>
</tbody>
</table>

Egentligen behöver vi inte skriva ut "col-6" eftersom det är default för mobiler. Gör detta för att tydligöra tekniken.

Får vi följande utseende för olika skärmtyper

|  |  |
|----|----|
| Mobil | Padda/Tablet |
| ![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-10.png) | ![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-11.png) |

## 2.5 Designa för desktop

### @media

Vi kommer nu skriva regler för skärmar med en upplösning \>980px.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>@media (min-width: 980px){</strong></p>
<p><strong>regel: egenskap;</strong></p>
<p><strong>regel: egenskap;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### Menyn

Reglerna för menyn redan är redan inlästa. Detta beror på att egenskaperna för tablet-storlekar även läses in för desktop-storlekar.

Detta innebär att vi nu inte behöver tänka på menyn för resterande skärmstorlekar. Detta förutsatt att den inte skall få ett nytt utseende.

### Sektioner, kolumner och rader

Eftersom detta är kopplat till rutsystemet skall nedanstående css-regler skrivas i ***gridCSS.css***.

Enda skillnad i kod mot föregående är att vi byter ut "t" mot "d"

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em><strong>/** desktop */</strong></em></p>
<p><strong>@media (min-width: 980px){</strong></p>
<p><strong>[class*='col-d-']{ <em>/* Reset av row-span*/</em></strong></p>
<p><strong>grid-row: span 1;</strong></p>
<p><strong>}</strong></p>
<p><strong>.col-d-1 {grid-column: span 1;}</strong></p>
<p><strong>.col-d-2 {grid-column: span 2;}</strong></p>
<p><strong>.col-d-3 {grid-column: span 3;}</strong></p>
<p><strong>.col-d-4 {grid-column: span 4;}</strong></p>
<p><strong>.col-d-5 {grid-column: span 5;}</strong></p>
<p><strong>.col-d-6 {grid-column: span 6;}</strong></p>
<p><strong>.row-d-2{grid-row: span 2;}</strong></p>
<p><strong>.row-d-3{grid-row: span 3;}</strong></p>
<p><strong>.row-d-4{grid-row: span 4;}</strong></p>
<p><strong>.row-d-5{grid-row: span 5;}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Om vi ändrar i index.html för första sektionerna till

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;section class="col-6 col-t-2 col-d-4 red"&gt;</strong></p>
<p><strong>&lt;section class="col-6 col-t-4 col-d-2 row-d-2 silver"&gt;</strong></p>
<p><strong>&lt;section class="col-6 col-t-3 col-d-4 blue"&gt;</strong></p>
<p><strong>&lt;section class="col-6 col-t-3 col-d-2 yellow"&gt;</strong></p>
<p><strong>&lt;section class="col-6 col-t-3 col-d-2 green"&gt;</strong></p>
<p><strong>&lt;section class="col-6 col-t-3 col-d-2 orange"&gt;</strong></p></td>
</tr>
</tbody>
</table>

Egentligen behöver vi inte skriva ut "col-6" eftersom det är default för mobiler. Gör detta för att tydliggöra tekniken.

Får vi följande utseende för olika skärmtyper

|  |  |  |
|:---|:---|:---|
| Mobil | Padda/Tablet | Desktop |
| ![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-12.png) | ![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-13.png) | ![](../.img/04-responsiv-webbdesign/responsiv-webbdesign-14.png) |

## 2.6 Till slut

Detta var ett enkelt exempel på hur man kan arbeta med responsiv webbdesign. När vi går vidare kommer inte svårighetsgraden öka. Däremot kommer vi behöva arbeta mer med css-filen för att få fler möjligheter att jobba med olika antal kolumner ett objekt skall uppta och på vilken skärm.

# 3 Mer om progressiv webbutveckling

## 3.1 Brytpunkter skärmar

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@media (max-width: 320px) {</p>
<p>/* CSS-regler för extra små enheter. Små mobiler mm. */</p>
<p>}</p>
<p>@media (max-width: 575px) {</p>
<p>/* CSS-regler för små enheter. Mobiler mm. */</p>
<p>}</p>
<p>@media (max-width: 768px) {</p>
<p>/* CSS-regler för små surfplattor */</p>
<p>}</p>
<p>@media (max-width: 992px) {</p>
<p>/* CSS-regler för stora surfplattor */</p>
<p>}</p>
<p>@media (max-width: 1200px) {</p>
<p>/* CSS-regler för stora enheter */</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 3.2 Nya CSS Grid layout

Det är denna metod jag använder för att designa med "fluid grid" tekniken i detta moment. Jag utnyttjar långt ifrån hela CSS-grid teknikens fulla potential. Det finns massor att lära för att skapa bra design på sidor. Läs mer om tekniken nedan.

[<u>https://css-tricks.com/snippets/css/complete-guide-grid/</u>](https://css-tricks.com/snippets/css/complete-guide-grid/)

[<u>https://www.w3.org/TR/css-grid-1/#intro</u>](https://www.w3.org/TR/css-grid-1/#intro)

## 3.3 Flex-box

Är en alternativ metod som på senare tid har börjats användas mer och mer. Mycket beroende på förbättrat stöd i olika webbläsare. Detta är definitivt värt att titta på då det förenklar arbetet med responsiv webbdesign.

## 3.4 Bootstrap

Bootstrap är ett ramverk för utveckling av responsiva sidor med fluid-grid-teknik. Här finns väldig genomarbetade css-filer som gör livet enklare för webbutvecklare. Ramverket utvecklades av <span class="mark">Mark Otto och Jacob Thornton på Twitter.</span>

<span class="mark">Det viktiga i vår utbildning är att lära sig koda korrekt och inte använda färdig kod. En snickare lär sig snickra och förstå hur man bygger ett hus, inte sätta ihop färdiga modulhus. Självklart kommer en snickare i sitt arbete sätta ihop modulhus eftersom det ofta är mer ekonomisk. Men med sina kunskaper kommer snickaren kunna lösa problem och fixa lösningar som kunden önskar.</span>

<span class="mark">I denna kurs kommer vi inte arbeta med Bootstrap, men i nästkommande kurser ser jag det som en fördel.</span>

## 3.5 Bilder

<span class="mark">Jag har inte berört bilder i detta moment. Självklart är det viktigt att skala dessa beroende på skärmupplösning. Detta tror jag ni klarar själv med de kunskaper ni har.</span>

## 3.6 Tänk på hur din webbplats kommer användas

Ha fokus på vad som är viktigt att få med när du designar för olika enheter. Användare besöker ofta sidor med olika agendor beroende på vilken enhet de använder.

[^1]: [<u>http://ux.stackexchange.com/questions/35316/what-does-mobile-first-mean</u>](http://ux.stackexchange.com/questions/35316/what-does-mobile-first-mean)
