**CSS (Cascading Style Sheets) definierar format och layout för olika html element. I och med version 3 av css finns stöd för animeringar. Mycket av animeringar och dynamiska menyer som tidigare skapades m.h.a. JavaScript, kan nu göras med de nya css-reglerna. Animeringar i css är att föredra då renderingen görs i enhetens GPU. CSS brukar benämnas stilmall på svenska.**

# 1 Progressiv förbättring

I Moment 1 skapade vi vår första webbplats utan större tanke på layout. Webbplatsen blev funktionsduglig men “ful”, kanske t.o.m. en känsla av besvikelse över resultatet. Men faktum är att börja utveckla en webbplats på detta sätt är inte fel. Man skapar en stabil grund för alla webbläsare, även textbaserade, oavsett hur moderna dessa är. Sidan fungerar även om man har en föråldrad webbläsare. Därefter kan man börja utveckla webbplatsen för mer moderna webbläsare och olika enheter för att förbättra upplevelsen för dessa.

Vi kommer i detta avsnitt bygga upp layouten med css, men vi vet att sidan fungerar även utan css. Denna metod att utveckla kallas ***progressiv förbättring***. CSS bygger på progressiv förbättring. Om en äldre webbläsare inte stödjer en viss css-regel så skippas den automatiskt utan några felmeddelanden.

## 1.1 favicon.ico

Bilden ***favicon.ico*** är en bild som representerar webbplatsen i olika sammanhang. Bland annat ser man bilden i webbläsarens flik tillsammans med titeln på sidan.

Detta har inget med css att göra men är viktig för webbplatsens totala upplevelse.

Traditionellt sett är favicon.ico av typen (uppenbart) ico med storleken 16x16 px och skall placeras i web-rooten, d. v. s. samma plats som index.html. Det fungerar numera med andra storlekar, som 32x32 px. För att skapa eller konvertera en bild till favicon.ico kan man använda bildbehandlingsprogrammet **Gimp**.

Om du önskar lägga in andra bildformat, som png, behöver man ange det i html-siddans head-element.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;head&gt;</p>
<p>&lt;link rel="icon" type="image/png" href="/path/to/favicon.png"&gt;</p>
<p>&lt;/head&gt;</p></td>
</tr>
</tbody>
</table>

För att tillfredsställa alla webbläsare kan man lägga till flera alternativa ikoner. Dock räcker det med en favicon.ico.

På sidan [<u>https://realfavicongenerator.net/</u>](https://realfavicongenerator.net/) kan du läsa mer om hur du enkelt kan skapa en uppsättning av ikoner.

# 2 CSS 3, grunderna

Det finns mängder av css-regler. I detta avsnitt går jag igenom några viktiga regler. Efterhand får man tillgodogöra sig fler regler när behovet och nyfikenheten uppstår.

CSS är det märkspråk som utvecklas mest inom webbprogrammering. Det är viktigt att säkerställa att reglerna är korrekt implementerade i webbläsaren.

## 2.1 CSS deklaration

<span class="mark">I css är en deklaration det samma som en regel. Vid en deklaration anger man selektor, egenskap och värde. Klamrarna, {}, omsluter egenskaper och värden.</span>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>p</strong> <strong>{</strong></p>
<p><strong>font-family:</strong>arial<strong>;</strong></p>
<p><strong>font-size:</strong> <strong>12px;</strong></p>
<p><strong>color:</strong> blue<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

<span class="mark">Här får selektorn p</span>

|  |  |  |
|:---|:---|:---|
| **Egenskap** | **Värde** | **Betydelse** |
| font-family | <span class="mark">arial</span> | <span class="mark">Typsnittet arial</span> |
| font-size | <span class="mark">12px</span> | <span class="mark">12px teckenstorlek</span> |
| color | <span class="mark">blue</span> | <span class="mark">blå textfärg</span> |

## 2.2 Placering av CSS

En stilmall kan infogas på en sida på tre olika sätt

- Som extern fil (rekommenderat)

- Direkt på sidan i headern

- inuti ett element som ett attribut

### Infoga css som attribut

Denna metod bör undvikas då man får gå in på många ställen för att korrigera ändringar. Används endast vid enstaka tillfällen då det känns omotiverat att skapa en separat stilmall för elementet.

|  |
|:---|
| **\<p** style = "color: green; font-size:16px;"**\>**stycketext**\</p\>** |

### Infoga css direkt på sidan

Kan användas på en webbplats med få sidor. Även denna metod bör undvikas (se ovan). Stilmallen skall placeras i *head*. När jag anger font-family så skriver jag in olika typsnitt som separeras av kommatecken. Detta är vanligt då vissa datorer inte stödjer alla typsnitt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;style&gt;</strong></p>
<p><strong>h1{</strong></p>
<p><strong>font-family:</strong>"Courier New"<strong>,</strong> Courier<strong>,</strong> <strong>monospace;</strong></p>
<p><strong>font-size:</strong> <strong>26px;</strong></p>
<p><strong>color:</strong> blue<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>p{</strong></p>
<p><strong>font-family:</strong>arial<strong>,</strong> Helvetica<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>font-size:</strong> <strong>12px;</strong></p>
<p><strong>color:</strong> black<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>&lt;/style&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p></td>
</tr>
</tbody>
</table>

### Infoga css som extern fil

Denna metod är den optimala, en ändring på ett ställe slår igenom på alla sidor på webbplatsen. Skriv in följande rad i *head* på de sidor som skall använda stilmallen.

|                                                             |
|:------------------------------------------------------------|
| **\<link** rel="stylesheet" href="css/styleSheet.css"**\>** |

I detta fall ligger css-filen *styleSheet.css* i underkatalogen *css*.

En annan fördel är ***separation av logik***. Här separeras den semantisk html från form och layout som placeras i css-filen.

## 2.3 Lådmodellen

Alla html element kan betraktas som en låda med följande egenskaper.

![](../.img/03-css-grunder/css-grunder-1.png)

*Margin* och *padding*, liksom *border* kan anges på två olika sätt i css

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>section{</strong></p>
<p>width: 200px;</p>
<p>height: 30px;</p>
<p><strong>margin-bottom:</strong> <strong>10px;</strong></p>
<p><strong>margin-top:</strong> <strong>5px;</strong></p>
<p><strong>margin-right:</strong> <strong>8px;</strong></p>
<p><strong>margin-left:</strong> <strong>12px;</strong></p>
<p><strong>padding-top:</strong> <strong>5px;</strong></p>
<p><strong>padding-right:</strong> <strong>8px;</strong></p>
<p><strong>padding-bottom:</strong> <strong>10px;</strong></p>
<p><strong>padding-left:</strong> <strong>12px;</strong></p>
<p><strong>border:</strong> <strong>thin</strong> <strong>solid</strong> <strong>#060000;</strong> <em>/* Storlek, typ och färg */</em></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

eller alternativt

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>section{</strong></p>
<p>width: 200px;</p>
<p>height: 20px;</p>
<p><strong>margin:</strong> <strong>5px</strong> <strong>8px</strong> <strong>10px</strong> <strong>12px;</strong></p>
<p><strong>padding:</strong> <strong>5px</strong> <strong>8px</strong> <strong>10px</strong> <strong>12px;</strong></p>
<p><strong>border:</strong> <strong>thin</strong> <strong>solid</strong> <strong>#060000;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Både rubrik-elementen *\<h1\>, \<h2\>, ...,\<h6\>* och *\<p\>* har förinställda värden på margin, bottom och top. Om du tycker avståndet mellan olika stycken eller rubrik/stycke är för stort, så ändra *margin-bottom* och/eller *margin-top*.

Margin anger avstånd till sidans kanter eller andra element.

Det är vanligt att man vill ha samma marginal och utfyllnad (padding) runt elementet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>margin</strong> <strong>5px;</strong><br />
<strong>padding:</strong> <strong>3px;</strong></td>
</tr>
</tbody>
</table>

### Box-Sizing

När man anger bredden på ett element så är det inte den faktiska bredden. Här måste man lägga till padding och border för att få den riktiga bredden på behållaren. Detta ställer till problem om man vill att två boxar skall ligga bredvid varandra med bredderna 50%. här är det lätt att den faktiska bredden blir mer än 50%, var på den andra boxen “trillar ner” och inte längre ligger bredvid den andra. Detta då den inte får plats. Alternativt får man “scrolla” i sidled, vilket är irriterande.

I och med CSS3 finn det en lösning för detta,

|                                         |
|-----------------------------------------|
| box**-**sizing**:** **border-**box**;** |

Detta leder till att elementet inkluderar padding och border när man anger bredden.

### Nollställa alla element

För att ange alla html-element som *selektor* kan man använda ***\*-tecknet***. Nedan nollställs alla marginaler och utfyllnad samt tilldelas *border-box* för enklare breddberäkningar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>*{</strong></p>
<p>box<strong>-</strong>sizing<strong>:</strong> <strong>border-</strong>box<strong>;</strong></p>
<p><strong>margin:0;</strong></p>
<p><strong>padding:0;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Tänk på att nu måste alla element tilldelas värden på *margin* och *padding* om dessa inte skall vara 0.

## 2.4 Typsnitt, justering och storlek

### Textfärg

Textfärg anges med egenskapens color.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>h1</strong> <strong>{</strong></p>
<p><strong>color:</strong> blue<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### Storlek på text

Storleken på olika element kan anges på olika sätt. Jag har använt px, vilket ger kontroll över sidans layout. **Tyvärr så är inte 1 px alltid 1 px**. Med Mobiler med högupplösta skärmar skulle text med 12 px storlek knappt vara synlig. Dessa typer av enheter har behov av att skala om storlekar. Därför bör man i största möjliga mån använda relativa storlekar som rem, em och %.

Nedan anges de vanligaste metoderna för att påverka teckenstorlek.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>px</strong> - pixlar (pixels) - samma enhet som skärmens upplösning. Bra för t.ex. linjetjocklekar.</p>
<p><strong>pt</strong> - Punkter (point) - 1 pt är lika med 1/72 inch</p>
<p><strong>em</strong> - relativ till andra element</p>
<p><strong>rem</strong> - relativ root, html</p>
<p><strong>%</strong> - Procent - relativ till andra element</p></td>
</tr>
</tbody>
</table>

Om du använder *rem* som storlek så utgår den från sidans default-storlek, vilket är 16 px. Om du vill ha ett element med storleken 12px så anger man 12/16 = 0.75rem.

För att underlätta att ange storlekar brukar man sätta typsnittsstorleken till 62.5% för html-elementet, dokumentroten. Då motsvarar 1 rem 10px.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>html{</strong></p>
<p><strong>font-size:</strong> <strong>62.5%;</strong></p>
<p><strong>}</strong></p>
<p><strong>body{</strong></p>
<p><strong>font-family:</strong>Arial<strong>,</strong> Helvetica<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>font-size:</strong> <strong>1.4</strong>rem<strong>;</strong> <em>/* 14px */</em></p>
<p><strong>}</strong></p>
<p><strong>h1{</strong></p>
<p><strong>font-family:</strong>Arial<strong>,</strong> Helvetica<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>font-size:</strong> <strong>3</strong>rem<strong>;</strong> <em>/* 30px */</em></p>
<p><strong>}</strong></p>
<p><strong>h2{</strong></p>
<p><strong>font-family:</strong>Arial, Helvetica<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>font-size:</strong> <strong>2.6</strong>rem<strong>;</strong> <em>/* 26px */</em></p>
<p><strong>}</strong></p>
<p><strong>p{</strong></p>
<p><strong>font-family:</strong> Georgia<strong>,</strong> Times<strong>,</strong> "Times New Roman"<strong>,</strong> <strong>serif;</strong> <em>/* 14px se</em></p>
<p><em>body */</em></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

**Läs mer på: [<u>https://www.w3.org/Style/Examples/007/units.en.html</u>](https://www.w3.org/Style/Examples/007/units.en.html)**

### Typsnitt

När man anger typsnittet för ett element bör man även ange alternativa typsnitt och avsluta med typsnittsfamiljen. Detta om en webbläsare inte stödjer ett visst typsnitt. Se exemplet ovan.

Det finns ett antal olika typsnittsfamiljer.

|  |  |
|:---|:---|
| **Typsnittsfamilj** | **Exempel** |
| serif | The quick brown fox jumps over the lazy dog. 0123456789 |
| sans-serif | The quick brown fox jumps over the lazy dog. 0123456789 |
| monospace | The quick brown fox jumps over the lazy dog. 0123456789 |

#### Skillnaden mellan serif och sans-serif

![](../.img/03-css-grunder/css-grunder-2.png)

Det är viktigt att du undersöker hur lättlästa dina typsnitt är på olika skärmar. Typsnitt ur familjen sans-serif är lättläst på skärmar. Men idag med högupplösta skärmar fungerar det även bra med serif-typsnitt.

Exempel på typsnitt som tillhör familjerna serif och sans-serif är

|                     |                                           |
|---------------------|-------------------------------------------|
| **Typsnittsfamilj** | **Typsnitt**                              |
| serif               | Times New Roman, georgia                  |
| sans-serif          | arial, helvetica, verdana, geneva, tahoma |

#### Kursiv text

|                             |
|-----------------------------|
| font-style**:** italic**;** |

#### Fet text

|                           |
|---------------------------|
| font-style**:** bold**;** |

### Justering av text

###

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>text-align: left; /* Vänster */</p>
<p>text-align: right; /* Höger */</p>
<p>text-align: center; /* Centrerad */</p>
<p>text-align: justify; /* Utdragen */</p></td>
</tr>
</tbody>
</table>

## 2.5 Deklaration av flera element

### Element med samma egenskaper

Ofta har många element samma egenskaper, som typsnitt och färg. Dessa kan då deklareras samtidigt för att senare specificera varje enskilt element.

Varje element (selektor) separeras med ett komma.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>h1,</strong> <strong>h2,</strong> <strong>h3,</strong> <strong>p{</strong></p>
<p><strong>font-family:</strong> Verdana<strong>,</strong> Geneva<strong>,</strong> Arial<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>color:</strong> black<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>h1</strong> <strong>{</strong></p>
<p><strong>font-size:</strong> <strong>3</strong>rem<strong>;</strong></p>
<p><strong>margin-bottom:</strong> <strong>0.5</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>p{</strong></p>
<p><strong>font-size:</strong> <strong>1</strong>rem<strong>;</strong></p>
<p><strong>margin-bottom:</strong> <strong>0.3</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### Element i element

Ett problem som kan uppstå är när man vill ge exempelvis rubriker i ett annat element med annat format än den som angetts för h1, h2 .. Exempel på detta är artiklar. Lösningen är följande

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>article</strong> <strong>h2{</strong></p>
<p><strong>font-family:</strong>Verdana<strong>,</strong> Geneva<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>font-size:</strong> <strong>1em;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Ange elementet följt av det element som skall ha en annan formatering inuti elementet. I detta fall får rubriken *h1* ett annat format i en *article*.

### Exempel med tabeller och kantlinjer

För att skapa snygga kantlinjer i en tabell kan man använda följande formatmall.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>table{</strong></p>
<p><strong>border-collapse:collapse;</strong></p>
<p><strong>}</strong></p>
<p><strong>table,</strong> <strong>td,</strong> <strong>th{</strong></p>
<p><strong>border:</strong> <strong>1px</strong> <strong>solid</strong> black<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 2.6 Bakgrunder

### Färger

Ett element kan tilldelas en bakgrundsfärg.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>body</strong> <strong>{</strong></p>
<p><strong>background-color:#aeaeae;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Här används ett alternativt sätt att ange en färg. Färgen anges med \# följt av ett 6-siffrigt hexadecimalt tal. Mer om detta senare!

### Bakgrundsbilder

Vi antar att bilden heter *bg.jpg* och ligger i undermappen *img*. Bakgrundsbilden kommer att repeteras både horisontalt och vertikalt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>body</strong> <strong>{</strong></p>
<p><strong>background-image:</strong>url(img/bg.jpg')<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### ![](../.img/03-css-grunder/css-grunder-3.png)\

Följande gör att bilden endast repeteras i x-led. För y-led skriver man *repeat-y*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>body</strong> <strong>{</strong></p>
<p><strong>background-image:</strong>url('img/bg.jpg')<strong>;</strong></p>
<p><strong>background-repeat:repeat-x;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

För att ge bakgrundsbilden en fast position på sidan deklarerar man enligt nedan. I vårt fall kommer bilden ligga längst ner i högra hörnet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>body</strong> <strong>{</strong></p>
<p><strong>background-image:</strong>url('bilder/bg.jpg')<strong>;</strong></p>
<p><strong>background-repeat:no-repeat;</strong></p>
<p><strong>background-position:right</strong> <strong>bottom;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Följande alternativ på "*background-position"* ger placeringar av bakgrundsbilden som figuren visar.

![](../.img/03-css-grunder/css-grunder-4.png)

Man kan även skriva allt med en deklaration

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>body</strong> <strong>{</strong></p>
<p><strong>background:#aeaeae</strong> url('bilder/bg.jpg') <strong>no-repeat</strong> <strong>right</strong> <strong>bottom;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 2.7 Class och Id

### Class

En klass kan användas för att ge html-element ett annat format. Namnet på den klass man skapar är valfri, men skall alltid börja med en **punkt**.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>.warning <strong>{</strong></p>
<p><strong>font-weight:</strong> <strong>bold;</strong></p>
<p><strong>color:</strong> red<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

På sidan kan denna klass användas som som koden nedan visar. Tänk på att punkten inte skall vara med.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Welcome ..<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite vanlig text<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p</strong> class="warning"<strong>&gt;</strong>Varning för ….<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p></td>
</tr>
</tbody>
</table>

Klassen går att använda på alla element. Om man vill att klassen endast skall gå att använda med *p* elementet skriver man.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>p</strong>.warning <strong>{</strong></p>
<p><strong>font-weight:</strong> <strong>bold;</strong></p>
<p><strong>color:</strong> red<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### Id

Id påminner om class, men går endast att använda på ***ett*** ***element*** per sida. Används ofta i javascript för att identifiera ett specifikt element. I css filen kan en deklaration se ut som nedan. Namnet skall alltid börja med tecknet "#".

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>#warning <strong>{</strong></p>
<p><strong>font-weight:</strong> <strong>bold;</strong></p>
<p><strong>color:</strong> red<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

På sidan kan det se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Welcome ..<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite vanlig text<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p</strong> id="warning"<strong>&gt;</strong>Varning 1 för ….<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p</strong> id="warning"<strong>&gt;</strong>Varning 2 för ….<strong>&lt;/p&gt;</strong> <em>&lt;!-- DETTA INTE TILLÅTET!!! --&gt;</em></p>
<p><strong>&lt;/body&gt;</strong></p></td>
</tr>
</tbody>
</table>

## 2.8 Pseudo-klasser/element

### Pseudo-klasser

Pseudoklasser används för effekter till ett elements olika tillstånd. Det vanligaste är länkens olika tillstånd. Först anges namnet på elementet sedan tecknet ":" följt av pseudo-klassen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>a</strong> <strong>{</strong></p>
<p><strong>font-family:</strong>Verdana<strong>,</strong> Geneva<strong>,</strong> Arial<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>font-size:</strong> <strong>0.75rem;</strong></p>
<p><strong>text-decoration:</strong> <strong>none;</strong> <em>/* länken blir INTE understruken */</em></p>
<p><strong>}</strong></p>
<p><strong>a:link</strong> <strong>{color:</strong>blue<strong>;}</strong></p>
<p><strong>a:visited</strong> <strong>{color:</strong>grey<strong>;}</strong></p>
<p><strong>a:hover</strong> <strong>{color:</strong>red<strong>;}</strong></p>
<p><strong>a:active</strong> <strong>{color:</strong>yellow<strong>;}</strong></p></td>
</tr>
</tbody>
</table>

Det är viktigt att pseudo-klasserna för en länk anges i rätt ordning.

Länktexten kommer i detta fall ändra färg beroende på vad användaren gör. Om musen ligger över länken blir den röd och besökta länkar får färgen grå.

Det första i formatmallen anger det gemensamma formatet för länkar och dess pseudo-klasser.

pseudo-klaserna *hover* och *active* fungerar även till andra html-element. För att underlätta att läsa en tabell kan man byta bakgrundsfärgen till en tabellrad där musen ligger över; *hover*.

Fler pseudo-klasser: [<u>https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors</u>](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors)

### Pseudo-element

Pseudo-element används för att formge delar av ett element. Det kan vara första bokstaven eller första raden mm. Först anges namnet på elementet sedan tecknet "::" följt av pseudo-elementet. För att minska problemet med att utvecklare inte ser skillnaden mellan pseudo-klass och pseudo-element kan man använda ett ":" i bägge fallen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>p</strong> <strong>{</strong></p>
<p><strong>font-family:</strong>Verdana<strong>,</strong> Geneva<strong>,</strong> Arial<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>font-size:</strong> <strong>1.2</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>p::first-letter</strong> <strong>{font-size:</strong> <strong>2.4</strong>rem<strong>;}</strong></p>
<p><strong>p::first-line</strong> <strong>{color:</strong>grey<strong>;}</strong> <em>/* Eller p:first-line */</em></p></td>
</tr>
</tbody>
</table>

Resultat

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">Första raden och<br />
andra raden i ett stycke (p)</td>
</tr>
</tbody>
</table>

Fler pseudo-klasser: [<u>https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-elements</u>](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-elements)

## 2.9 Flytande element (float)

För att få en text eller andra element att flyta runt en bild kan man använda egenskapen *float*. I detta fall kommer bilden att ligga till höger och texten flyta runt den.

Jag har även lagt till en ram samt skapat lite avstånd (*margin*) runt bilden, för att inte texten skall ligga ända inpå.

Texten är marginaljusterad (justify).

<table style="width:76%;">
<colgroup>
<col style="width: 76%" />
</colgroup>
<tbody>
<tr>
<td><h3 id="section-2"><img src="../.img/03-css-grunder/css-grunder-5.png" /></h3></td>
</tr>
</tbody>
</table>

Bildens css

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>img</strong>.picRight<strong>{</strong></p>
<p><strong>float:right;</strong></p>
<p><strong>border:</strong> <strong>0.1</strong>rem <strong>solid</strong> black<strong>;</strong></p>
<p><strong>margin:</strong> <strong>1</strong>rem</p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Bilden placeras ovanför de element som skall flyta runt den.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;main&gt;</strong></p>
<p><strong>&lt;article&gt;</strong></p>
<p><strong>&lt;h2&gt;</strong>Bild som flyter till höger<strong>&lt;/h2&gt;</strong></p>
<p><strong>&lt;img</strong> src="img/hbSmall.png" alt="Henrik Bygren" class="picRight"<strong>&gt;<br />
</strong></p>
<p><strong>&lt;p&gt;</strong>In auctor quam lacus, sit amet aliquet felis dapibus sit amet. In luctus enim</p>
<p>quis ante ornare consectetur ac quis lacus. Cras luctus …..</p>
<p><strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong></p>
<p>Cum sociis natoque penatibus et magnis dis parturient montes, nascetur</p>
<p>ridiculus mus. Morbi non massa vel purus efficitur maximus. Proin quis porta</p>
<p>nisl, at auctor sapien. ……</p>
<p><strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/article&gt;</strong></p>
<p><strong>&lt;/main&gt;</strong></p></td>
</tr>
</tbody>
</table>

### Clear

Om vi lägger in en sidfot. längst ner på sidan kan följande inträffa, bilden lägger sig över sidfoten.

|                                               |
|:----------------------------------------------|
| ![](../.img/03-css-grunder/css-grunder-6.png) |

För att fixa detta tilldelar vi sidfoten egenskapen *clear* med värdet *both*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>footer{</strong></p>
<p><strong>border:</strong> <strong>0.1</strong>rem <strong>solid</strong> black<strong>;</strong></p>
<p><strong>background-color:</strong> grey<strong>;</strong></p>
<p><strong>clear: both;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

|                                               |
|:----------------------------------------------|
| ![](../.img/03-css-grunder/css-grunder-7.png) |

# 3 Inline- och block-element

De flesta html-elementen kan delas in i två grupper beroende på deras egenskaper, *inline* och *block*. För att kunna skapa en bra layout är det viktigt att känna till dessa och deras egenskaper.\
resurs: [<u>https://www.w3schools.com/html/html_blocks.asp</u>](https://www.w3schools.com/html/html_blocks.asp)

## 3.1 Block-element

Alla blockelement föregås och avslutas med en radbrytning. Det innebär att om man lägger flera blockelement efter varandra så staplas dom på varandra. Om inget anges så upptar elementet 100% av tillgänglig yta. Det går dock att sätta en bredd och höjd på dessa element.

### Exempel på block-element

|  |
|----|
| h1-h6, p, header, main, footer, section, article, aside, nav, table, ol, ul, li, address, div mfl |

## 3.2 Inline-element

Inline-element upptar bara den yta som behövs för att visa innehållet i elementet. Dessa har inga inbyggda radbrytningar. Det går inte att påverka storleken med *width* och *height*.

### Exempel på inline-element

|                                              |
|:---------------------------------------------|
| a, img, sub, sup, code, br, label, span mfl. |

## 3.3 Inline-block-elementet

Webbsidan nedan visar block-element med blåa kantlinjer och inline-element med röda kantlinjer. Detta för att visa dess olika egenskaper.

Nackdelen med inline-element är att man inte kan ange bredd och höjd för dessa. Blockelement har nackdelen att dessa inte kan placeras bredvid varandra.

![](../.img/03-css-grunder/css-grunder-8.png)

De tre blockelementen i blå, röd och gul färg skulle man vilja placera bredvid varandra. Detta skulle vara möjligt genom att använda *float: left* på blocken. Ett annat sätt är att utnyttja ett 3:e tillstånd, ***inline-block***. Inline-block har samma egenskaper som inline men med möjlighet att ange höjd och bredd.

För att få de 3 boxarna att ligga bredvid varandra tilldelas dessa egenskapen *display* med värdet *inline-block*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>section.box<strong>{</strong></p>
<p><strong>display:</strong> <strong>inline-block;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Nästa stilmall visar övriga regler för att boxarna skall få plats på en rad.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>*{</strong></p>
<p>box<strong>-</strong>sizing<strong>:</strong> <strong>border-</strong>box<strong>;</strong></p>
<p><strong>}</strong></p>
<p>section.box<strong>{</strong></p>
<p><strong>display:</strong> <strong>inline-block;</strong></p>
<p><strong>vertical-align:top; /** VIKTIGT! */</strong></p>
<p><strong>width:</strong> <strong>32.5%;</strong></p>
<p><strong>color:</strong> black<strong>;</strong></p>
<p><strong>margin-left:</strong> <strong>1.25%;</strong></p>
<p><strong>margin-right:</strong> <strong>0;</strong></p>
<p><strong>background-color:</strong> red<strong>;</strong></p>
<p><strong>height:</strong> <strong>10</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p>section.box<strong>:first-child{</strong></p>
<p><strong>margin-left:0;</strong></p>
<p><strong>background-color:</strong> DeepSkyBlue<strong>;</strong></p>
<p><strong>}</strong></p>
<p>section.box<strong>:last-child{</strong></p>
<p><strong>background-color:</strong> yellow<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Resultatet

![](../.img/03-css-grunder/css-grunder-9.png)

Tänk på att boxarna måste ligga kloss-i-kloss annars skapas ett mellanrum mellan boxarna. Detta gör det svårt att beräkna bredder för att klara totalbredden 100%.

# 4 Färger

När man skall ange färger i html kan man antingen ange [<u>W3C’s färgnamn</u>](https://www.w3.org/TR/css3-color/#svg-color) eller dess hexadecimala värde.

De 16 grundfärgerna är i bokstavsordning

aqua, black, blue, fuchsia, gray, green, lime, maroon, navy, olive, purple, red, silver, teal, white och yellow

Totalt finns 140 färgnamn som alla moderna webbläsare kan tolka.

För att ange gul bakgrundsfärg för en tabellrad skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>tr{</strong></p>
<p><strong>background-color:</strong> yellow<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 4.1 RGB

Färger kan anges med mängden rött (R), grönt (G) och blått (B) som skall ”blandas”, med tal mellan 0 och 255. Oftast anges dessa tal med det hexadecimala talsystemet (hex). Hex-tal består av siffror mellan 0 och 15. Eftersom vår största siffra är 9 blir tian i hex **a**.

Hexadecimala siffror: 0, 1, 2, 3, …, 8, 9, a, b, c, d, e, f

För att ange en färg behövs två siffror för varje grundfärg, totalt 6 siffror. Före varje färg skriver man tecknet ”**\#**”.

<table style="width:42%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 10%" />
<col style="width: 11%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><p>#</p></td>
<td style="text-align: center;"><p>ff</p>
<p><strong>RÖD</strong></p></td>
<td style="text-align: center;"><p>1a<br />
<strong>GRÖN</strong></p></td>
<td style="text-align: center;"><p>b2<br />
<strong>BLÅ</strong></p></td>
</tr>
</tbody>
</table>

### Exempel på några olika färger

|                            |              |             |
|:---------------------------|:-------------|:------------|
| **Färg**                   | **Färgnamn** | **Hex rgb** |
| <span class="mark"></span> | black        | \#000000    |
| <span class="mark"></span> | silver       | \#C0C0C0    |
| <span class="mark"></span> | gray         | \#808080    |
| <span class="mark"></span> | white        | \#FFFFFF    |
|                            | maroon       | \#800000    |
| <span class="mark"></span> | red          | \#FF0000    |
|                            | purple       | \#800080    |
| <span class="mark"></span> | fuchsia      | \#FF00FF    |
|                            | green        | \#008000    |
| <span class="mark"></span> | lime         | \#00FF00    |
| <span class="mark"></span> | olive        | \#808000    |
| <span class="mark"></span> | yellow       | \#FFFF00    |
| <span class="mark"></span> | navy         | \#000080    |
| <span class="mark"></span> | blue         | \#0000FF    |
| <span class="mark"></span> | teal         | \#008080    |
| <span class="mark"></span> | aqua         | \#00FFFF    |

# 5 CSS-variabler

När man arbetar i större projekt är många css-egenskaper gemensamma för en mängd olika element i projektet. Skall man ändra på en egenskap får man även göra detta på flera olika ställen i css-filerna. Detta gäller oftast färger och typsnitt.

Deklaration av css-variabler globalt. Bör skrivas längst upp i css-filen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>:root {</strong></p>
<p><strong>--main-font: Roboto, "Open Sans", Arial, Helvetica, sans-serif;</strong></p>
<p><strong>--first-color: white;</strong></p>
<p><strong>--second-color: #3a3a3a;</strong></p>
<p><strong>--third-color: #d81e18;</strong></p>
<p><strong>--font-color: black;</strong></p>
<p><strong>--light-font-color: #cecece;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Användning av css-variabler

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>body {</p>
<p>font-size: 1.4rem;</p>
<p>font-family: var(--main-font);</p>
<p>background: var(--main-bg-color);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

|  |  |
|----|----|
| ![](../.img/03-css-grunder/css-grunder-10.png) | [<u>Testa ett färdigt exempel online</u>](https://codesandbox.io/p/sandbox/reverent-moon-7dv5rr?layout=%257B%2522sidebarPanel%2522%253A%2522EXPLORER%2522%252C%2522rootPanelGroup%2522%253A%257B%2522direction%2522%253A%2522horizontal%2522%252C%2522contentType%2522%253A%2522UNKNOWN%2522%252C%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522id%2522%253A%2522ROOT_LAYOUT%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522UNKNOWN%2522%252C%2522direction%2522%253A%2522vertical%2522%252C%2522id%2522%253A%2522clvaon2hx00062v6g9fvfm9qe%2522%252C%2522sizes%2522%253A%255B100%252C0%255D%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522EDITOR%2522%252C%2522direction%2522%253A%2522horizontal%2522%252C%2522id%2522%253A%2522EDITOR%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL%2522%252C%2522contentType%2522%253A%2522EDITOR%2522%252C%2522id%2522%253A%2522clvaon2hx00022v6gba3oolz5%2522%257D%255D%257D%252C%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522SHELLS%2522%252C%2522direction%2522%253A%2522horizontal%2522%252C%2522id%2522%253A%2522SHELLS%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL%2522%252C%2522contentType%2522%253A%2522SHELLS%2522%252C%2522id%2522%253A%2522clvaon2hx00032v6gjkp08ayq%2522%257D%255D%252C%2522sizes%2522%253A%255B100%255D%257D%255D%257D%252C%257B%2522type%2522%253A%2522PANEL_GROUP%2522%252C%2522contentType%2522%253A%2522DEVTOOLS%2522%252C%2522direction%2522%253A%2522vertical%2522%252C%2522id%2522%253A%2522DEVTOOLS%2522%252C%2522panels%2522%253A%255B%257B%2522type%2522%253A%2522PANEL%2522%252C%2522contentType%2522%253A%2522DEVTOOLS%2522%252C%2522id%2522%253A%2522clvaon2hx00052v6gyjva3odh%2522%257D%255D%252C%2522sizes%2522%253A%255B100%255D%257D%255D%252C%2522sizes%2522%253A%255B50%252C50%255D%257D%252C%2522tabbedPanels%2522%253A%257B%2522clvaon2hx00022v6gba3oolz5%2522%253A%257B%2522tabs%2522%253A%255B%257B%2522id%2522%253A%2522clvaon2hx00012v6gphddarau%2522%252C%2522mode%2522%253A%2522permanent%2522%252C%2522type%2522%253A%2522FILE%2522%252C%2522filepath%2522%253A%2522%252Findex.html%2522%257D%255D%252C%2522id%2522%253A%2522clvaon2hx00022v6gba3oolz5%2522%252C%2522activeTabId%2522%253A%2522clvaon2hx00012v6gphddarau%2522%257D%252C%2522clvaon2hx00052v6gyjva3odh%2522%253A%257B%2522tabs%2522%253A%255B%257B%2522id%2522%253A%2522clvaon2hx00042v6g5v09rejv%2522%252C%2522mode%2522%253A%2522permanent%2522%252C%2522type%2522%253A%2522UNASSIGNED_PORT%2522%252C%2522port%2522%253A0%252C%2522path%2522%253A%2522%252F%2522%257D%255D%252C%2522id%2522%253A%2522clvaon2hx00052v6gyjva3odh%2522%252C%2522activeTabId%2522%253A%2522clvaon2hx00042v6g5v09rejv%2522%257D%252C%2522clvaon2hx00032v6gjkp08ayq%2522%253A%257B%2522tabs%2522%253A%255B%255D%252C%2522id%2522%253A%2522clvaon2hx00032v6gjkp08ayq%2522%257D%257D%252C%2522showDevtools%2522%253Atrue%252C%2522showShells%2522%253Afalse%252C%2522showSidebar%2522%253Atrue%252C%2522sidebarPanelSize%2522%253A15%257D) |

# 6 Praktiskt tillämpning med html och css

Här kopplar vi ihop html och css med en tillämpning.

## 6.1 Webbplatsens tänkta layout

![](../.img/03-css-grunder/css-grunder-11.png)

## 6.2 Grundstommen

### HTML

HTML-koden utan textinnehåll.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>&lt;!DOCTYPE html&gt;</em></p>
<p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;meta</strong> charset="utf-8"<strong>&gt;</strong></p>
<p><strong>&lt;title&gt;</strong>Praktisk tillämpning med css<strong>&lt;/title&gt;</strong></p>
<p><strong>&lt;link</strong> rel="stylesheet" href="css/styleSheet.css"<strong>&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;header&gt;</strong></p>
<p><strong>&lt;/header&gt;</strong></p>
<p><strong>&lt;nav&gt;</strong></p>
<p><em>&lt;!-- Menyn --&gt;</em></p>
<p><strong>&lt;/nav&gt;</strong></p>
<p><strong>&lt;main&gt;</strong></p>
<p><strong>&lt;section</strong> class="mainBox"<strong>&gt;</strong></p>
<p><strong>&lt;section</strong> class="box"<strong>&gt;</strong></p>
<p><strong>&lt;/section&gt;&lt;section</strong> class="box"<strong>&gt;</strong></p>
<p><strong>&lt;/section&gt;&lt;section</strong> class="box"<strong>&gt;</strong></p>
<p><strong>&lt;/section&gt;</strong></p>
<p><strong>&lt;/main&gt;</strong></p>
<p><strong>&lt;footer&gt;</strong></p>
<p><strong>&lt;/footer&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
</tr>
</tbody>
</table>

### CSS

Alla element (**\***) skall tilldelas *border-box* för att underlätta beräkningar av verklig bredd. Dessutom nollställs marginaler och utfyllnad.

För att underlätta beräkning av storlekar i den relativa enheten rem tilldelas ***html*** typsnittsstorleken 62.5%. Då kommer 1.0 rem motsvara 10 px.

I **body** anger vi typsnitt och default-storlek på dessa. För att centrera sätts margin till auto. Minsta bredden sätts till 50 rem och största till 100 rem. Det innebär att sidan aldrig blir större än 100 rem. Om vi minskar bredden på webbläsarens fönster kommer vi få scrolla i sidled då bredden understiger 50 rem.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>*</strong> <strong>{</strong></p>
<p>box<strong>-</strong>sizing<strong>:</strong> <strong>border-</strong>box<strong>;</strong></p>
<p><strong>margin:</strong> <strong>0;</strong> <strong>padding:</strong> <strong>0;</strong></p>
<p><strong>}</strong></p>
<p><strong>html</strong> <strong>{</strong></p>
<p><strong>font-size:</strong> <strong>62.5%;</strong></p>
<p><strong>}</strong></p>
<p><strong>body {</strong></p>
<p><strong>font-size:</strong> <strong>1.4</strong>rem<strong>;</strong></p>
<p><strong>font-family:</strong> Arial<strong>,</strong> Verdana<strong>,</strong> <strong>sans-serif;</strong></p>
<p><strong>margin: auto;</strong></p>
<p><strong>min-width:</strong> <strong>50</strong>rem<strong>;</strong></p>
<p><strong>max-width:</strong> <strong>100</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 6.3 Rubriker i header

### HTML

I header kommer det finnas en huvudrubrik och en underrubrik.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;header&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Webbutveckling 1, css<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;h2&gt;</strong>- Praktiskt exempel med CSS<strong>&lt;/h2&gt;</strong></p>
<p><strong>&lt;/header&gt;</strong></p></td>
</tr>
</tbody>
</table>

### CSS

Inte så mycket att säga om detta. Sidhuvudet, **header**, skall ha svart bakgrund samt lite margin och padding som jag provat mig fram till.

Rubrikerna **h1** och **h2** i **header** skall ha vit respektive grå textfärg, samt lite annan formatering som testats fram.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>header</strong> <strong>{</strong></p>
<p><strong>background-color:</strong> black<strong>;</strong></p>
<p><strong>padding:</strong> <strong>1</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>header</strong> <strong>h1</strong> <strong>{</strong></p>
<p><strong>font-size:</strong> <strong>3</strong>rem<strong>;</strong></p>
<p><strong>font-weight:</strong> <strong>normal;</strong></p>
<p><strong>margin-bottom:</strong> <strong>0.3</strong>rem<strong>;</strong></p>
<p><strong>color:</strong> white<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>header</strong> <strong>h2</strong> <strong>{</strong></p>
<p><strong>font-size:</strong> <strong>1.4</strong>rem<strong>;</strong></p>
<p><strong>color:</strong> grey<strong>;</strong></p>
<p><strong>margin-left:</strong> <strong>1.4</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 6.4 Menyn i nav

### HTML

Det är brukligt att skapa menyer med en onumrerad lista, \<*ul\>*. Eftersom elementet \<*nav\>* representerar navigering placeras vår lista, meny, där. I varje list-element, *\<li\>*, placeras en länk, *\<a\>* till respektive undersida. Nu kommer jag inte länka till någon sida och använder därför \# som länkadress.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;nav&gt;</strong></p>
<p><strong>&lt;ul&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Hem<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>HTML<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>CSS<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Mobile First<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;li&gt;&lt;a</strong> href="#"<strong>&gt;</strong>Kontakt<strong>&lt;/a&gt;&lt;/li&gt;</strong></p>
<p><strong>&lt;/ul&gt;</strong></p>
<p><strong>&lt;/nav&gt;</strong></p></td>
</tr>
</tbody>
</table>

Anledningen till att jag skriver taggarna något annorlunda beror på att slut-tagg och start-tagg måste ligga intill varandra. Detta beror på att *li* senare kommer få värdet *inline-box* och då krävs detta för att undvika extra utrymmet som annars skapas.

### CSS

Menyn, **nav**, skall ha svart bakgrund.

Ett listelement, **li**, i en lista, **ol**, som är placerad i **nav** skall vara inline-block eftersom menyn skall vara horisontell. Dessutom skall inte listtecknet visas.

Länken **a** i listan ska vara block utan dekoration, understruken.

När musen ligger över länken, **a:hover**, skall bakgrunden växla till grå.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>nav{</strong></p>
<p><strong>background-color:</strong> black<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav</strong> <strong>ul</strong> <strong>li{</strong></p>
<p><strong>display:</strong> <strong>inline-block;</strong></p>
<p><strong>list-style-type:</strong> <strong>none;</strong></p>
<p><strong>color:</strong> white<strong>;</strong></p>
<p><strong>border:</strong> <strong>0.1</strong>rem <strong>solid</strong> grey<strong>;</strong></p>
<p><strong>margin-left:</strong> <strong>1</strong>rem<strong>;</strong></p>
<p><strong>margin-bottom:</strong> <strong>0.5</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav</strong> <strong>ul</strong> <strong>li</strong> <strong>a</strong> <strong>{</strong></p>
<p><strong>display:</strong> <strong>block;</strong></p>
<p><strong>color:</strong> white<strong>;</strong></p>
<p><strong>padding:</strong> <strong>0.5</strong>rem<strong>;</strong></p>
<p><strong>text-decoration:</strong> <strong>none;</strong></p>
<p><strong>}</strong></p>
<p><strong>nav</strong> <strong>ul</strong> <strong>li</strong> <strong>a:hover</strong> <strong>{</strong></p>
<p><strong>background-color:</strong> grey<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 6.5 Sidans huvudinnehåll i main

Här används main-elementet enbart för att markera var sidans huvudinnehåll börjar och slutar.

## 6.6 Första sektionen, *section class=”mainBox*”

### HTML

I denna sektion finns en rubrik, *h2*, och en förklarande text. Anledningen till att vi använder *h2* och inte *h1* är att *h1* endast bör förekomma 1 gång per sida. Detta är inget lag, utan diskuteras flitigt på nätet. Till höger “flyter” en bild. Den placeras över rubriken eftersom även rubriken flyter runt bilden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;section</strong> class="mainBox"<strong>&gt;</strong></p>
<p><strong>&lt;img src="img/htmlcss.png" alt="Logga" width="327" height="90"</strong></p>
<p><strong>class="right"&gt;</strong></p>
<p><strong>&lt;h2&gt;</strong>Lär dig webbutveckling på ett enkelt sätt<strong>&lt;/h2&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Denna webbplats är tänkt som en resurs till kursen Webbutveckling</p>
<p>1.<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Tanken är att alla bidrar med sina kunskaper och erfarenheter.<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/section&gt;</strong></p></td>
</tr>
</tbody>
</table>

### CSS

Först anges gemensamma egenskaper för alla sektioner, **section**.

Runbrik, **h2**, i en sektion, **section**, tilldelas egenskaper. liksom för ett stycke, **p**.

Däraefter skapas en klass för bilder, som gör att bilden flyter till höger.

sist skapas klassen **mainBox** som endast en sektion kan tilldelas.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>section</strong> <strong>{</strong></p>
<p><strong>margin-top:</strong> <strong>1.4</strong>rem<strong>;</strong></p>
<p><strong>padding:</strong> <strong>0.5</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>section</strong> <strong>h2{</strong></p>
<p><strong>font-size:</strong> <strong>2</strong>rem<strong>;</strong></p>
<p><strong>font-weight:</strong> <strong>normal;</strong></p>
<p><strong>margin-bottom:</strong> <strong>0.5</strong>rem</p>
<p><strong>}</strong></p>
<p><strong>section</strong> <strong>p{</strong></p>
<p><strong>margin-bottom:</strong> <strong>0.5</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>img</strong>.right <strong>{</strong></p>
<p><strong>float:right;</strong></p>
<p><strong>margin-right:</strong> <strong>2</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>section.mainBox {</strong></p>
<p><strong>background-color: green;</strong></p>
<p><strong>min-height: 10rem;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 6.7 Andra, 3:e och 4:e sektionen, *section class=”box*”

### HTML

Dessa sektioner innehåller också en rubrik, *h2*, och tillhörande text. Sektioner måste dock ligga kloss-i-kloss för att dessa kommer tilldelas värdet *inline-box*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>&lt;section</strong> class="box"<strong>&gt;</strong></p>
<p><strong>&lt;h2&gt;</strong>HTML<strong>&lt;/h2&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lär dig grunderna i html på endast 55 minuter!<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/section&gt;</strong></p>
<p><strong>&lt;section</strong> class="box"<strong>&gt;</strong></p>
<p><strong>&lt;h2&gt;</strong>CSS<strong>&lt;/h2&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>CSS på 2 x 60 minuter!<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Vi går igenom de vanligaste css-reglerna för att sedan fördjupa</p>
<p>oss i animation med css.<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/section&gt;</strong></p>
<p><strong>&lt;section</strong> class="box"<strong>&gt;</strong></p>
<p><strong>&lt;h2&gt;</strong>Mobile First<strong>&lt;/h2&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Gör din webbplats tillgänglig för alla med fokus på</p>
<p>mobila enheter.<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/section&gt;</strong></p></td>
</tr>
</tbody>
</table>

### CSS

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>section</strong>.box<strong>{</strong></p>
<p><strong>display:</strong> <strong>inline-block;</strong></p>
<p><strong>vertical-align:top;</strong></p>
<p><strong>width:</strong> <strong>32.5%;</strong></p>
<p><strong>margin-left:</strong> <strong>1.25%;</strong></p>
<p><strong>margin-right:</strong> <strong>0;</strong></p>
<p><strong>background-color:</strong> red<strong>;</strong></p>
<p><strong>min-height:</strong> <strong>10</strong>rem<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>section</strong>.box<strong>:nth-child(2){</strong></p>
<p><strong>margin-left:0;</strong></p>
<p><strong>background-color:</strong> DeepSkyBlue<strong>;</strong></p>
<p><strong>}</strong></p>
<p><strong>section</strong>.box<strong>:nth-child(4){</strong></p>
<p><strong>background-color:</strong> yellow<strong>;</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

## 6.8 Sidfoten i footer

Här hamnar endast ett kort stycketext.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;footer&gt;</p>
<p>&lt;p&gt;Webbutveckling 1,CSS&lt;/p&gt;</p>
<p>&lt;/footer&gt;</p></td>
</tr>
</tbody>
</table>

Försök fixa css för footer!

\
=

# 7 CSS-position

Med egenskapen "***position"*** anger man hur elementet positioneras, placeras ut på sidan. Ofta följer elementet flödet men kan placeras ut på olika sätt genom att ändra egenskapen. Defaultvärdet på ***position*** är ***static***.

Olika värden position kan anta

- **static**\
  Elementet är placerat i enlighet med flödet. top, right, bottom, left, och z-index har ingen effekt. Detta är standardvärdet.

- **relative**\
  Som ovan men top, right, bottom, left, och z-index fungerar.

- **absolute**\
  Elementet är inte placerat i enlighet med flödet. Förhåller sig enligt **top**, **right**, **bottom** och **left** i det element den befinner sig i (om ej static)

- **fixed**\
  Fixerad på position enligt top, right, bottom och left.

- **sticky**\
  Följer med när man scrollar som övriga element, men kan fixeras vid viss position.

För att förstå hur dessa värden påverkar positionen av element kan du titta på denna\
[![](../.img/03-css-grunder/css-grunder-12.png)](https://www.youtube.com/watch?v=NSiqkNTT7S4&list=PLJV19S69MnZpcsEkxM1lSrFzPUWyznDT8&index=2) [<u>film</u>](https://youtu.be/kIDIATE3--w).
