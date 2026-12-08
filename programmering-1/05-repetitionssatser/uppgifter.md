# Teoriuppgifter

1.  Ge exempel på när följande repetitionssatser är att rekommendera.

    1.  do-while-satsen

    2.  while-satsen

    3.  for-satsen

2.  Ibland kan en repetitionssats “hänga sig”, d.v.s. den blir en evighetsslinga som aldrig går vidare i programmet. Vad kan orsaka detta fenomen?

3.  for-satsen består av tre satser i sitt huvud. Beskriv vilka funktioner dessa satser har.

|                             |
|-----------------------------|
| for(sats_1; sats_2; sats_3) |

4.  Hur många gånger kommer satserna nedan att repeteras?

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>for(int i = 2; i &lt; 10; i += 2){</p>
<blockquote>
<p>sats_1;<br />
sats_2;</p>
</blockquote>
<p>}</p></td>
</tr>
</tbody>
</table>

# Praktiska uppgifter

### Uppgift 1

Skriv ett program som skriver ut talen 0 till och med 5 med hjälp av

a\) while-satsen

b\) do-while-satsen

c\) for-satsen

### Uppgift 2

Gör klart bankprogrammet i exemplet 2.2 i [<u>teoridokumentet</u>](https://docs.google.com/document/d/1JNmi4MHs80auWvvpU96S_IOyPzrIvcfSkdPlIMBJ3g8/edit?tab=t.0#bookmark=id.5s9w54fu10l). Under switch-satsens, *case 4*, skapades kod för att skriva ut historiken med en while-slinga.

Din uppgift är nu att göra om while-slingan till en for-slinga.

TIPS!

Skapa en klass med namnet BankAccount och kopiera in hela exemplet.

### Uppgift 3

Fullfölj programmet nedan så att det skriver ut innehållet i arrayen

1)  i ordning efter positionerna, arra\[0\], array\[1\] o.s.v.

2)  i omvänd ordning, d.v.s. sista talet först.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ReverseArray {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong>[] array = {1, 3, 7, 9, 11};</p>
<p><strong>for</strong>(<strong>int</strong> i = ... ; ....; ...){</p>
<p>System.<em><strong>out</strong></em>.print(array[i] + " ");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Uppgift 4![](../.img/05-repetitionssatser/uppgifter-1.png)

**Denna uppgift kommer att byggas på i uppgift 5 - 7.**

Skriv ett program som låter en användare mata in ett valfritt antal decimaltal. Talen skall sparas i en array. Efter varje inmatning skall användaren få en fråga om hen vill mata in fler tal.

Tänk på att

- deklarera arrayen väl tilltagen.

- skapa en variabel som håller reda på antalet tal som matats in.

### Uppgift 5

1)  Programmet skall skriva ut samtliga inlästa tal.

2)  Programmet skall skriva ut samtliga inlästa tal i omvänd ordning.

3)  Programmet skall skriva ut de tal som är positiva i arrayen.

4)  Programmet skall skriva ut vartannat tal med början med talet på position 0.

### ↗Uppgift 6

Skriv även ett aktivitetsdiagram eller pseudokod till en av lösningarna.

1)  Programmet skall skriva ut det minsta talet i arrayen.

2)  Programmet skall skriva ut det störst talet i arrayen.

### ↗Uppgift 7

Efter att man matat in talen i uppgift 4, skall nu en meny dyka upp i programmet, där följande val skall kunna göras

\[1\] Mata in nytt tal\
\[2\] Beräkna medelvärdet av talen\
\[3\] Beräkna variationsbredden[^1]\
\[4\] Avsluta

### ↗Uppgift 8

Skriv ett program som läser in en höjd på en rätvinklig triangel. Programmet skall skriva ut den rätvinkliga triangeln med en bas som är lika stor som höjden.

Använd \* - tecknet!

**Exempelkörning**

Triangelns höjd: 4

\*\
\*\*\
\*\*\*\
\*\*\*\*

[^1]: Variationsbredden beräknas genom att ta det största talet minus det minsta talet.
