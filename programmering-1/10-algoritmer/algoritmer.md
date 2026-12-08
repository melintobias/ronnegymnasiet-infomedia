**Algoritmer är något vi genomgående använt oss av i kursen. När vi skriver en metod för att lösa en bestämd uppgift skapar vi en algoritm. Det kan t.ex. vara en metod som skall beräknar ett medelvärde. I metoden ger vi “steg för steg” instruktioner till datorn hur beräkningarna ska ske.**

Fokus i detta moment kommer att ligga på sök- och sorteringsalgoritmer. I dag med den enorma mängd data krävs bra algoritmer för sökning och sortering.

I dag finns drygt [<u>1 miljard webbplatser</u>](http://www.internetlivestats.com/total-number-of-websites/) där varje webbplats i sin tur består av undersidor. När vi söker efter information m.h.a en sökmotor förväntar vi oss att blixtsnabbt få upp relevanta träffar. Detta kräver enorma databaser som ständigt arbetar med sortering, indexering och sökning.

**[<u>Google förändrar sin sökalgoritm ca 5 - 600 ggr per år</u>](https://moz.com/google-algorithm-change)!**

# 1 Vad är en algoritm

|  |
|----|
| **Definition:** En algoritm är en stegvis metod av väldefinierade exekverbara (körbara) instruktioner avsedda att utföra en uppgift eller lösa ett problem. |

En algoritm kan ses som ett matrecept. Receptet talar om hur man skall tillaga en viss rätt. Därefter skall kocken följa detta recept till ett färdigt resultat.

[![](../.img/10-algoritmer/algoritmer-1.png)](http://www.kristianhagglund.com/album/lexigraphics/recept%20p%C3%A5%20scones-png/)

För att beskriva en algoritm används ofta pseudokod. Detta för att algoritmen skall vara oberoende av programmeringsspråket. Ett annat sätt är att använda flödesschema.

#### Exempel 1.1

Nedan beskrivs en algoritm för att beräkna medelvärdet av talen i en array.

#### **Pseudokod**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><h4 id="averagearray">average(array)</h4>
<p>sum = 0<br />
i = 0</p>
<p>while i &lt; array.length<br />
sum = sum +array[i]<br />
i = i +1</p>
<p>avg = summa / array.length<br />
return avg</p></td>
</tr>
</tbody>
</table>

**Flödesschema**

|                                             |
|---------------------------------------------|
| ![](../.img/10-algoritmer/algoritmer-2.png) |

## 1.1 Övningar

Innan du går vidare bör du göra [**<u>övning 1 och 2</u>**](https://docs.google.com/document/d/1wDHYlk2dXbc53LZEVF6LXKuNViT7ohrcgpO2omqpo0c/edit?usp=sharing).

# 2 Sökalgoritmer

Exemplen kommer att utgå från att talen ligger i en array av den primitiva datatypen *int*. Talen kan då variera mellan cirka ± 2 miljarder.

Om det sökta talet finns i arrayen, kommer våra sökalgoritmer att returnera positionen på talet. I annat fall returneras -1. Anledningen är att -1 inte finns som en position i en array.

## 2.1 Linjär sökning

Om den array som skall genomsökas inte är sorterad finns det inga genvägar att hitta det sökta talet. Man får helt enkelt börja med att jämföra med första talet i arrayen för att sedan gå vidare till nästa tal. Detta upprepas tills man finner talet eller man kommit till slutet av arrayen utan träff.

Vid träff returneras positionen annars -1, som markerar att talet inte finns i listan. Valet av -1 beror på att det inte finns som en position i en array.

#### Pseudokod för linjär sökning

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>linearSearch(value, array)</p>
<p>i = 0</p>
<p>while i &lt; array.length</p>
<p>if array[i] == value</p>
<p>return i</p>
<p>i = i + 1</p>
<p>return -1</p></td>
</tr>
</tbody>
</table>

## 2.2 Binär sökning

Denna algoritm fungerar om talen i arrayen är sorterad. Algoritmen är betydligt snabbare än den linjära sökalgoritmen. Om vi har en array med 16 tal, behövs max 4 sökningar innan vi hittar det sökta talet. För 1024 tal behövs max 10 sökningar.

Algoritmen bygger på att man jämför det sökta värdet mot talet som ligger mitt i arrayen, **mp**. Om man inte får en träff så återstår endast hälften av talen, de till höger eller vänster i listan runt **mp**. Därefter fortsätter man med att jämföra med det tal som ligger mitt i på de återstående positionerna i arrayen. Vid jämna antal positioner blir det två positioner som ligger i mitten. Då väljer man den lägre positionen av de två som **mp**.

#### Exempel 2.2.1

Om vi söker talet **12** i en array med 9 tal, kan det se ut som nedan. Här markerar **vp** och **hp** mellan vilka positioner det sökta talet kan befinna sig.

Här visar jag ett värstafallsscenario, där det krävs maximalt antal jämförelser innan rätt tal hittas i arrayen.

**Steg 1**

<table>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;"><strong>4</strong></td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
</tr>
<tr>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /><br />
<strong>vp</strong></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-4.png" /><strong>mp</strong></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /><strong>hp</strong></td>
</tr>
</tbody>
</table>

**Steg 2**

<table>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
</tr>
<tr>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /><br />
<strong>vp</strong></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-5.png" /><strong>mp</strong></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /><strong>hp</strong></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-4.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
<td style="text-align: center;"><img src="../.img/10-algoritmer/algoritmer-3.png" /></td>
</tr>
</tbody>
</table>

**Steg 3**

|  |  |  |  |  |  |  |  |  |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0 | 1 | **2** | 3 | 4 | 5 | 6 | 7 | 8 |
| ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-5.png) | ![](../.img/10-algoritmer/algoritmer-6.png)**vp, mp** | ![](../.img/10-algoritmer/algoritmer-3.png)**hp** | ![](../.img/10-algoritmer/algoritmer-4.png) | ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-3.png) |

**\
Steg 4**

|  |  |  |  |  |  |  |  |  |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0 | 1 | 2 | **3** | 4 | 5 | 6 | 7 | 8 |
| ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-5.png) | ![](../.img/10-algoritmer/algoritmer-6.png) | ![](../.img/10-algoritmer/algoritmer-7.png)**vp, mp, hp** | ![](../.img/10-algoritmer/algoritmer-4.png) | ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-3.png) | ![](../.img/10-algoritmer/algoritmer-3.png) |

#### Binär sökning, med stegvisa instruktioner

1.  **vp = 0, hp = array.length - 1**

2.  **mp = (hp + vp) / 2**

3.  Om sökt **värde = array\[mp\]** så returnera **mp**.

4.  Om **mp = vp = hp** avsluta och returnera **-1**.

5.  Om **värde \> array\[mp\]** så sätt **vp = mp + 1** annars **hp = mp - 1**.

6.  Gå till **punkt 2**.

# 3 Sorteringsalgoritmer

Det finns en mängd olika sorteringsalgoritmer. Det som skiljer dessa åt är prestandan. d.v.s. hur fort sorteringen utförs. Enklast är då att alltid välja den med bäst prestandan. Men det är som med “prylar”, den bästa “prylen” är oftast den dyraste. Kostnaden kommer här i abstraktion och antalet kodrader. Dessutom är sorteringsalgoritmer olika bra för olika typer av material, d.v.s. hur osorterat materialet är.

## 3.1 Urvalssortering

Denna metod är enkel att förstå, men lite krångligare att implementera.

|  |
|----|
| [![SelctionSort.gif](../.img/10-algoritmer/algoritmer-8.gif)](http://piratelearner.com/en/C/course/computer-science/algorithms/trivial-sorting-algorithms-selection-sort/28/) |

#### Urvalssortering, med stegvisa instruktioner

1.  **N** = antal positioner i listan

2.  Sätt **pos** till **0**.

3.  Leta reda på det minsta talet, **min**, i listan fr.o.m. position **pos** till slutet av listan.

4.  Byt plats så att **min** hamnar på **pos** och talet på plats **pos** hamnar på den position **min** låg på.

5.  Öka **pos** med **1**.

6.  gå till **punkt 2** så länge **pos \< N**

### 3.1.1 Från algoritm till program

Nedan visar hur ett program skapas utifrån en algoritmen. I detta fall algoritmen för urvalssorteringen ovan,

- Först skapar jag en metod, *selectionSort*.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> selectionSort(<strong>int</strong>[] array){</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Punkt 1, 2, 4, 6 kan sammanfattas i en for-loop.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> selectionSort(<strong>int</strong>[] array){</p>
<p><strong>for</strong>(<strong>int</strong> pos = 0; i &lt; array.length; pos++){</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- För punkt 3 skapar jag en separat metod, *findMin*, som returnerar positionen på det minsta talet.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>int</strong> findMin(<strong>int</strong>[] array, <strong>int</strong> fromPos){</p>
<p><strong>int</strong> min = array[fromPos];</p>
<p><strong>int</strong> minPos = fromPos;</p>
<p><strong>for</strong>(<strong>int</strong> i = fromPos + 1; i &lt; array.length; i++){</p>
<p><strong>if</strong>(array[i] &lt; min){</p>
<p>min = array[i];</p>
<p>minPos = i;</p>
<p>}</p>
<p>}</p>
<p><strong>return</strong> minPos;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Efter detta se sorteringsmetoden ut som nedan.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> selectionSort(<strong>int</strong>[] array){</p>
<p><strong>for</strong>(<strong>int</strong> pos = 0; i &lt; array.length; pos++){</p>
<p><strong>int</strong> minPos = findMin(array, pos);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Punkt 4 blir också en separat metod, *swap*.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> swap(<strong>int</strong>[] array, <strong>int</strong> firstPos, <strong>int</strong> secondPos){</p>
<p><strong>int</strong> temp = array[firstPos];</p>
<p>array[firstPos] = array[secondPos];</p>
<p>array[secondPos] = temp;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Den färdiga sorteringsmetoden.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> selectionSort(<strong>int</strong>[] array){</p>
<p><strong>for</strong>(<strong>int</strong> pos = 0; pos &lt; array.length ; pos++){</p>
<p><strong>int</strong> minPos = findMin(array, pos);</p>
<p>swap(array, pos, minPos);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 3.2 Bubbelsortering

Denna sorteringsalgoritm är snabbare än urvalssortering om datan som skall sorteras inte är allt för osorterad.

Algoritmen är att man stegar sig igenom listan om talet efter (pos + 1) är mindre, så byter man plats på talen. Efter en genomgång är sista talet på rätt plats. Man upprepar förfarandet tills listan är sorterad eller att inga byten skett.

|  |
|----|
| [![bubbleSortNew.gif](../.img/10-algoritmer/algoritmer-9.gif)](https://commons.wikimedia.org/wiki/File:Bubble-sort-example-300px.gif) |

#### Bubbelsortering, pseudokod

Pseudokoden utnyttjar metoden *swap* från urvalsorteringen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>bubbleSort(array)</p>
<p>n = array.length<br />
swap = true</p>
<p>while swap = true AND n &gt; 1<br />
n = n -1<br />
i = 0</p>
<p>swap = false</p>
<p>for i = 0 ; i &lt; n; step 1<br />
if array[i] &gt; array[i + 1]<br />
swap(array, i, i+1)<br />
swap = true</p>
<p>i = i + 1</p></td>
</tr>
</tbody>
</table>

# 4 Tidskomplexitet

Tidskomplexitet handlar om hur snabbt en algoritm löser ett problem. Vi ska inte fördjupa oss i detta ämne. Men det är viktigt att beakta hur effektiv en algoritm är.

Tidskomplexiteten för en algoritm bestäms genom att beräkna **antalet steg** som krävs för att lösa uppgiften, inte tiden i sekunder. Detta är naturligt då olika datorer är olika snabba.

### Exempel 4.1

För att åskådliggöra detta gör jag ett test med två olika sorteringsalgoritmer. Jag jämför urvals- och quicksortering. Den senare är inbyggd i Javas klass *Arrays*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong>[] array= <strong>new</strong> <strong>int</strong>[100000];</p>
<p>Random ran = <strong>new</strong> Random();</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i&lt;array.length; i++){</p>
<p>array[i] = ran.nextInt(1000000); // Tal mellan 0 och 10^6</p>
<p>}</p>
<p><strong>int</strong>[] arrayCopy = Arrays.<em>copyOf</em>(array,100000);</p>
<p><strong>long</strong> startTime = System.<em>currentTimeMillis</em>();</p>
<p>selectionSort(arrayCopy);</p>
<p><strong>long</strong> deltaTime = System.<em>currentTimeMillis</em>() - startTime;</p>
<p>System.<em><strong>out</strong></em>.println("Urvalssortering = " + deltaTime + " ms");</p>
<p>startTime = System.<em>currentTimeMillis</em>();</p>
<p>Arrays.<em>sort</em>(array);</p>
<p>deltaTime = System.<em>currentTimeMillis</em>() - startTime;</p>
<p>System.<em><strong>out</strong></em>.println("Quicksort = " + deltaTime + " ms");</p></td>
</tr>
</tbody>
</table>

I först testet skapar jag en lista med 100 000 tal där varje tal ligger mellan 0 och 999 999, vilket gör att listan blir mycket osorterad.

I det andra försöket slumpar jag tal mellan 0 och 9, vilket gör att listan inte blir så extremt osorterad. Här förekommer samma tal på många ställen i listan.

Varje försök består av 5 körningar. Därefter beräknar jag medelvärdet av tiderna.

**Resultat**

|            |                     |               |                       |
|:-----------|:--------------------|:--------------|:----------------------|
| **Försök** | **Urvalssortering** | **Quicksort** | **Förhållande (U/Q)** |
| 1          | 1581 ms             | 20 ms         | 79                    |
| 2          | 1634 ms             | 7 ms          | 233                   |

**Diskussion**

Här ser vi att quicksort är mellan 79 och 233 ggr snabbare.

Om vi tänker oss scenariot att vi har två företag med olika webbplatser men med exakt samma funktioner. På ena webbplatsen använder programmeraren den långsamma algoritmen och på den andra används den snabba algoritmen.

Företaget med programmeraren som använder en långsam algoritm kommer behöva investera i drygt **230** servrar för att klara samma belastning som företaget med **en** server och den snabba algoritmen.

**Slutsats**

Valet av algoritmer kan ha både tidsmässiga och ekonomiska betydelser.
