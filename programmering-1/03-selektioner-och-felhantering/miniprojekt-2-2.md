**I detta projekt har ni i uppgift att programmera logiken till delar av ett spel. Programmet bygger på att en grön kvadrat jagar en röd kvadrat. Vid träff avslutas spelet och statistik visas för hur snabbt den gröna kom ifatt den röda kvadraten. Uppgiften är att skapa AI:n för den jagande gröna kvadraten. Beslut måste fattas efter vad den röda kvadraten gör.\**

![](../.img/03-selektioner-och-felhantering/miniprojekt-2-2-1.png)

## Importera projektet

- Hämta filen [<u>Miniprojekt 2.2</u>](https://drive.google.com/file/d/0BwuO1EwfSGcNYTdlemJqY3pxRnM/view?usp=sharing&resourcekey=0-hDMdNcJtd8NXUXqEdjtISA)

- Öppna Eclipse och välj *File/Import...*

- Markera *Existing Projekts into Workspace* och klicka *Next\*
  ![](../.img/03-selektioner-och-felhantering/miniprojekt-2-2-2.png)

- Välj *Select archive file* och klicka på *Browse*. Leta rätt på den hämtade zip-filen.![](../.img/03-selektioner-och-felhantering/miniprojekt-2-2-3.png)\
  Klicka på *Finish*.

## Programmet

Ni kommer programmera i klassen GameLogic och metoden *updateGame*. Nedan visas klassen utan kommentarer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> GameLogic {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> updateGame(GameCanvas game){<img src="../.img/03-selektioner-och-felhantering/miniprojekt-2-2-4.png" /></p>
<p>// Er kod skrivs här!</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Varje gång spelet uppdateras körs koden som visas här ovan.

Den röda kvadratens rörelse är redan programmerad och rör sig slumpmässigt.

### Speciella metoder 

|                  |                                         |
|:-----------------|:----------------------------------------|
| **Metod**        | **Utför**                               |
| game.incX()      | Ökar grön kvadrats x-koordinat med 1    |
| game.decX()      | Minskar grön kvadrats x-koordinat med 1 |
| game.incY()      | Ökar grön kvadrats y-koordinat med 1    |
| game.decY()      | Minskar grön kvadrats y-koordinat med 1 |
| game.getMeX()    | returnerar grön kvadrats x-koordinat    |
| game.getMeY()    | returnerar grön kvadrats y-koordinat    |
| game.getEnemyX() | returnerar röd kvadrats x-koordinat     |
| game.getEnemyY() | returnerar röd kvadrats y-koordinat     |

## Uppgift

Projektet ni importerat är en testmiljö till det färdiga programmet. Skillnaden är att den röda kvadratens rörelser är för-programmerad. I den verkliga versionen kommer kvadraten styras med piltangenterna.

Genom att jämföra läget på den gröna och den röda kvadraten skall programmet fatta beslut om hur x och y koordinaten skall ändras för den gröna kvadraten. Målet är att träffa den röda kvadraten, då spelet är slut.

x- och y-koordinaterna får endast ökas eller minskas med 1 för varje uppdatering, se metoderna ovan.

***Börja med att prova de olika metoderna i tabellen***.

För att jämföra om de två kvadraterna är på samma position skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>if</strong>(game.getMeX() == game.getEnemyX() &amp;&amp; game.getMeY() == game.getEnemyY()){</p>
<p>// Kod!</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Detta test behövs inte, eftersom testet redan är inbyggt i programmet.

För att göra förflyttningar i x-led skriver man

|              |
|:-------------|
| game.incX(); |

Detta kommando gör att den gröna kvadraten förflyttar sig 1 steg åt höger vid varje uppdatering. När kvadraten kommer till högra kanten stannar den per automatik.

När programmering är klar skall ni importera projektet [<u>Miniprojekt 2.2 Release</u>](https://drive.google.com/file/d/0BwuO1EwfSGcNcjlwR0E2eG02Nmc/view?usp=sharing). Kopiera er klass, GameLogic, till projektet och testa att allt fungerar.

## Redovisning

Lämna in klassen GameLogic.java när den är färdig.

När alla är klara tävlar vid genom att spela 20 spel och se vilken grupp som nyttjar minst antal steg för träff.
