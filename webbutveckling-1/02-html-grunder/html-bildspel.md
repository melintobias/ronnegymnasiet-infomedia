## Bild 1

```text
WebbUtveckling 1
HTML
```

## Bild 2

```text
HTML 5
Ofta används ordet semantisk html. Med det menas att html-elementen skall användas för att beskriva dess innehåll. Det är viktigt att använda rätt element till rätt innehåll. Till exempel skall en rubrik använda <h1..6> beroende på om det är en huvudrubrik eller någon form av underrubrik och stycketext skall skrivas inom ett <p> element. Det är svårt och tidskrävande att använda korrekt semantisk html, men det lönar sig.
När det gäller SEO (Search Engine Optimization) har det visat sig att väl semantiskt skrivna webbsidor med ett vettigt innehåll är bästa strategin för att nå hög rakning hos sökmotorer.
```

## Bild 3

```text
Taggar och element
HTML  dokument beskrivs av element. De flesta  elementen består av en start (<p>) och sluttagg (</p>). Där emellan hittar man elementets innehåll.
Kommentarer, tolkas inte av webbläsaren
Döp huvudsidan till
index.html eller index.htm
<p>innehåll som beskrivs som ett stycke</p>
<!--­ Detta är en kommentar -->
<p>Lite stycke text ....</p>
```

## Bild 4

```text
Taggar och element
Element utan slut-tagg
<img>
Bädda in bilder
Är ett element som saknar sluttagg. Det används för att lägga till och visa bilder på en webbsida.
<br>
Skapa radbryt
Är ett element som saknar sluttagg. Det används för att tvinga fram en radbrytning i texten.
<hr>
Horisontell linje
Är ett element som saknar sluttagg. Det används ofta för att visuellt separera olika sektioner.
```

## Bild 5

```text
Attribut
<ahref="https://dn.se">Länk till DN</a>
<imgsrc=img/pelle.jpg"width="200"height="300"alt="Hund,Pelle">
<pstyle="font-family:arial;font-size:10px;color:blue;">
Tagg
Attribut
Egenskap
a
href
Sökväg till dokument.
img
src
Sökväg till bilden
width, height
Bildens bredd och höjd
alt
Alternativ Text, för synskadade och om bilden inte kan visas
p
style
CSS-formatering av elementet. Kommer mer senare!
```

## Bild 6

```text
Attribut
<ahref="https://dn.se">Länk till DN</a>
<imgsrc="img/pelle.jpg"width="200"height="300"alt="Hund, Pelle">
<pstyle="font-family: arial; font-size: 10px; color: blue;">
href (länk-taggen <a>)
Anger sökvägen till det dokument eller den webbsida som länken leder till.
src, width, height, alt (<img>)
Definierar bildens källa (src), dess dimensioner i pixlar, samt alternativ text (alt) för tillgänglighet och skärmläsare.
style (allmänna taggar som <p>)
Används för att lägga till direkt CSS-formatering för att styra färg, teckensnitt och storlek.
```

## Bild 7

```text
Grundstommen
<htmllang="sv">
Till html-taggen kan man även ange attributet lang,
```

![](../.img/02-html-grunder/html-bildspel-image4.png)

## Bild 8

```text
DokumentTypsDefinition (DTD)
Eftersom HTML och webbläsare som tolkar koder, har utvecklats genom åren, är det viktigt att tydligt ange vilken kodningsstandard (Doctype eller DTD) man använder. Detta för att få ett konsekvent utseende i olika webbläsare. Vi kommer uteslutande koda i "HTML5" formatet.
DokumentTyps-Definitionen placeras överst i ett html-dokument.
DTD för ett html5-dokument
<!DOCTYPE html>
```

## Bild 9

```text
Grundstommen för ett HTML 5 dokument
<!DOCTYPE html><htmllang="sv"><head><metacharset="utf-8"><title>HTML mall</title></head><body><header></header>
<nav></nav>
<main></main>
<footer></footer></body></html>
```

![](../.img/02-html-grunder/html-bildspel-image2.png)

![](../.img/02-html-grunder/html-bildspel-image3.png)

![](../.img/02-html-grunder/html-bildspel-image1.png)

## Bild 10

```text
Undvik div
Div-elementet har ingen semantisk betydelse.
Används enbart för formgivning.
Oftast kan andra element fungera. Tänk, vad sluter elementet in för typ av innehåll.
Använd aldrig
Taggar för att skapa ett visst utseende
<center></center> 					Formgivning sköts av css
<br><br>							Luft skapas med css
```

## Bild 11

```text
HTML 5 element
<!DOCTYPE>
<a>
<abbr>
<acronym>
<address>
<applet>
<area>
<article>
<aside>
<audio>
<b>
<base>
<basefont>
<bdi>
<bdo>
<big>
<blockquote>
<body>
<br>
<button>
<canvas>
<caption>
<center>
<cite>
<code>
<col>
<colgroup>
<command>
<datalist>
<dd>
<del>
<details>
<dfn>
<dir>
<div>
<dl>
<dt>
<em>
<embed>
<fieldset>
<figcaption>
<figure>
<font>
<footer>
<form>
<frame>
<frameset>
<h1> - <h6>
<head>
<header>
<hgroup>
<hr>
<html>
<i>
<iframe>
<img>
<input>
<ins>
<kbd>
<keygen>
<label>
<legend>
<li>
<link>
<map>
<mark>
<menu>
<meta>
<meter>
<nav>
<noframes>
<noscript>
<object>
<ol>
<optgroup>
<option>
<output>
<p>
<param>
<pre>
<progress>
<q>
<rp>
<rt>
<ruby>
<s>
<samp>
<script>
<section>
<select>
<small>
<source>
<span>
<strike>
<strong>
<style>
<sub>
<summary>
<sup>
<table>
<tbody>
<td>
<textarea>
<tfoot>
<th>
<thead>
<time>
<title>
<tr>
<track>
<tt>
<u>
<ul>
<var>
<video>
<wbr>
```

## Bild 12

```text
Goda råd vid kodning
Namnge filer och kataloger enligt nedan. Undvik å-ö och mellanslag.  Gärna Engelska!!om_mig.html / about_me.htmlomMig.html / aboutMe.htmlcssimagespages
Namnen skall vara beskrivandet av vad filen innehåller.Inte: bild_1.png, bild_2.png,...Utan: tax.png, cat.jpg, house.jpg, …
Minska bilder i ett bildbehandlingsprogram och inte med html-kod.
Skapa en logisk katalogstruktur.
Använd alltid alt-attributet till bilder.
Var noga med indrag när du kodar.
```
