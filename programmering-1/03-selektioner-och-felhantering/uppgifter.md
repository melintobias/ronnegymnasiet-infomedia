# Teoriuppgifter

1.  Avgör om uttrycken är sanna eller falska. Ange i resultatet med nyckelorden *true* eller *false*.\
    Variabel **tal = 20**.

|             |              |     |                           |              |
|:------------|:-------------|-----|---------------------------|--------------|
| **Uttryck** | **Resultat** |     | **Uttryck**               | **Resultat** |
| tal \> 11   |              |     | tal \> 11 \|\| tal \< 20  |              |
| tal != 20   |              |     | tal \> 11 && tal \< 20    |              |
| tal == 20   |              |     | tal \> 11 && tal \<=20    |              |
| tal \<= 20  |              |     | !(tal \> 11 && tal \<=20) |              |

2.  Vad är skillnaden mellan if-else-satsen och switch-case-satsen?

3.  Varför fungerar inte följande kodrader som det är tänkt?

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>if</strong>(age = 10){</p>
<p>System.<em><strong>out</strong></em>.println("Grattis du fyller 10 år");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

4.  Ge ett exempel på hur man jämför två textsträngar om dessa är lika.

5.  Vad är det för speciellt med variabler av datatypen *boolean*?

6.  Vad är det för fel på koden nedan?\
    Ge förslag på ändringar så att koden fungerar som tänkt.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>double</strong> amount = 1000;</p>
<p><strong>if</strong>(amount &gt;= 1000){</p>
<p><strong>double</strong> rate = 0.05;</p>
<p>}<strong>else</strong>{</p>
<p>rate = 0.20;</p>
<p>}</p>
<p>amount += amount*rate;</p></td>
</tr>
</tbody>
</table>

# Praktiska uppgifter

### Uppgift 1

Skriv ett program som läser in längden i meter på en person. Om längden på personen överstiger 2 m skall “Basketspelare” skrivas ut, annars “Handbollsspelare”.

### Uppgift 2

Deklarera de två variablerna i exempel 7.2.1 som *int*. Se till att programmet tar hand om en nolldivision och talar om detta för användaren. Använd *try-catch*!

En nolldivision sker vid exempelvis 12/0, då kraschar programmet.

### Uppgift 3

Skapa ett program som läser in en ålder. Om åldern ligger mellan 35 och 50 år skall "Medelåldern" skrivas ut, annars skall “Du är inte i medelåldern” skrivas ut.

### Uppgift 4

Skriv ett program som läser in två heltal och skriver ut något av alternativen, det första är störst, de är lika stora eller det sista talet är störst.

### Uppgift 5

Skriv ett program som läser in 3 heltal. Programmet skall sedan skriva ut det minsta av talen.

### Uppgift 6

Vi ska göra en enkel översättare från svenska till engelska. Programmet ska kunna översätta fem svenska ord. Vilka ord, bestämmer du själv.

Programmet skall använda switch-case-satsen.

**Exempel på programkörningar**

\>Skriv ett ord som skall översättas: **Hund**

\>Hund blir **Dog** på engelska

-----------------------------------------------------

\>Skriv ett ord som skall översättas: **Apa**

\>**APA** finns inte i lexikonet

### ↗Uppgift 7

Programmet skall skriva ut följande beroende på åldern

|                     |                 |
|---------------------|-----------------|
| **Åldersintervall** | **Utskrift**    |
| age \< 30           | Ung             |
| 30 ≤ age \< 40      | Medelålder      |
| 40 ≤ age \< 65      | Övre medelådern |
| age ≥ 65            | gammal          |

### ↗Uppgift 8

Gör ett program som läser in ett belopp och kastar två tärningar. Tärningarnas värden skall visas upp på skärmen.

Programmet skall nu skriva ut följande.

1)  “Dubbelvinst” om ena tärningen visar en 1:a och andra en 6:a och skriva ut vinsten som blir 3 ggr beloppet.

2)  “Vinst” om summan av tärningarna blir 7 och skriva ut vinsten som blir 2 ggr beloppet.

3)  “Par” om bägge tärningarna visar samma resultat och skriva ut vinsten som blir samma som beloppet.

4)  I övriga fall visas “Förlust”

**Exempel på exekvering av programmet. Tecknet \> visar att en användare gör en inmatning, i detta fall beloppet.**

<table>
<tbody>
<tr>
<td><p><strong>Exekvering 1</strong></p>
<p>Hur mycket satsar du?<br />
&gt;100<br />
Tärning 1: 6<br />
Tärning 2: 1<br />
Dubbelvinst, 300 kr</p></td>
<td><p><strong>Exekvering 2</strong></p>
<p>Hur mycket satsar du?<br />
&gt;25<br />
Tärning 1: 4<br />
Tärning 2: 3<br />
Vinst, 50 kr</p></td>
</tr>
<tr>
<td><p><strong>Exekvering 3</strong></p>
<p>Hur mycket satsar du?<br />
&gt;20<br />
Tärning 1: 2<br />
Tärning 2: 2<br />
Par, 20 kr</p></td>
<td><p><strong>Exekvering 4</strong></p>
<p>Hur mycket satsar du?<br />
&gt;25<br />
Tärning 1: 6<br />
Tärning 2: 3<br />
Förlust</p></td>
</tr>
</tbody>
</table>

### ↑Uppgift 9

”Ett år i den allmänna västerländska tideräkningen (gregorianska kalendern) är skottår om det är jämnt delbart med 4, utom vid sekelskiften (jämna 100 år); då är året endast skottår om det är jämnt delbart med 400. År 1700, 1800, 1900, 2100, 2200 och 2300 är alltså inte skottår (vilket de dock är i julianska kalendern), medan år 1600, 2000 och 2400 är det.”[^1]

Planera hur du skall skapa ett program som kan avgöra om ett inmatat årtal är ett skottår. Använd pseudokod, aktivitetsdiagram eller liknande.

Skriv därefter programmet. Alla typer av fel skall hanteras av programmet.

[^1]: Wikipedia, *Skottår*, 2016, hämtad 2016-04-22, hämtat från [<u>https://sv.wikipedia.org/wiki/Skottår</u>](https://sv.wikipedia.org/wiki/Skott%C3%A5r)
