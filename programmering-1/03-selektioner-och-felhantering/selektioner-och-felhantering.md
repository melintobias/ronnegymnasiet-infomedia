**Selektioner gör det möjligt för programmet att ta olika “vägar” eller göra olika val beroende på ett viss tillstånd. Tillståndet testas genom ett villkor som antingen kan vara sant eller falskt, *true* eller *false*.**

Vi kommer titta på två olika selektioner, villkorssatser.

- **if-else-satsen**\
  Satsen kan leda programmet åt två olika riktningar. Riktningen beror på ett villkor som kan anta värdena *true* eller *false*.

- **switch-satsen**\
  Denna sats kan leda programmet åt flera olika riktningar. Är användbar i samband med olika menyval.

I slutet av häftet tittar vi på felhantering och då

- Eclipse’s debugger

- try-catch-satsen

# 1 Villkor och if-else-satsen

Vid ett vägval i programmet, selektion, kontrollerar programmet om ett **villkor** är sant eller falskt, ***true*** eller ***false***. Utifrån detta exekveras olika block.

#### Exempel 1.1

Om ett program skall avgöra om en person är myndig eller inte, måste vi undersöka om åldern är över eller under arton år.

Villkoret är, om den inmatade åldern är större än eller lika med 18, är personen myndig. Annars är personen omyndig.

I ett aktivitetsdiagram och med pseudokod kan det se ut på följande sätt.

<table style="width:96%;">
<colgroup>
<col style="width: 45%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<td><p><img src="../.img/03-selektioner-och-felhantering/selektioner-och-felhantering-1.png" /></p></td>
<td><blockquote>
<p>read <strong>age</strong></p>
<p>if <strong>age</strong> &gt;= 18</p>
<p>write "Myndig"</p>
<p>else</p>
<p>write "Omyndig"</p>
</blockquote></td>
</tr>
</tbody>
</table>

I Java kommer det se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> SeniorTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println("Ange din ålder:");</p>
<p><strong>int</strong> age = input.nextInt();</p>
<p><strong>if</strong>(age &gt;= 18){</p>
<p>System.<em><strong>out</strong></em>.println("Myndig");</p>
<p>}<strong>else</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("Omyndig");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Selektionen i programmet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>if</strong>(age &gt;= 18){<img src="../.img/03-selektioner-och-felhantering/selektioner-och-felhantering-1.png" /></p>
<p>System.<em><strong>out</strong></em>.println("Myndig");</p>
<p>}<strong>else</strong>{<img src="../.img/03-selektioner-och-felhantering/selektioner-och-felhantering-1.png" /></p>
<p>System.<em><strong>out</strong></em>.println("Omyndig");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här kommer programmet att utvärdera villkoret i if-satsen.

|            |
|------------|
| age \>= 18 |

Om villkoret utvärderas till *true*, så utförs koden i kod-blocket direkt efter. Om det i stället är *false* så utförs koden i kod-blocket efter else-satsen.

Ett villkor kan anta värdena *true* eller *false*. Tabellen visar olika värden på variabeln *age* och hur villkoret utvärderas.

|         |                |
|:-------:|:--------------:|
| **age** | **age \>= 18** |
|   15    |     false      |
|   18    |      true      |
|   20    |      true      |

# 2 Operatorer

Vi har redan tittat på en operator, *\>=* - operatorn. Operatorer är till för att kunna utvärdera olika villkor.

Vi kan dela in operatorerna i två grupper.

- Jämförande operatorer

- Logiska operatorer

## 2.1 Jämförande operatorer

Dessa operatorer används för att jämföra olika variabler och tal.

<table>
<tbody>
<tr>
<td style="text-align: left;"><strong>Operator</strong></td>
<td style="text-align: left;"><strong>Namn</strong></td>
<td style="text-align: left;"><strong>Exempel, age = 18</strong></td>
<td style="text-align: left;"><strong>Resultat</strong></td>
</tr>
<tr>
<td style="text-align: left;">==</td>
<td style="text-align: left;">Lika med</td>
<td style="text-align: left;">age == 15<br />
age == 18</td>
<td style="text-align: left;">false<br />
true</td>
</tr>
<tr>
<td style="text-align: left;">!=</td>
<td style="text-align: left;">Skilt ifrån</td>
<td style="text-align: left;">age != 15<br />
age != 18</td>
<td style="text-align: left;">true<br />
false</td>
</tr>
<tr>
<td style="text-align: left;">&gt;</td>
<td style="text-align: left;">Större än</td>
<td style="text-align: left;">age &gt; 15<br />
age &gt; 18</td>
<td style="text-align: left;">true<br />
false</td>
</tr>
<tr>
<td style="text-align: left;">&gt;=</td>
<td style="text-align: left;">Större än eller lika med</td>
<td style="text-align: left;">age &gt;= 15<br />
age &gt;= 18</td>
<td style="text-align: left;">true<br />
true</td>
</tr>
<tr>
<td style="text-align: left;">&lt;</td>
<td style="text-align: left;">Mindre än</td>
<td style="text-align: left;">age &lt; 15<br />
age &lt; 18</td>
<td style="text-align: left;">false<br />
false</td>
</tr>
<tr>
<td style="text-align: left;">&lt;=</td>
<td style="text-align: left;">Mindre än eller lika med</td>
<td style="text-align: left;">age &lt;= 15<br />
age &lt;= 18</td>
<td style="text-align: left;">true<br />
true</td>
</tr>
</tbody>
</table>

**Tänk på!!**

Operatorn som jämför likhet skrivs med dubbla likhetstecken, ==. Ett enkelt likhetstecken, =, används av de flesta programmeringsspråk för tilldelning. Att använda ett likhetstecken vid jämförelse är ett vanligt fel och alstrar inga felmeddelande, ett så kallat logiskt fel.

## 2.2 Logiska operatorer

När man vill undersöka flera villkor samtidigt kan man använda logiska operatorer.

I digitalteknik använder man logiska kretsar, vilka har samma funktion som de logiska operatorerna. Skillnaden är att i digitalteknik är 0 = false och 1= true. Att dessa likheter finns är inte så konstigt då datorn är byggd av digitala kretsar som endast förstår 1:or och 0:or.

<table style="width:96%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 31%" />
<col style="width: 15%" />
<col style="width: 17%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>Operator</strong></p></td>
<td><p><strong>Namn</strong></p></td>
<td><p><strong>Exempel, age = 18</strong></p></td>
<td><p><strong>Resultat</strong></p></td>
<td><p><strong>Kommentar</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>&amp;&amp;</p></td>
<td style="text-align: left;"><p>OCH</p></td>
<td><p>age &gt; 13 <strong>&amp;&amp;</strong> age &lt; 19<br />
age &gt; 13 <strong>&amp;&amp;</strong> age &lt; 17</p>
<p>age &gt; 19 <strong>&amp;&amp;</strong> age &lt; 65</p></td>
<td style="text-align: left;"><p>true<br />
false<br />
false</p></td>
<td><p>Bägge true<br />
En false<br />
Bägga false</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>||</p></td>
<td style="text-align: left;"><p>ELLER</p></td>
<td><p>age &gt; 13 <strong>||</strong> age &lt; 19<br />
age &gt; 13 <strong>||</strong> age &lt; 17</p>
<p>age &gt; 19 <strong>||</strong> age &lt; 65</p></td>
<td style="text-align: left;"><p>true<br />
true<br />
false</p></td>
<td><p>Bägge true<br />
En true<br />
Bägga false</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>!</p></td>
<td style="text-align: left;"><p>ICKE</p></td>
<td style="text-align: left;"><p><strong>!</strong>(age &gt; 13)<br />
<strong>!</strong>(age &gt;30)</p></td>
<td style="text-align: left;"><p>false<br />
true</p></td>
<td><p>true ⟶ false<br />
false ⟶ true</p></td>
</tr>
</tbody>
</table>

I digitalteknik används flitigt sanningstabeller. I tabellerna står A och B för olika villkor.

T = true, F = false

<table style="width:84%;">
<colgroup>
<col style="width: 32%" />
<col style="width: 32%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><p><strong>OCH</strong></p>
<table style="width:29%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 9%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><strong>A</strong></td>
<td style="text-align: center;"><strong>B</strong></td>
<td style="text-align: center;"><strong>A &amp;&amp; B</strong></td>
</tr>
<tr>
<td style="text-align: center;">T</td>
<td style="text-align: center;">T</td>
<td style="text-align: center;">T</td>
</tr>
<tr>
<td style="text-align: center;">T</td>
<td style="text-align: center;">F</td>
<td style="text-align: center;">F</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;">T</td>
<td style="text-align: center;">F</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;">F</td>
<td style="text-align: center;">F</td>
</tr>
</tbody>
</table></td>
<td style="text-align: center;"><p><strong>ELLER</strong></p>
<table style="width:29%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 9%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><strong>A</strong></td>
<td style="text-align: center;"><strong>B</strong></td>
<td style="text-align: center;"><strong>A || B</strong></td>
</tr>
<tr>
<td style="text-align: center;">T</td>
<td style="text-align: center;">T</td>
<td style="text-align: center;">T</td>
</tr>
<tr>
<td style="text-align: center;">T</td>
<td style="text-align: center;">F</td>
<td style="text-align: center;">T</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;">T</td>
<td style="text-align: center;">T</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;">F</td>
<td style="text-align: center;">F</td>
</tr>
</tbody>
</table></td>
<td style="text-align: center;"><p><strong>ICKE</strong></p>
<table style="width:18%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 9%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><strong>A</strong></td>
<td style="text-align: center;"><strong>!A</strong></td>
</tr>
<tr>
<td style="text-align: center;">T</td>
<td style="text-align: center;">F</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;">T</td>
</tr>
</tbody>
</table></td>
</tr>
</tbody>
</table>

#### Exempel 2.2.1

Detta program skall kontrollera om en person är tonåring eller inte. En tonårig är en person som är 13 ton år eller äldre **och** 19 år eller yngre.

Antag att variabeln *age* innehåller åldern. Villkoret som programmet behöver utvärdera blir då

|                              |
|------------------------------|
| om age ≥ 13 **OCH** age ≤ 19 |

I java och många andra programmeringsspråk används **&&** som den logiska operatorn **OCH**. Här krävs att bägge villkoren är sanna, för att programmet skall utvärdera uttrycket som *true*.

|                         |
|:------------------------|
| age \>= 13 && age \<=19 |

Programmet i sin helhet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> TeenageTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println("Ange din ålder:");</p>
<p><strong>int</strong> age = input.nextInt();</p>
<p><strong>if</strong>(age &gt;= 13 &amp;&amp; age &lt;= 19 ){</p>
<p>System.<em><strong>out</strong></em>.println("Tonåring");</p>
<p>}<strong>else</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("Icke tonåring");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Exempel 2.2.2

Detta exemplet kastar två tärningar. Om minst en av tärningarna visar en 6:a har man vunnit, annars har man förlorat.

Vi kommer skapa två variabler som får ett slumpmässigt tal mellan 1 och 6. Hur man skall skriva sitt logiska uttryck, görs enklast genom att skriva det på svenska.

|  |
|----|
| “Om ena tärningen är en 6:a **eller** andra tärningen är en 6:a så blir det vinst.” |

I Java blir det

|                                        |
|:---------------------------------------|
| **if**(diceOne == 6 \|\| diceTwo == 6) |

Programmet i sin helhet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> DiceGame {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong> diceOne = (<strong>int</strong>)(Math.<em>random</em>()*6) + 1;</p>
<p><strong>int</strong> diceTwo = (<strong>int</strong>)(Math.<em>random</em>()*6) + 1;</p>
<p>System.<em><strong>out</strong></em>.println("Tärning 1: " + diceOne);</p>
<p>System.<em><strong>out</strong></em>.println("Tärning 2: " + diceTwo);</p>
<p><strong>if</strong>(diceOne == 6 || diceTwo == 6){</p>
<p>System.<em><strong>out</strong></em>.println("Vinst");</p>
<p>}<strong>else</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("Förlust");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 3 Mer om if-else-satser

## 3.1 if utan else

Det är inte nödvändigt att använd else-satsen i en villkorssats.

Man skulle kunna ändra i [<u>exempel 2.2.2</u>](#trfccc3jsht2) så att else-satsen inte behövs.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>String result = "Förlust";</p>
<p><strong>if</strong>(diceOne == 6 || diceTwo == 6){</p>
<p>result = "Vinst";</p>
<p>}</p>
<p>System.<em><strong>out</strong></em>.println(result);</p></td>
</tr>
</tbody>
</table>

## 3.2 if-else-if

Nackdelen med if-else-satsen är att man endast kan dirigera programmet åt två olika håll. En meny med många olika alternativ behöver styras åt flera håll än två.

Tricket att klara detta är att efter else-satsen bygga på med ytterligare en if-else-sats.

#### Exempel 3.2.1

Programmet låter en användare mata in ålder, vikt och längd. Därefter dyker en meny upp med 4 alternaItiv. Beroende på användarens val (1-4) utför programmet olika beräkningar.

Nedanför visas stommen för valet av beräkning i programmet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong> choise = input.nextInt();</p>
<p><strong>if</strong>(choise == 1){</p>
<p>// Kod för val 1</p>
<p>}<strong>else</strong> <strong>if</strong>(choise == 2){</p>
<p>// Kod för val 2</p>
<p>}<strong>else</strong> <strong>if</strong>(choise == 3){</p>
<p>// Kod för val 3</p>
<p>}<strong>else</strong> <strong>if</strong>(choise == 4){</p>
<p>// Kod för val 4</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Programmet i sin helhet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Menu {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println(" Mata in ålder, längd(m) och vikt(kg)");</p>
<p><strong>int</strong> age = input.nextInt();</p>
<p><strong>double</strong> height = input.nextDouble();</p>
<p><strong>int</strong> weight = input.nextInt();</p>
<p>System.<em><strong>out</strong></em>.println("[1] Beräkna BMI");</p>
<p>System.<em><strong>out</strong></em>.println("[2] År kvar till pension");</p>
<p>System.<em><strong>out</strong></em>.println("[3] Nästa jämna födelsedag");</p>
<p>System.<em><strong>out</strong></em>.println("[4] Din längs om 10 år med ett barns</p>
<p>tillväxtkurva");</p>
<p><strong>int</strong> choise = input.nextInt();</p>
<p><strong>if</strong>(choise == 1){</p>
<p><strong>double</strong> bmi = (<strong>double</strong>)weight/(height*height);</p>
<p>System.<em><strong>out</strong></em>.println("BMI = " + bmi);</p>
<p>}<strong>else</strong> <strong>if</strong>(choise == 2){</p>
<p><strong>int</strong> yearsToRetirement = 65 - age;</p>
<p>System.<em><strong>out</strong></em>.println("År till pension = " +</p>
<p>yearsToRetirement);</p>
<p>}<strong>else</strong> <strong>if</strong>(choise == 3){</p>
<p><strong>int</strong> nextDecadeBirthday = (age/10 +1)*10 - age;</p>
<p>System.<em><strong>out</strong></em>.println("Nästa jämna födelsedag om " +</p>
<p>nextDecadeBirthday + " år");</p>
<p>}<strong>else</strong> <strong>if</strong>(choise == 4){</p>
<p><strong>double</strong> newHeight = 0.32*Math.<em>log</em>(age+10) + 0.66;</p>
<p>System.<em><strong>out</strong></em>.println("Längd om 10 år = " + newHeight);</p>
<p>}<strong>else</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("Felaktigt val");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Sista beräkningen är en egenhändigt skapad funktion som fungerar på barn från 1 till 14 år.

I stället för if-else-if som användes i exemplet kan man även skriva

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>if</strong>(choise == 1){</p>
<p>// Kod för val 1</p>
<p>}</p>
<p><strong>if</strong>(choise == 2){</p>
<p>// Kod för val 2</p>
<p><strong>if</strong>(choise == 3){</p>
<p>// Kod för val 3</p>
<p>}</p>
<p><strong>if</strong>(choise == 4){</p>
<p>// Kod för val 4</p>
<p>}</p></td>
</tr>
</tbody>
</table>

med samma funktionalitet.

Problemet med denna kod är att, om *choise* är 1 så kommer även övriga if-satser köras. Detta belastar programmets körtid, visserligen obetydligt i detta exempel.

## 3.3 Jämföra strängar

Det går inte att jämföra strängar med jämförelseoperatorn ==. Istället har klassen String metoder som sköter detta.

Om vi har två strängar *sträng_1* och *sträng_2* kan dessa jämföras på följande sätt

|  |  |
|----|:---|
| **Jämförande metod** | **Returnerar** |
| sträng_1.equals(sträng_2) | true om strängarna är lika annars false |
| sträng_1.equalsIgnoreCase(sträng_2) | Som ovan men tar inte hänsyn till gemener och versaler |
| sträng_1.compareTo(sträng_2) | 0 om strängarna är lika annars ett positivt eller negativt tal |

#### Exempel 3.3.1

I detta exempel jämförs två inlästa strängar. Medoden *equals* kommer att användas.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> StringCompare {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println("Mata in två strängar för jämförelse");</p>
<p>String text_1 = input.next();</p>
<p>String text_2 = input.next();<u>)</u></p>
<p><strong>if</strong>(text_1.equals(text_2)){</p>
<p>System.<em><strong>out</strong></em>.println("Samma text");</p>
<p>}<strong>else</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("Olika texter");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Testa programmet med olika varianter på text. Byt även ut metoden *equals* mot de andra metoderna i tabellen ovan.

# 4 Switch-case-satsen

I [<u>exempel 3.2.1</u>](#30sjpxd32y0) användes if-else-if för att lösa problemet att leda programmet till rätt kod när fler än två alternativ används. Här är det bättre att använda switch-satsen.

Med switch-case-satsen kan man dirigera programmet till olika kodavsnitt beroende på innehållet i en variabel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>switch</strong>(variabel) {</p>
<p><strong>case</strong> värde:</p>
<p>sats;</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> värde:</p>
<p>sats;</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> värde:</p>
<p>sats;</p>
<p><strong>break</strong>;</p>
<p><strong>default</strong>:</p>
<p>sats;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Prova att byta ut if-else-if i [<u>exempel 3.2.1</u>](#30sjpxd32y0) mot koden nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>switch</strong>(choise) {</p>
<p><strong>case</strong> 1:</p>
<p><strong>double</strong> bmi = (<strong>double</strong>)weight/(height*height);</p>
<p>System.<em><strong>out</strong></em>.println("BMI = " + bmi);</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 2:</p>
<p><strong>int</strong> yearsToRetirement = 65 - age;</p>
<p>System.<em><strong>out</strong></em>.println("År till pension = " + yearsToRetirement);</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 3:</p>
<p><strong>int</strong> nextDecadeBirthday = (age/10 +1)*10 - age;</p>
<p>System.<em><strong>out</strong></em>.println("Nästa jämna födelsedag om " +</p>
<p>nextDecadeBirthday + " år");</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 4:</p>
<p><strong>double</strong> newHeight = 0.32*Math.<em>log</em>(age+10) + 0.66;</p>
<p>System.<em><strong>out</strong></em>.println("Längd om 10 år = " + newHeight);</p>
<p><strong>break</strong>;</p>
<p><strong>default</strong>:</p>
<p>System.<em><strong>out</strong></em>.println("Felaktigt val");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Nyckel ordet *break* används för att avsluta switch-case-satsen. Utan break hade koden i nästkommande case-sats körts.

Om inget värde på variabeln passar in kommer koden under *default* att köras. Det är inte nödvändigt att ha med denna sats.

# 5 boolean

I java finns en datatyp som heter boolean. Variabler av typen boolean kan endast anta värdena *true* eller *false*.

Exempelvis skulle detta fungera i [<u>exempel 2.2.1</u>](#q5jzsd1aet63)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>boolean</strong> isTeenAge = (age &gt;= 13 &amp;&amp; age &lt;= 19);</p>
<p><strong>if</strong>(isTeenAge){</p>
<p>System.<em><strong>out</strong></em>.println("Tonåring!");</p>
<p>}<strong>else</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("Inte tonåring!");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 6 Variablers synlighet

En variabel är synlig från raden där den deklareras till slutet på kod-blocket, }. En variabel som deklareras i en if-sats är endast giltig där. Utanför if-satsen kan variabeln inte användas.

En variabel som deklareras i main är synlig i if-satserna eftersom kodblocket slutar där programmet slutar. Detta under förutsättning att variabel deklareras innan if-satsen.

Områden där variabler är synlig kallas scope. I Java begränsas ett scope av ett kodblock {}.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>sats;</p>
<p>sats;</p>
<p><strong>if</strong>(villkor){</p>
<p>sats;<img src="../.img/03-selektioner-och-felhantering/selektioner-och-felhantering-1.png" /></p>
<p>int nr = 1;</p>
<p>sats;</p>
<p>sats;</p>
<p>}else{</p>
<p>sats;</p>
<p>}</p>
<p>sats;</p></td>
</tr>
</tbody>
</table>

# 7 Felhantering

Att program kraschar under utveckling händer, men är något som är viktigt att åtgärda innan programmet släpps.

## 7.1 Eclipse’s debugger

För att hitta fel i program kan man använda Eclipse’s debugger. Titta på [<u>filmen</u>](https://youtu.be/nEX2e9dcAuw) hur den fungerar.

## 7.2 try-catch-satsen

Vissa fel beror på hur användaren använder programmet, men ett program skall aldrig krasch p.g.a. hur det hanteras. Däremot skall information ges när användaren gör något felaktigt.

Ett annat fel kan bero på att programmet inte kan läsa en fil eller att filen inte existerar.

Javas try-catch-sats består av två delar. I den första, *try*, skrivs koden där något kan gå fel, exempelvis vid en inmatning från en användare. Om ett fel uppstår “glöms” det koden utförde och programmet kraschar inte. I stället körs koden i den andra delen, *catch*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>try</strong>{<img src="../.img/03-selektioner-och-felhantering/selektioner-och-felhantering-1.png" /></p>
<p>sats;</p>
<p>sats_som _kan_gå _fel;</p>
<p>sats;</p>
<p>}<strong>catch</strong>(Exception e){<img src="../.img/03-selektioner-och-felhantering/selektioner-och-felhantering-1.png" /></p>
<p>sats;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I catch-satsen tas en parameter emot av typen Exception. Det finns olika varianter på parametertyper vid felhantering; beroende på felet som alstras. Exception tar dock emot alla typer av fel.

#### Exempel 7.2.1

Programmet läser in två tal som sedan skall divideras. I första programmet kör vi utan felhantering för att se vilken typ av fel som kan skapas.

När vi matar in ett av talen, skriver vi in en bokstav för att få programmet att krascha.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ExceptionHandler {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.print(" Mata in två tal: ");</p>
<p><strong>double</strong> numberOne = input.nextDouble();</p>
<p><strong>double</strong> numberTwo = input.nextDouble();</p>
<p><strong>double</strong> ratio = numberOne/numberTwo;</p>
<p>System.<em><strong>out</strong></em>.println("Kvoten = " + ratio);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Vid körning får vi följande felmeddelande

|                                                                    |
|:-------------------------------------------------------------------|
| Exception in thread "main" <u>java.util.InputMismatchException</u> |

Om man endast skall ta hänsyn till detta specifika fel, skall parametern i catch-satsen vara av typen *InputMismatchException*.

|                                     |
|-------------------------------------|
| **catch**(InputMismatchException e) |

**Programmet när det tar hand om eventuella fel.**

Om vi deklarerar variablerna *numberOne* och *numberTwo* i try-blocket {}, är dessa endast giltiga där. Då faller beräkningen av kvoten som ligger utanför try-blocket. Därför lyfter vi ut och deklarerar dessa variabler utanför blocket, i main-blocket. Variablerna måste även initieras med ett värde, 0, eftersom dessa riskerar att inte få något värde innan beräkningen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ExceptionHandler {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner <u>input</u> = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>double</strong> numberOne = 0;</p>
<p><strong>double</strong> numberTwo = 0;</p>
<p>System.<em><strong>out</strong></em>.print(" Mata in två tal: ");</p>
<p><strong>try</strong>{</p>
<p>numberOne = input.nextDouble();</p>
<p>numberTwo = input.nextDouble();</p>
<p>}<strong>catch</strong>(InputMismatchException ime){</p>
<p>System.<em><strong>out</strong></em>.println("Felaktig inmatning");</p>
<p>}</p>
<p><strong>double</strong> ratio = numberOne/numberTwo;</p>
<p>System.<em><strong>out</strong></em>.println("Kvoten = " + ratio);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Om du är osäker på vilket fel som alstras kan du istället skriva

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>catch</strong>(Exception e){</p>
<p>System.<em><strong>out</strong></em>.println("Felaktig inmatning");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Ett problem som kvarstår är att vi kan råka ut för nolldivision. Inneslut beräkningen av kvoten med en if-sats som kontrollerar att numnerTwo är skilt ifrån 0.
