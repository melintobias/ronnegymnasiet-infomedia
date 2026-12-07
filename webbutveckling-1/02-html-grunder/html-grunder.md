**HTML (Hypertext Markup Language) och CSS (Cascading Style Sheets) är två av de viktigaste teknikerna för att bygga webbsidor. HTML ger strukturen på sidan och CSS den grafiska layouten, för olika enheter. HTML och CSS är grunden för att bygga webbsidor och webbapplikationer .**

# 1 HTML 5, grunderna

Ofta används ordet ***semantisk html***. Med det menas att html-elementen skall användas för att beskriva dess innehåll. Det är viktigt att använda rätt element till rätt innehåll. Till exempel skall en rubrik använda \<h1..6\> beroende på om det är en huvudrubrik eller någon form av underrubrik och stycketext skall skrivas inom ett \<p\>-element. Det är svårt och tidskrävande att använda korrekt semantisk html, men det lönar sig.

När det gäller **SEO** (**S**earch **E**ngine **O**ptimization) har det visat sig att väl semantiskt skrivna webbsidor med ett vettigt innehåll är bästa strategin för att nå hög rankning hos sökmotorer.

## 1.1 Taggar och element

HTML-dokument beskrivs av element. De flesta elementen består av en start (\<p\>) och sluttagg (\</p\>). Där emellan hittar man elementets innehåll.

|                                                 |
|:------------------------------------------------|
| \<p\>innehåll som beskrivs som ett stycke\</p\> |

Exempel på element utan sluttagg.

- \<br\> Mjuk radbrytning

- \<hr\> Linje

- \<img ... \> Bild

Tidigare brukade dessa element avslutas med ett "slash" /\>, exempelvis "\<br /\>". Detta skrivsätt skall ***inte*** användas men är bra att känna till då mycket kod från den äldre versionen ***xhtml*** fortfarande används.

När du skriver html kod är det bra att använda kommentarer för att få struktur på sidan. Kommentarer tolkas inte av webbläsare utan syns endast i koden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>&lt;!--­­ Detta är en kommentar --&gt;</em></p>
<p><strong>&lt;p&gt;</strong>Lite stycke text ....<strong>&lt;/p&gt;</strong></p></td>
</tr>
</tbody>
</table>

Alla html-filer sparas med suffixet htm eller html. Huvudsidan sparas alltid med namnet index alternativ default beroende på webbserverns inställningar.. Använd endast bokstäver vid namngivning av filer. Undvik mellanslag, å, ä eller ö.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>index.html</p>
<p>index.htm</p>
<p>default.html</p>
<p>default.htm</p></td>
</tr>
</tbody>
</table>

## 1.2 Attribut

Till html-element kan man lägga till extra egenskaper m.h.a. attribut.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;a</strong> href="http://www.dn.se"<strong>&gt;</strong>Länk till DN<strong>&lt;/a&gt;</strong></p>
<p><strong>&lt;img</strong> src=img/pelle.jpg" width="200" height="300" alt="Hund, Pelle"<strong>&gt;</strong></p>
<p><strong>&lt;p</strong> style="font-family: arial; font-size: 10px; color: blue;"<strong>&gt;</strong></p></td>
</tr>
</tbody>
</table>

Taggarnas olika attribut.

<table>
<colgroup>
<col style="width: 14%" />
<col style="width: 17%" />
<col style="width: 68%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>Tagg</strong></td>
<td style="text-align: left;"><strong>Attribut</strong></td>
<td style="text-align: left;"><strong>Egenskap</strong></td>
</tr>
<tr>
<td style="text-align: left;">a</td>
<td style="text-align: left;">href</td>
<td style="text-align: left;">Sökväg till dokument.</td>
</tr>
<tr>
<td rowspan="3" style="text-align: left;">img</td>
<td style="text-align: left;">src</td>
<td style="text-align: left;">Sökväg till bilden</td>
</tr>
<tr>
<td style="text-align: left;">width, height</td>
<td style="text-align: left;">Bildens bredd och höjd i px. Enhet anges ej!</td>
</tr>
<tr>
<td style="text-align: left;">alt</td>
<td style="text-align: left;">Alternativ Text, för synskadade och om bilden inte kan visas</td>
</tr>
<tr>
<td style="text-align: left;">p</td>
<td style="text-align: left;">style</td>
<td style="text-align: left;">CSS-formatering av elementet. Kommer mer senare!</td>
</tr>
</tbody>
</table>

## 1.3 Grundstommen

|                                                 |
|-------------------------------------------------|
| ![](../.img/02-html-grunder/html-grunder-1.png) |

Till html-taggen kan man även ange attributet lang,

|                            |
|:---------------------------|
| **\<html** lang="sv"**\>** |

vilket talar om vilket språk din sida använder. Bra för sökmotorer! OBS! ***se*** står för samiska.

## 1.4 DokumentTypsDefinition (DTD)

Eftersom HTML och webbläsare som tolkar koder, har utvecklats genom åren, är det viktigt att tydligt ange vilken kodningsstandard (Doctype eller DTD) man använder. Detta för att få ett konsekvent utseende i olika webbläsare. Vi kommer uteslutande koda i "HTML5" formatet.

Dokument-typs-definitionen placeras överst i ett html-dokument.

DTD för ett html5-dokument

|                     |
|---------------------|
| *\<!DOCTYPE html\>* |

Om man inte anger en DTD kommer webbläsaren visa sidan i ***quirks mode***. Detta innebär att webbläsaren tolkar html-koden enligt gammal standard, vilket kan leda till att sidan visas på ett felaktigt sätt. Anledningen till detta är bakåtkompabilitet för gamla sidor.

## 1.5 Teckenkodning

En dator förstår inte tecken utan tal. Därför har varje tecken och bokstäver en egen sifferkod. Det finns tyvärr olika teckentabeller att brottas med som programmerare. Nedan presenteras några viktiga.

#### ASCII

En gammal teckenkodning som endast klarar 127 tecken. Här finns inte å, ä och ö med.

#### ISO-8859-1

Kallas även "Latin 1" och klarar 191 tecken. Har vissa nackdelar då inte alla tecken som €-tecknet finns med.

#### Windows-1252

Detta är en utökning av ISO-8859-1. Det är vanligt att sidor gjorda i med Windowsverktyg använder denna teckenkodning, men anger att det är ISO-8859-1.

#### UTF-8

Är standardiserad och är en teckenkodning som i dagsläget rymmer mer än 100 000 tecken. Tecken i UTF-8 lagras i 1 till 4 bytes. De övriga teckenkoderna jag nämnt lagrar sina tecken i 1 byte. De koder som lagras i Ascii-tabellen lagras också i UTF-8 som 1 byte vilket ger en viss bakåtkompabilitet. Tecken som å, ä, och ö lagras dock som 2 bytes i UTF-8 vilket leder till en del bekymmer. Ofta ser man felet när en sida visar två "konstiga" tecken för dessa bokstäver.

Eftersom UTF-8 är senaste standarden med alla idag kända tecken bör vi använda den <sub>≤</sub>teckenkodningen. Men vi måste känna till de övriga så vi kan hantera eventuella konflikter mellan olika teckentabeller.

Teckenkodningen för ett html-dokument anges i en meta-tag inuti head-elementet.

|                                  |
|:---------------------------------|
| **\<meta** charset="utf-8"**\>** |

Det är viktigt att även din IDE är inställd på utf-8. I Atom ser du vilken teckenkod som används längst ner till höger

![](../.img/02-html-grunder/html-grunder-1.png)

# 2 Vanliga html-element

## 2.1 Rubriker

Har radbrytning före och efter, står på egen rad.

\<h1\>Rubrik 1, översta nivån\</h1\>

\<h2\>Rubrik 2\</h2\>

\<h3\>Rubrik 3\</h3\>

....

\<h6\>Rubrik 6\</h6\>

## 2.2 Stycken

Har radbrytning före och efter.

\<p\>stycke text\</p\>

\<p\>Nytt stycke\</p\>

## 2.3 Formateringselement

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;p&gt;</strong>Detta är <strong>&lt;em&gt;</strong>Text som önskas framhävas, ofta kursiv stil<strong>&lt;/em&gt;&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Detta är <strong>&lt;strong&gt;</strong>Text som önskas framhävas mer, ofta fet stil<strong>&lt;/strong&gt;</strong> i HTML<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Detta är <strong>&lt;sup&gt;</strong>Upphöjd stil<strong>&lt;/sup&gt;&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Detta är <strong>&lt;sub&gt;</strong>Nedsänkt stil<strong>&lt;/sub&gt;&lt;/p&gt;</strong></p></td>
</tr>
</tbody>
</table>

#### Resultat

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Detta är <em>Text som önskas framhävas, ofta kursiv stil</em></p>
<p>Detta är <strong>Text som önskas framhävas mer, ofta fet stil</strong> i HTML</p>
<p>Detta är <sup>Upphöjd stil</sup></p>
<p>Detta är <sub>Nedsänkt stil</sub></p></td>
</tr>
</tbody>
</table>

## 2.4 Länkar

### Länk till extern sida

Länkar visas understrukna med blå text, om länken är oformaterad. Nedan visas hur man länkar till en annan webbplats.

|  |
|----|
| **\<a** href="[<u>http://dn.se</u>](http://dn.se)"**\>**Länk till DN**\</a\>** |

På sidan ser man endast

[<u>Länk till DN</u>](http://dn.se)

### Länk till en annan sida på den egna webbplatsen

Antag att sidan heter *about.html* och ligger i underkatalogen *pages*.

|                                                                   |
|:------------------------------------------------------------------|
| **\<a** href="pages/about.html"**\>**Om denna webbplats**\</a\>** |

### \
Länka tillbaka

Om man vill länka tillbaka till huvudsidan från sidan *omMig.htm*, antag att huvudsidan heter *index.htm*, så måsten man backa i katalogstrukturen. Detta görs med "..".

|                                                                      |
|:---------------------------------------------------------------------|
| **\<a** href="../index.html"**\>**Tillbaka till startsidan**\</a\>** |

### Länk i stycke

Ofta hittar man länkar mitt i ett stycke

|  |
|:---|
| **\<p\>**I går läste jag i **\<a** href="http://www.dn.se"**\>**DagensNyheter**\</a\>** en intressant … **\</p\>** |

På sidan ser det ut som nedan

I går läste jag i [<u>DagensNyheter</u>](http://www.dn.se) en intressant …

### Interna länkar

En sida med mycket text kan behöva interna länkar. Ofta länkar man till en rubrik längre ner på sidan.

|                                               |
|-----------------------------------------------|
| **\<a** href="#kap5"**\>**Kapitel 5**\</a\>** |

För att webbläsaren skall hitta rätt måste man ange var *kap5* ligger på sidan

|                                                         |
|---------------------------------------------------------|
| **\<h2\>\<a** id="kap5"**\>**Kapitel 5**\</a\>\</h2\>** |

Här används attributet *id* för att marker vad länken skall referera till.

### Telefonlänk

När man anger ett telefonnummer på sin webbplats bör man göra det i form av en telefonlänk. Det gör att personer med mobiltelefoner kan trycka på länken för att ringa. Fungerar även för Skype och liknande program.

|                                                  |
|:-------------------------------------------------|
| \<a href="tel:+46431333333"\>0431-33 33 33\</a\> |

## 2.5 Bilder

För att bestämma när man ska använda olika bildformat vid utveckling av en webbplats, är det viktigt att förstå de olika egenskaperna och användningsområdena för varje format. Här är en översikt över när du kan använda de vanligaste bildformaten: JPG, PNG, WebP och SVG.

**JPG (JPEG)**

- Används för fotografiska bilder och komplexa bilder med många färger.

- Lämplig för bilder med en stor mängd detaljer.

- Används för bilder med mjuka övergångar och gradienter.

- Stöder kompression med förlust, vilket minskar filstorleken men kan minska bildkvaliteten något.

**PNG**

- Används för bilder med transparenta bakgrunder.

- Lämplig för grafik med skarpa kanter, text och linjekonst.

- Används när du behöver bibehålla bildkvaliteten utan kompression med förlust.

- PNG-filer kan vara större än JPG-filer, särskilt för bilder med många färger.

**WebP**

- Används för bilder på webben när det är möjligt, eftersom det ger god komprimering utan signifikant förlust av kvalitet.

- Lämplig för fotografier och bilder med komplexa detaljer.

- Fungerar i de flesta moderna webbläsare, men kan kräva en "fallback" till andra format för äldre webbläsare.

**SVG (Scalable Vector Graphics)**

- Används för vektorgrafik, som ikoner, logotyper och illustrationer.

- Förlorar **inte** kvalitet när det förstoras.

- Lämplig för att skapa responsiva och skalbara webbsidor.

Vid utveckling av en webbplats är det viktigt att välja rätt bildformat för varje specifik användning och att optimera bilderna för att balansera kvalitet och filstorlek. Det är också bra att använda moderna tekniker som bildkomprimeringar för att förbättra webbplatsens prestanda och laddningstider.

**Bildhanteringsprogram**

- **Gimp**\
  Det mest kända bildbehandlingsprogrammet efter PhotoShop.

- **Krita**\
  Relativt okänd, men är enkel att använda.

- **Image-Optimizer**\
  Komprimerar endast. Enkelt för att snabbt optimera bilder. Ändrar dock inte storlekar.

Antag att bilden *pelle.jpg* ligger i katalogen *img*. Då länkar man in bilden som koden nedan visar.

|  |
|----|
| **\<img** src=img/pelle.jpg" width="200" height="300" alt="Hund, Pelle"**\>** |

För att sidan skall valideras som ett korrekt html5-dokument skall attributen *src* (sökvägen till bilden) och *alt* anges. Attributen *width* och *height* är tillåtna att använda utan enhet (px).

Attributen **width** och **height** skall vara bildens verkliga storlek i pixlar. Om bilden är för stor skall man förminska den i ett bildbehandlingsprogram.

Attributet **alt** är en text som visas om bilden inte kan laddas av webbläsaren och för synskadade som använder talsyntesprogram. Är även bra för indexering hos sökmotorer.

För att få bilden placera sig flytande till höger, kan man lägga till

|  |
|----|
| **\<img** src=img/pelle.jpg" width="200" height="300" alt="Hund, Pelle" style="float: right;"**\>** |

attributet *style* med egenskapen *float: left*, se ovan.

## 2.6 Listor

### En numrerad lista

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;ol&gt;</strong></p>
<p><strong>&lt;li&gt;</strong>Bra<strong>&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;</strong>Bättre<strong>&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;</strong>Bäst<strong>&lt;/li&gt;</strong></p>
<p><strong>&lt;/ol&gt;</strong></p></td>
</tr>
</tbody>
</table>

#### Resultat

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>1. Bra</p>
<p>2. Bättre</p>
<p>3. Bäst</p></td>
</tr>
</tbody>
</table>

### Prova att lägga till attributet *type* med värdena A, a, I, i.

|                         |
|-------------------------|
| **\<ol** type="A"**\>** |

### Onumrerad lista

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;ul&gt;</strong></p>
<p><strong>&lt;li&gt;</strong>Linux<strong>&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;</strong>MacOS<strong>&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;</strong>Windows<strong>&lt;/li&gt;</strong></p>
<p><strong>&lt;/ul&gt;</strong></p></td>
</tr>
</tbody>
</table>

#### \
Resultat

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><ul>
<li><p>Linux</p></li>
<li><p>MacOS</p></li>
<li><p>Windows</p></li>
</ul></td>
</tr>
</tbody>
</table>

### Lista utan listtecken

Används när man skapar menyer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;ul</strong> style="list-style-type:none;"<strong>&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="linux.htm"<strong>&gt;</strong>Linux<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="MacOS.htm"<strong>&gt;</strong>MacOS<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="Windows .htm"<strong>&gt;</strong>Windows<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;/ul&gt;</strong></p></td>
</tr>
</tbody>
</table>

#### Resultat

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><u>Linux</u></p>
<p><u>MacOs</u></p>
<p><u>Windows</u></p></td>
</tr>
</tbody>
</table>

För horisontell meny lägger man till som attribut för varje \<li\>

|                                         |
|-----------------------------------------|
| **\<li** style="display: inline;"**\>** |

### 2.7 Tabeller

### Enkel tabell

En tabell byggs upp av rader (*tr*) och celler (*td*) . I exemplet nedan kodas tabellen med 2 rader och 3 celler per rad. Attributet *border="1"* används för att visa kanter på tabellen. Senare kommer vi m.h.a. CSS skapa kantlinjer på ett mer standardiserat sätt.

<table>
<tbody>
<tr>
<td><p><strong>Koden</strong></p></td>
<td><p><strong>Resultat</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>&lt;table</strong> border="1"<strong>&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Rad 1, cell 1<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Rad 1, cell 2<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Rad 1, cell 3<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Rad 2, cell 1<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Rad 2, cell 2<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Rad 2, cell 3<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/table&gt;</strong></p></td>
<td style="text-align: left;"><p><img src="../.img/02-html-grunder/html-grunder-2.png" /></p></td>
</tr>
</tbody>
</table>

### Sammanfoga celler

För att sammanfoga celler används attributen *rowspan* och *colspan*.

#### Exempel med colspan

<table>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Före</strong></p></td>
<td style="text-align: left;"><p><strong>Efter</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><img src="../.img/02-html-grunder/html-grunder-3.png" /></p></td>
<td style="text-align: left;"><p><img src="../.img/02-html-grunder/html-grunder-4.png" /></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>&lt;table</strong> border="1"<strong>&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 1<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 2<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 3<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 4<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 5<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 6<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 7<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 8<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 9<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/table&gt;</strong></p></td>
<td style="text-align: left;"><p><strong>&lt;table&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td</strong> colspan="2"<strong>&gt;</strong>Cell 1<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 3<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 4<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 5<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 6<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 7<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 8<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 9<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/table&gt;</strong></p></td>
</tr>
</tbody>
</table>

#### Exempel med rowspan

<table>
<tbody>
<tr>
<td><p><strong>Före</strong></p></td>
<td><p><strong>Efter</strong></p></td>
</tr>
<tr>
<td><p><img src="../.img/02-html-grunder/html-grunder-5.png" /></p></td>
<td><p><img src="../.img/02-html-grunder/html-grunder-6.png" /></p></td>
</tr>
<tr>
<td><p><strong>&lt;table</strong> border="1"<strong>&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 1<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 2<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 3<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 4<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 5<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 6<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/table&gt;</strong></p></td>
<td><p><strong>&lt;table</strong> border="1"<strong>&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td</strong> rowspan="2"<strong>&gt;</strong>Cell 1<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 2<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;Cell 4&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 5<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Cell 6<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/table&gt;</strong></p></td>
</tr>
</tbody>
</table>

### Fullständig tabell

En fullständig tabell består av

- Tabellrubrik \<caption\>

- Tabellhuvud \<thead\> med tabellceller \<th\>

- Tabellinnehåll \<tbody\>

- Tabellfot \<tfoot\>

Det är inte alltid nödvändigt att skapa tabeller med alla dessa taggar.

<table style="width:96%;">
<colgroup>
<col style="width: 44%" />
<col style="width: 51%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>Koden</strong></p></td>
<td><p><strong>Resultat</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>&lt;table</strong> border="1"<strong>&gt;</strong></p>
<p><strong>&lt;caption&gt;</strong></p>
<p>Budget</p>
<p><strong>&lt;/caption&gt;</strong></p>
<p><strong>&lt;thead&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;th&gt;</strong>&amp;nbsp;<strong>&lt;/th&gt;</strong></p>
<p><strong>&lt;th&gt;</strong>Januari<strong>&lt;/th&gt;</strong></p>
<p><strong>&lt;th&gt;</strong>Februari<strong>&lt;/th&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/thead&gt;</strong></p>
<p><strong>&lt;tbody&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Intäkter<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>850 kr<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>300 kr<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Utgifter<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>300 kr<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>450 kr<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/tbody&gt;</strong></p>
<p><strong>&lt;tfoot&gt;</strong></p>
<p><strong>&lt;tr&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>Tot<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>550 kr<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;td&gt;</strong>-150 kr<strong>&lt;/td&gt;</strong></p>
<p><strong>&lt;/tr&gt;</strong></p>
<p><strong>&lt;/tfoot&gt;</strong></p>
<p><strong>&lt;/table&gt;</strong></p></td>
<td style="text-align: left;"><p><img src="../.img/02-html-grunder/html-grunder-1.png" /></p>
<ul>
<li><p>&amp;nbsp; = hårt mellanslag</p></li>
<li><p>Att använda border="1" är inte tillåtet. Används här enbart föra att enkelt visa kantlinjerna</p></li>
</ul></td>
</tr>
</tbody>
</table>

Cellerna *intäkter, utgifter* och *tot* kan "taggas" med \<th\>. Fördelen med att skriva tabeller på det här sättet är att tabellformateringen blir enklare när vi kommer till CSS.

TABELLER SKALL INTE ANVÄNDAS FÖR FORMGIVNING AV SIDOR!!!

Detta p.g.a. att HTML skall beskriva dokumentinnehåll och inte layout.

## 2.8 Formgivande element

HTML-elementen skall användas för att beskriva dess innehåll. Ibland hittar man inte något element som passar in eller så behövs olika “boxar" för att skapa en bra layout. Då finn div- och span-elementet att tillgå. Dessa skall endast användas i nödfall, då inget annat element passar in.

### Span

Span har ingen visuell effekt utan används ofta för att ge en del av ett textavsnitt ett annat format.

|  |
|:---|
| **\<p\>**Jag har en **\<span** style="color: red; "**\>**röd**\</span\>** boll.**\</p\>** |

#### Resultat

|                      |
|:---------------------|
| Jag har en röd boll. |

### Div

Div används bl.a. för att skapa sidlayout med boxar. Behandlas i avsnittet CSS.

## 2.9 Menyer med nav, ul och li

När man skapar en meny i html är det uppenbart att den skall ligga inuti av nav-elementet. Brukligt är att de olika menyalternativen skrivs i en ul-lista.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;nav&gt;</p>
<p>&lt;ul&gt;</p>
<p>&lt;li&gt;&lt;a href="#"&gt;Hem&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="page/moreHtml.html"&gt;Mer om html&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="page/about.html"&gt;Om&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;/ul&gt;</p>
<p>&lt;/nav&gt;</p></td>
</tr>
</tbody>
</table>

# 3 Nya element i html5-standarden

Det har med html5 tillförts ett antal nya element. Detta för att underlätta för bland annat personer med funktionsnedsättningar och sökmotorer att avgöra sidors innehåll. I html5 finns även nya element för att förbättra video, ljud och animeringar.

## 3.1 Några nya element som ersätter div

Här visas några av de nya html5 elementen som de flesta tidigare använde div-taggen för att lösa. Dessa element fungerar på samma sätt som div elementet. Skillnaden är nu att en sökmotor med säkerhet vet vad innehållet beskriver.

De nya block-elementen skall inte användas i syfte att formge en sida.

### header

Sidans sidhuvud. Här hittar man bland annat sidans logotyp och namn.

### footer

Sidans sidfot. Här står vem som skrivit och/eller ligger bakom sidan, kontaktinformation, copyright-information och eventuellt snabbnavigering.

### nav

Omsluter alla former av navigering på sidan och webbplatsen, som menyer.

### main

Sidans huvudinnehåll. Här skall inte sidhuvud, sidfot, navigering eller reklam finnas med.

### section

Representerar en sektion på sidan. Detta kan vara ett antal artiklar som hör ihop. Ett annat exempel kan vara olika delar av innehåll på sidan som nyheter, kontakt eller inledning. En section bör alltid börja med en rubrik (h1-6). Ett article-element kan bestå av flera section-element om artikeln kan anses bestå av olika sektioner.

### article

Är precis det man tror, en artikel. Ett article-element kan även innehålla ett blogginlägg, en inskickad kommentar eller annan oberoende text.

En blogg är uppbyggd av olika artiklar.![](../.img/02-html-grunder/html-grunder-7.png)

### aside

Inuti ett article-element kan aside fungera som faktaruta som är kopplad till artikeln.

Aside tillåts numera även fungera som en s.k. "sidebar" med fristående innehåll, enligt W3C.![](../.img/02-html-grunder/html-grunder-1.png)

### figure och figurecaption

Används till bilder tillsammans med figurecaption för bildtext.

## 3.2 Exempel på uppbyggnad av webbsidor

Nedan visas några exempel på strukturer för en webbsida.Hur de olika elementen "flyter" i förhållande till varandra styrs av CSS, vilket behandlas i nästa moment.

![](../.img/02-html-grunder/html-grunder-8.png) ![](../.img/02-html-grunder/html-grunder-9.png) ![](../.img/02-html-grunder/html-grunder-10.png)

### Minimal grund\

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>&lt;!DOCTYPE html&gt;</em></p>
<p><strong>&lt;html</strong> lang="sv"<strong>&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;meta</strong> charset="utf-8"<strong>&gt;</strong></p>
<p><strong>&lt;title&gt;</strong>Sidans titel<strong>&lt;/title&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;header&gt;</strong></p>
<p><em>&lt;!-- Logga, h1 rubrik, här kan även nav ligga --&gt;</em></p>
<p><strong>&lt;/header&gt;</strong></p>
<p><strong>&lt;nav&gt;</strong></p>
<p><em>&lt;!-- Meny, navigering --&gt;</em></p>
<p><strong>&lt;/nav&gt;</strong></p>
<p><strong>&lt;main&gt;</strong></p>
<p><em>&lt;!-- Huvudinnehåll med sektion</em></p>
<p><em>article, aside, mm. --&gt;</em></p>
<p><strong>&lt;/main&gt;</strong></p>
<p><strong>&lt;footer&gt;</strong></p>
<p><em>&lt;!-- Sidfot, här kan även nav finnas --&gt;</em></p>
<p><strong>&lt;/footer&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
</tr>
</tbody>
</table>

## 3.3 Media- och grafikelement i html5

Det finns mängder av alternativa element och attribut till mediaelementen i html5. Leta på nätet för att hitta det som passar dig. Här presenteras några exempel på hur dessa kan användas

### audio

Används för att kunna spela upp ljudfiler på en webbsida.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;audio</strong> controls<strong>&gt;</strong></p>
<p><strong>&lt;source</strong> src="ljudfil.mp3" type="audio/mpeg"<strong>&gt;</strong></p>
<p><strong>&lt;source</strong> src="ljudfil.ogg" type="audio/ogg"<strong>&gt;</strong></p>
<p><strong>&lt;source</strong> src="ljudfil.wav" type="audio/wav"<strong>&gt;</strong></p>
<p>Webbläsaren stödjer inte audio.</p>
<p><strong>&lt;/audio&gt;</strong></p></td>
</tr>
</tbody>
</table>

**\**
Webbläsaren väljer första ljudfil i listan som den stödjer. Attributet ***controls*** gör att kontroller för bl.a. play, paus och stopp syns i webbläsaren.

### video

För att lägga in filmer används video-elementet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;video</strong> controls<strong>&gt;</strong></p>
<p><strong>&lt;source</strong> src="video.mp4" type="video/mp4"<strong>&gt;</strong></p>
<p><strong>&lt;source</strong> src="video.ogv" type="video/ogv"<strong>&gt;</strong></p>
<p><strong>&lt;track</strong> src="swesub.vtt" kind="subtitles" srclang="sv"</p>
<p>label="Svenska"<strong>&gt;</strong></p>
<p><strong>&lt;track</strong> src="engsub.vtt" kind="subtitles" srclang="en"</p>
<p>label="Engelska"<strong>&gt;</strong></p>
<p>Webbläsaren stödjer inte video.</p>
<p><strong>&lt;/video&gt;</strong></p></td>
</tr>
</tbody>
</table>

Det som skiljer från audio-elementet är underelementet track. Detta element gör det möjligt att lägga till undertexter. Filen med undertexten måste ligga på servern och kan inte länkas in via en url.

### embed

Detta element används när man skall infoga ett externt objekt som flash- och pdf-filer. Gemensamt är att dessa är att dessa stöds av "plugin" program.

|                                                     |
|:----------------------------------------------------|
| **\<embed** src="flashFil.swf" quality="high"**\>** |

### canvas

Detta element är kanske den största nyheten i html5. På en canvas, rityta, kan man skapa allt från enkla figurer till avancerade spel. I kursen kommer vi jobba mycket med detta element. Canvas är pixelbaserad och används ofta tillsammans med JavaScript för att rendera grafik.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;canvas</strong> id="myCanvas" width="400" height="300"<strong>&gt;</strong></p>
<p>webbläsaren stödjer inte canvas</p>
<p><strong>&lt;/canvas&gt;</strong></p></td>
</tr>
</tbody>
</table>

Man kan med fördel använda JavaScript för att rita på en canvas. Nedan följer ett enkelt exempel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><em>&lt;!DOCTYPE html&gt;</em><img src="../.img/02-html-grunder/html-grunder-11.png" /></p>
<p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;meta</strong> charset="utf-8"<strong>&gt;</strong></p>
<p><strong>&lt;title&gt;</strong>Canvas<strong>&lt;/title&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Canvas test!<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;canvas</strong> id="myCanvas" width="400" height="300"</p>
<p>style="border:1px solid #000000;"<strong>&gt;</strong></p>
<p>Webbläsaren stödjer inte canvas.</p>
<p><strong>&lt;/canvas&gt;</strong></p>
<p><strong>&lt;script&gt;</strong></p>
<p><strong>var</strong> canvas <strong>=</strong> document<strong>.</strong>getElementById<strong>(</strong>"myCanvas"<strong>);</strong></p>
<p><strong>var</strong> ctx <strong>=</strong> canvas<strong>.</strong>getContext<strong>(</strong>"2d"<strong>);</strong></p>
<p>ctx<strong>.</strong>fillRect<strong>(50,</strong> <strong>25,</strong> <strong>150,</strong> <strong>100);</strong></p>
<p><strong>&lt;/script&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
</tr>
</tbody>
</table>

### SVG

SVG står för Skalbar VektorGrafik. Vektorgrafik är skalbar vilket innebär att bildens storlek kan förändras utan att kvaliteten påverkas. I html5 använder svg xml för att skapa grafiken, vilket gör det möjligt att påverka objekten med JavaScript.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;svg</strong> width="300" height="150" style="border:1px solid black"<strong>&gt;</strong></p>
<p><strong>&lt;rect</strong> width="150" height="50" x="20" y="50"</p>
<p>style="fill:rgb(0,0,100);"<strong>&gt;</strong></p>
<p>Din webbläsare stödjer inte SVG.</p>
<p><strong>&lt;/svg&gt;</strong></p></td>
</tr>
</tbody>
</table>

# 4 Validering och Automatiserade tester

## 4.1 Validering

Ett sätt att kontrollera ett html-dokument är att validerar det hos W3C, World Wide Web Consortium. W3C är den organisation som tar fram standarder för b.la. html och css. På deras webbplats kan man validera sina html- och css-filer. Här kan man kontrollera att man följer standarder för html5 och css 3.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Validering av HTML <a href="https://validator.w3.org/"><u>https://validator.w3.org/</u></a></p>
<p>Validering av CSS <a href="https://jigsaw.w3.org/css-validator/"><u>https://jigsaw.w3.org/css-validator/</u></a></p></td>
</tr>
</tbody>
</table>

*Alla våra sidor skall valideras hos W3C*.

När du utvecklar en webbplats skall du även testa mot

- Olika webbläsare

- Olika enheter, som desktop, “paddor” och mobiler.

Se till att installera de vanligaste webbläsarna för att kunna testa.

Webbläsarna Chrome och FireFox har kraftfulla verktyg för webbutvecklare. Med hjälp av verktygen kan man bl.a se hur sidorna ser ut i olika enheter, samt mycket annat.

- **Chrome**\
  Välj *Visa/Utvecklare/Verktyg för utvecklare*

- **FireFox**\
  Välj *Verktyg/webbutvecklare/Visa verktygen*

## 4.2 Automatiserade tester

Att testa hur webbplatser fungerar är tidskrävande. Om man skall kontrollera hur en sida ser ut på en mobil, räcker det inte att testa med sin egen telefon. Det finns mängder av olika mobiler med olika operativsystem, webbläsare och versioner. Ett snabbare sätt att göra dessa tester är att låta programvara gå igenom webbplatsen för att göra olika tester, s.k. automatiserade tester. Valideringen ovan är ett test. På [<u>https://www.w3.org/developers/tools/</u>](https://www.w3.org/developers/tools/) finns en mängd olika testverktyg för automatiserade tester.

# 5 Några goda råd

- Namnge filer och kataloger enligt nedan. Undvik å-ö och mellanslag.\
  om_mig.html\
  omMig.html\
  css\
  images\
  pages

- Namnen skall vara beskrivandet av vad filen innehåller.\
  Inte: bild_1.png, bild_2.png,...\
  Utan: tax.png, cat.jpg, house.jpg, ...

- Minska bilder i ett bildbehandlingsprogram och inte med html-kod.

- Skapa en logisk katalogstruktur .

- Använd alltid alt-attributet till bilder.

- Var noga med indrag när du kodar.
