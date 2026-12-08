**Repetitionssatser utför iterationer, vilket betyder upprepningar. Det som vi kommer behandla i detta avsnitt är, hur man kan “köra” samma kod flera gånger med små förändringar. Ibland används det engelska ordet “loop”.**

**Om vi skall läsa in tusen olika uppgifter i ett program inser man att det skulle behövas minst tusen rader kod. Dessutom kanske en annan användaren endast vill mata in ett fåtal värden. Med repetitionssatser kan vi lösa detta problem några få kodrader.**

Vi kommer titta på följande repetitionssatser

- while-satsen

- do-while-satsen

- for-satsen

Alla repetitionssatser har samma grundstruktur.

- Ett villkor som anger hur länge koden skall repeteras.\
  Satserna i koden repeteras tills villkoret är falskt, false.

- Satserna som skall repeteras står i satsens kodblock {...}.

**Exempel med while-satsen**

|  |  |
|:---|---:|
| ![](../.img/05-repetitionssatser/repetitionssatser-1.png) | ![](../.img/05-repetitionssatser/repetitionssatser-2.png) |

Först testas om villkoret är sant, om så är fallet så körs satserna 1 till 3. Därefter testas återigen om villkoret är sant. Om sant, så körs koderna 1 till 3 åter igen. Detta fortsätter tills villkoret är falskt, false. Därefter fortsätter programmet med de övriga satserna i programmet.

Tänk på att variabler endast är synliga inuti sitt kod-block, scope. Om en variabel deklareras i while-satsens block, så kan variabeln inte användas utanför detta kod-block.

# 1 while-satsen

Denna repetitionssats är att föredra då man inte i förväg vet hur många gånger ett kod-block skall upprepas.

while-saten påminner mycket om if-satsen. Skillnaden är att if-satsen körs endast en gång om villkoret är sant. Medans while-satsen upprepar koden tills villkoret är falskt.

#### Exempel 1.1

Här kommer ett enkelt exempel på hur while-satsen fungerar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> WhileTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p><strong>int</strong> i = 1;</p>
<p><strong>while</strong>(i &lt; 4){</p>
<p>System.<em><strong>out</strong></em>.println("Sats 1 " + "repetition: " + i);</p>
<p>System.<em><strong>out</strong></em>.println("Sats 2 " + "repetition: " + i);</p>
<p>System.<em><strong>out</strong></em>.println("Sats 3 " + "repetition: " + i +"\n");</p>
<p>i++;</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Programmet ger följande utskrift.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>Sats 1 repetition: 1</p>
<p>Sats 2 repetition: 1</p>
<p>Sats 3 repetition: 1</p>
<p>Sats 1 repetition: 2</p>
<p>Sats 2 repetition: 2</p>
<p>Sats 3 repetition: 2</p>
<p>Sats 1 repetition: 3</p>
<p>Sats 2 repetition: 3</p>
<p>Sats 3 repetition: 3</p></td>
</tr>
</tbody>
</table>

Variabeln “***i***” är viktig i sammanhanget. Om vi glömmer att öka ***i*** med 1 kommer villkoret aldrig att bli falskt. Detta får till följd att programmet inte kommer ur while-slingan och programmet “hänger sig”.

#### Exempel 1.2

Programmet skall undersöka hur många år det tar för ett givet belopp att växa till 1 miljon kronor om man har det innestående på ett konto med 8% i ränta.

Nytt belopp på kontot efter 1 år beräknas enligt nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>balance = balance * 1.08;</p>
<p>// eller</p>
<p>balance *= 1.08;</p></td>
</tr>
</tbody>
</table>

While-satsen skall upprepas så länge beloppet, *balance*, är under 1 miljon. Så att ett nytt belopp beräknas och antal år, *years*, ökar med 1 för varje beräkning.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>while</strong>(balance &lt; 1000000){</p>
<p>balance *= 1.08;</p>
<p>years++;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Programmet i sin helhet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> WhileTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>int</strong> years = 0;</p>
<p>System.<em><strong>out</strong></em>.print("Ange belopp: ");</p>
<p><strong>double</strong> balance = input.nextDouble();</p>
<p><strong>while</strong>(balance &lt; 1000000){</p>
<p>balance *= 1.08;</p>
<p>years++;</p>
<p>}</p>
<p>System.<em><strong>out</strong></em>.println("Det tar " + years + " år");</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Förändra programmet så att man kan testa

- Antal år det ta att överskrida 1000 000 kr med olika procentsatser och belopp

- Vilket belopp man får efter 10 år med ett visst belopp och procentsats.

# 2 do-while-satsen

Denna sats används då man vet att koden som skall upprepas skall köras minst en gång. Den tidigare while-satsen behöver inte köra koden i kodblocket. Detta inträffar om villkoret är falskt när första testet görs.

I [<u>exempel 1.2</u>](#b2fc1e1iur5l) kan vi testa det genom att mata in ett belopp som är ≥ 1 000 000.

Nedan visas strukturen för do-while-satsen. Läggmärke till “**;**” efter villkoret.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>do</strong>{</p>
<p>sats 1;</p>
<p>sats 2;</p>
<p>sats 3;</p>
<p>} <strong>while</strong>(villkor);</p></td>
</tr>
</tbody>
</table>

Eftersom villkoret kommer sist, så körs de 3 satserna mins en gång.

do-while-satsen är lämplig då en användaren skall kunna välja att fortsätta eller avsluta en slinga av kod. Det kan vara vid inmatning av ett obestämt antal värden eller omsluta en meny med olika val.

#### Exempel 2.1

Programmet skall läsa in ett antal heltal i en array. Därefter skall alla tal summeras och summan av talen skrivs ut.

Programmet har tre viktiga delar.

1.  Deklaration av variabler och utskrift av information till användaren

2.  I andra delen läses alla tal in i en do-while-slinga.

3.  Därefter beräknas summan i en while-slinga.

Grundstommen för inläsningen där användaren avgör om hen skall avsluta inmatningen eller fortsätta, kan se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>do</strong>{</p>
<p><strong>. . .</strong></p>
<p><strong>. . .</strong></p>
<p>System.<em><strong>out</strong></em>.print("\nVill du fortsätta (j/n)? ");</p>
<p>choise = input.next().charAt(0);</p>
<p>}<strong>while</strong>(choise == 'j' || choise == 'J');</p></td>
</tr>
</tbody>
</table>

Lägg märke till att variabeln ***choise*** är av typen *char*.

Programmet i sin helhet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> DoWhileTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>char</strong> choise;</p>
<p><strong>int</strong>[] array = <strong>new</strong> <strong>int</strong>[100];</p>
<p><strong>int</strong> i = 0;</p>
<p>System.<em><strong>out</strong></em>.println("Mata in ett antal heltal");</p>
<p><strong>do</strong>{</p>
<p>System.<em><strong>out</strong></em>.print("Tal[" + (i+1) + "] : ");</p>
<p>array[i] = input.nextInt();</p>
<p>i++;</p>
<p>System.<em><strong>out</strong></em>.print("\nVill du fortsätta (j/n)? ");</p>
<p>choise = input.next().charAt(0);</p>
<p>}<strong>while</strong>(choise == 'j' || choise == 'J');</p>
<p><strong>int</strong> size = i;</p>
<p>i = 0;</p>
<p><strong>int</strong> sum = 0;</p>
<p><strong>while</strong>(i &lt; size){</p>
<p>sum += array[i];</p>
<p>i++;</p>
<p>}</p>
<p>System.<em><strong>out</strong></em>.println("Summan = " + sum);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Exempel 2.2

I detta exempel skriver vi ett bankprogram med en meny för olika uppgifter.

Programmet skall kunna hantera följande

- Insättning

- Uttag

- Visa saldo

- Visa historik

- Avsluta

Programmets grundstruktur

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> BankAccount {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>int</strong> choise;</p>
<p><strong>double</strong> balance = 0, amount;</p>
<p><strong>double</strong>[] history = <strong>new</strong> <strong>double</strong>[100];</p>
<p><strong>int</strong> postNr = 0;</p>
<p><strong>do</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("VÄLJ ETT ALTRNATIV");</p>
<p>System.<em><strong>out</strong></em>.println("[1] Insättning");</p>
<p>System.<em><strong>out</strong></em>.println("[2] Uttag");</p>
<p>System.<em><strong>out</strong></em>.println("[3] Saldo");</p>
<p>System.<em><strong>out</strong></em>.println("[4] Visa historik");</p>
<p>System.<em><strong>out</strong></em>.println("[5] Avsluta");</p>
<p>choise = input.nextInt();</p>
<p><strong>switch</strong>(choise){</p>
<p><strong>case</strong> 1: // Insättning</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 2: // Uttag</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 3: // Visa saldo</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 4: // Visa historik</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 5: // Avsluta, Gör inget!!</p>
<p><strong>break</strong>;</p>
<p><strong>default</strong>:</p>
<p>System.<em><strong>out</strong></em>.println("Felaktigt val("+ choise + ")!");</p>
<p>}</p>
<p>}<strong>while</strong>(choise != 5);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Nedan följer koderna för de olika switch-satserna.

- **case 1:**

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>System.<em><strong>out</strong></em>.println("Hur mycket skall sättas in?");</p>
<p>amount = input.nextDouble();</p>
<p>balance += amount;</p>
<p>history[postNr] = amount;</p>
<p>postNr++;</p></td>
</tr>
</tbody>
</table>

- **case 2:**

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>System.<em><strong>out</strong></em>.println("Hur mycket skall tas ut?");</p>
<p>amount = input.nextDouble();</p>
<p>balance -= amount;</p>
<p>history[postNr] = -amount;</p>
<p>postNr++;</p></td>
</tr>
</tbody>
</table>

- **case 3:**

|                                                |
|:-----------------------------------------------|
| System.***out***.println("Saldo :" + balance); |

- **case 4:**

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong> i = 0;</p>
<p><strong>double</strong> tempBalance = 0;</p>
<p><strong>while</strong>(i&lt;postNr){</p>
<p>tempBalance += history[i];</p>
<p><strong>if</strong>(history[i] &gt; 0)</p>
<p>System.<em><strong>out</strong></em>.print(history[i] + "\t\t\t\t");</p>
<p><strong>else</strong></p>
<p>System.<em><strong>out</strong></em>.print("\t\t" + history[i] + "\t\t");</p>
<p>System.<em><strong>out</strong></em>.println(tempBalance);</p>
<p>i++;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- **case 5:\**
  ingen kod!

Koden under “*case: 4*” kommer vi ändra, eftersom lösningen med while-satsen inte är den optimala. Detta kommer Ni få i uppgift.

# 3 for-satsen

for-satsen består av tre delar i sitt huvud.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>for</strong>(<strong>initierar räknare</strong>; <strong>villkor</strong>; <strong>ändrar räknare</strong>){</p>
<p>sats;</p>
<p>sats;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Första delen körs endast första gången och är till för att ge en variabel ett startvärde.

- Andra delen är villkoret som talar om hur länge satserna skall repeteras.

- Sista delen sker innan villkoret testar om satserna skall köras. Oftast räknar man upp eller ner sin variabel man initierade under 1:a punkten.

När skall for-satsen användas?

- När “programmet” vet antalet iterationer brukar man använda for-saten framför while. Även om det fungerar att använde while i dessa lägen.

- När man använder en variabel som skall räknas upp (eller ner) för att kontrollera antal gånger satsen körts, blir det tydligare om man använder for-satsen.

- När man skall hantera en array med en bestämd storlek, är det praktiskt att använda for-satsen. En array’s startposition börjar med 0 och ökar sedan med 1 för varje ny position.

Enklast att förklara for-satsen är att jämföra den med while-satsen.

<table style="width:96%;">
<colgroup>
<col style="width: 47%" />
<col style="width: 48%" />
</colgroup>
<tbody>
<tr>
<td><p><img src="../.img/05-repetitionssatser/repetitionssatser-3.png" /></p></td>
<td><p><strong>initierar räknare;</strong></p>
<p><strong>while</strong>(villkor){</p>
<p>sats;</p>
<p>ändrar räknare;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Exempel 3.1

Programmen är ekvivalent och skriver ut talen 0 till 9.

<table>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; 10; i++){</p>
<p>System.<em><strong>out</strong></em>.print(i + "\t");</p>
<p>}</p></td>
<td style="text-align: left;"><p><strong>int</strong> i = 0;</p>
<p><strong>while</strong>(i &lt; 10){</p>
<p>System.<em><strong>out</strong></em>.print(i + "\t");</p>
<p>i++;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Exempel 3.2

Naturligtvis kan räknaren öka/minska med mer än ett steg i taget. Programmet kommer skriva ut alla jämna ta t.om. 10.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ForTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>for</strong>(<strong>int</strong> i = 2; i &lt;= 10; i += 2){</p>
<p>System.<em><strong>out</strong></em>.print(i + "\t");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Exempel 3.3

Detta exempel visar en räknare som räknar ner. Programmet skriver ut talen 10 till 1.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ForTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>for</strong>(<strong>int</strong> i = 10; i &gt; 0; i--){</p>
<p>System.<em><strong>out</strong></em>.print(i + "\t");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I villkoret kan man även skriva

|         |
|---------|
| i \>= 1 |

#### Exempel 3.4

Bägge programmen är ekvivalenta och summerar talen i en array.

**Med for-satsen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ForTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong>[] array = {3, 5, 6, 2, 10, 7};</p>
<p><strong>int</strong> sum = 0;</p>
<table style="width:54%;">
<colgroup>
<col style="width: 54%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; array.length; i++){</p>
<p>sum += array[i];</p>
<p>}</p></td>
</tr>
</tbody>
</table>
<p>System.<em><strong>out</strong></em>.println("Summan = " + sum);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**Med While-satsen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> WhileTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong>[] array = {3, 5, 6, 2, 10, 7};</p>
<p><strong>int</strong> sum = 0;</p>
<table style="width:53%;">
<colgroup>
<col style="width: 53%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>int</strong> i = 0;</p>
<p><strong>while</strong>(i &lt; array.length){</p>
<p>sum += array[i];</p>
<p>i++;</p>
<p>}</p></td>
</tr>
</tbody>
</table>
<p>System.<em><strong>out</strong></em>.println("Summan = " + sum);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## Nästlade for-satser

Ibland andvänds en for-sats inuti en annan for-sats.

#### Exempel 3.5

Programmet skall skriva ut en fylld rektangel med stjärnor. Användaren skall mata in bredd och höjd på rektangeln.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> RectanglePrint {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println("Mata in höjden:");</p>
<p><strong>int</strong> height = input.nextInt();</p>
<p>System.<em><strong>out</strong></em>.println("Mata in bredden:");</p>
<p><strong>int</strong> width = input.nextInt();</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; height; i++){</p>
<p><strong>for</strong>(<strong>int</strong> j = 0; j &lt; width; j++){</p>
<p>System.<em><strong>out</strong></em>.print("*");</p>
<p>}</p>
<p>System.<em><strong>out</strong></em>.println();</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Förklaring av den nästlade for-slingan.

- Den inre for-slingan skriver ut *width* antal stjärnor, d.v.s. en rad.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>for</strong>(<strong>int</strong> j = 0; j &lt; width; j++){</p>
<p>System.<em><strong>out</strong></em>.print("*");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Därefter skrivs en radbrytning ut, så att en ny rad kan skrivas ut.

|                             |
|-----------------------------|
| System.***out***.println(); |

- Den yttre for-slingan upprepar detta *height* antal gånger. Här bestäms antalet rader som skall skrivas ut, d.v.s. höjden på rektangeln.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; height; i++){</p>
<p><strong>for</strong>(<strong>int</strong> j = 0; j &lt; width; j++){</p>
<p>System.<em><strong>out</strong></em>.print("*");</p>
<p>}</p>
<p>System.<em><strong>out</strong></em>.println();</p>
<p>}</p></td>
</tr>
</tbody>
</table>
