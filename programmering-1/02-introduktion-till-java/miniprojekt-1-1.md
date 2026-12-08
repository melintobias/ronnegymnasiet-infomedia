**Detta projekt utgår från ett delvis färdigt spelprogram i 2D-miljö. I större programmeringsprojekt ingår ofta flera programmerare med olika uppgifter. Er uppgift är att skapa rörelserna i spelet.**

## Importera projektet

- Hämta filen [<u>Miniprojekt 1</u>](https://drive.google.com/file/d/0BwuO1EwfSGcNWVlwX0lMRDlrU2M/view?usp=sharing&resourcekey=0-9nJi8MIm5gaychW78clDew)

- Öppna Eclipse och välj *File/Import...*

- Markera *Existing Projects into Workspace* och klicka *Next\*
  ![](../.img/02-introduktion-till-java/miniprojekt-1-1-1.png)

- Välj *Select archive file* och klicka på *Browse*. Leta rätt på den hämtade zip-filen.![](../.img/02-introduktion-till-java/miniprojekt-1-1-2.png)\
  Klicka på *Finish*.

## Programmet

Spelprogram som arbetar med interaktiv grafik bygger på samma princip, en s.k. spelloop. Spelloopen kör samma kod om och om igen. Här lyssnar programmet efter vad spelaren trycker på för tangent, uppdaterar läget på spelfigurer och grafik.

### Flödeschema över ett spelprogram

![](../.img/02-introduktion-till-java/miniprojekt-1-1-3.png)

I projektet kommer ni endast skriva kod i *GameUpdate.java*. I Klassen finns 4 variabler deklarerade.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong> greenX = 900, greenY = 200;<img src="../.img/02-introduktion-till-java/miniprojekt-1-1-4.png" alt="shipGrey.png" /></p>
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
<p><strong>public</strong> <strong>void</strong> leftKey(){<img src="../.img/02-introduktion-till-java/miniprojekt-1-1-5.png" /></p>
<p>greenX = 10;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här är koden som körs då vänster piltangent trycks ner. Variabeln *greenX* får värdet 10. Detta innebär att det gröna planet flyttas till koordinaten (10; 200).

Koordinatsystemet för en skärm är annorlunda mot ett vanligt koordinatsystem, då origo ligger i övre vänstra hörnet. Y-koordinaterna ökar positivt i vertikal riktning.

![](../.img/02-introduktion-till-java/miniprojekt-1-1-5.png)

I vårt spel har nedre högra hörn koordinaten (1024; 720).

## Uppgift

Om man kör programmet och trycker på knapparna för att styra planen, upptäcker man att dessa hoppar mellan olika fasta positioner. Detta beror på att variablerna för flygplanens koordinater ändras till olika fasta värden.

Uppgiften är att få planen att röra sig mjukt över skärmen när man styr dessa med tangenterna.

Testa programmet på olika datorer med olika operativsystem. Följ guiden nedan.

## Exportera till körbar jar-fil

När ett program skall testas i andra miljöer är det lämpligt att exportera det till en självexekverande jar-fil. Programmet kan då distribueras till olika miljöer och startas med ett “dubbelklick”.

- Välj *File/Export…*\
  Markera *Java/Runable JAR file* som bilden visar. Klicka därefter på *Next*.\
  ![](../.img/02-introduktion-till-java/miniprojekt-1-1-6.png)

- I *Launch configuration* skall projektet och klassen med programmets main-metoden väljas.\
  ![](../.img/02-introduktion-till-java/miniprojekt-1-1-7.png)

- Kontrollera var det sparas innan du trycker på *Finish*.
