**Detta projekt bygger vidare på Miniprojekt 1. Spelet skall förbättras. Om du inte har importerat projektet finns det en länk till detta i Miniprojekt 1.**

## Programmet

I projektet kommer ni endast skriva kod i *GameUpdate.java*. I Klassen finns 4 variabler deklarerade.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong> greenX = 900, greenY = 200;</p>
<p><strong>int</strong> greyX = 10, greyY = 200;</p></td>
</tr>
</tbody>
</table>

Detta är koordinaterna för de två olika flygplanen, ett grått och ett grönt.

När en viss knapp trycks ner kommer den kod som är kopplad till knappen att köras.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>/**</p>
<p>* Anropas då vänster piltangent trycks ner</p>
<p>*/</p>
<p><strong>public</strong> <strong>void</strong> leftKey(){</p>
<p>greenX = 10;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här är koden som körs då vänster piltangent trycks ner.

Koordinatsystemet för en skärm är annorlunda mot ett vanligt koordinatsystem, då origo ligger i övre vänstra hörnet. Y-koordinaterna ökar positivt i vertikal riktning.

![](../.img/03-selektioner-och-felhantering/miniprojekt-2-1.png)

I vårt spel har nedre högra hörn koordinaten (1024; 720).

När en bild placeras ut på sin koordinat är det koordinaten för bildens övre vänstra hörn.

![](../.img/03-selektioner-och-felhantering/miniprojekt-2-1.png)

## Uppgift 1 (alla)

Om man kör programmet och trycket på knapparna för att styra planen, upptäcker man att dessa kan flyga utanför skärmen

***Uppgiften*** är att få planen att inte kunna lämna skärmen. För att lösa uppgiften måste man veta bredd och höjd på bilderna av planen. Undersök detta!

## ↑Uppgift 2 (utmaning)

Kollisionshantering är viktigt inom spelprogrammering. Som programmerare måste man kunna veta när två föremål kolliderar.

En metod för detta är att undersöka om bilderna ligger över varandra. Bilderna är rektangulära.

![](../.img/03-selektioner-och-felhantering/miniprojekt-2-2.png)

***Uppgiften*** är att när planen kolliderar skall koordinaterna för planen bli dess startläge.

För att klara denna uppgift är det viktigt att skissa i ett enkelt koordinatsystem.
