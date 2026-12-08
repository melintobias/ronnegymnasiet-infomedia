# Teoriuppgifter

1.  Vad är en **algoritm**?

2.  Varför använder man ofta pseudokod för att beskriva en algoritm?

3.  När används **linjär** respektive **binär** sökning?

4.  Beskriv kortfattat den **binära sökningen** med egna ord.

5.  Vilken sorteringsmetod, **bubbel- eller urvalssortering**, bör man välja om materialet inte är i allt för stor oordning?

6.  Beskriv kortfattat hur **urvalsortering** fungerar med egna ord.

7.  Vad innebär **tidskomplexitet**?

8.  Vilka konsekvenser kan en dåligt vald algoritm få?

# Praktiska uppgifter

### Uppgift 1

Skapa en klass som heter Algoritms med följande metoder. Alla metoder skall vara deklarerade med static. Detta för att vi inte skall behöva skapa en instans av klassen. *Algorithms* är en s.k. hjälpklass.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Algorithms {</p>
<p><strong>public</strong> <strong>static</strong> <strong>int</strong> linearSearch(<strong>int</strong>[] array, <strong>int</strong> value){</p>
<p><strong>return</strong> -1;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>int</strong> binarySearch(<strong>int</strong>[] array, <strong>int</strong> value){</p>
<p><strong>return</strong> -1;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> selectionSort(<strong>int</strong>[] array){</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> bubbleSort(<strong>int</strong>[] array){</p>
<p>}</p>
<p>/**</p>
<p>* Metoden byter plats på två värden i en array.</p>
<p>*</p>
<p>* <strong>@param</strong> array Listan där värdena som skall byta plats ligger i</p>
<p>* <strong>@param</strong> firstPos Positionen på ena värdet</p>
<p>* <strong>@param</strong> secondPos Positionen på andra värdet</p>
<p>*/</p>
<p><strong>private</strong> <strong>static</strong> <strong>void</strong> <u>swap(<strong>int</strong>[] array, <strong>int</strong> firstPos, <strong>int</strong> secondPos)</u>{</p>
<p>}</p>
<p>/**</p>
<p>* Metoden letar reda på minsta talet i en array från</p>
<p>* en bestämd position.</p>
<p>*</p>
<p>* <strong>@param</strong> array Listan som sökningen sker i</p>
<p>* <strong>@param</strong> fromPos Från vilken position sökningen skall börja</p>
<p>* <strong>@return</strong> Positionen på det minsta talet.</p>
<p>*/</p>
<p><strong>public</strong> <strong>int</strong> findMin(<strong>int</strong>[] array, <strong>int</strong> fromPos){</p>
<p><strong>return</strong> -1;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Skriv in koden för *linearSearch*. I teoridelen avsnitt 2.1 används en while-loop. Här är for-loopen att föredra.

Skapa en testklass som testar den implementerade metoden *linearSearch*.

Testet kan se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> AlgorithmTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong>[] array = {3,4,1,5,7,2};</p>
<p>System.<em><strong>out</strong></em>.println("Position på 7 : " +</p>
<p>Algorithms.<em>linearSearch</em>(array, 7));</p>
<p>System.<em><strong>out</strong></em>.println("Position på 8 (finns ej) : " +</p>
<p>Algorithms.<em>linearSearch</em>(array, 8));</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Uppgift 2

Implementera metoden *binarySearch*.

Testa metoden i din testklass

### Uppgift 3

Implementera metoden *selectionSort*.

Testa metoden i din testklass

### Uppgift 4

Implementera metoden *bubbleSort*.

Testa metoden i din testklass

### Uppgift 5

Jämför tidskomplexiteten mellan urvalsortering och bubbelsortering. Utgå från koden i kapitel 4.
