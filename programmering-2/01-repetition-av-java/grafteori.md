<div>

<span class="c4 c10 c21"></span>

<span class="c56 c33">Grafteori och Programmering                                                Henrik Bygren\
</span>

------------------------------------------------------------------------

</div>

# <span class="c4 c44 c10">Grafteori </span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 20.00px; height: 21.88px;">![](../../.img/01-repetition-av-java/GrafteorimedJava-1.png)</span> <span class="c40"><a href="https://www.google.com/url?q=https://www.youtube.com/playlist?list%3DPLJV19S69MnZpT-6jzNDU7Je3qom7LQm2u&amp;sa=D&amp;source=editors&amp;ust=1796718633498350&amp;usg=AOvVaw0lm_nOzia0f4SzDe94oDIi" class="c24">Filmer som förklarar teorin i praktiken</a></span>

<span class="c2">En graf består av ett antal vertex, noder, med bågar mellan olika vertex. Varje båge kan ha en vikt. </span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 264.50px; height: 105.13px;">![](../../.img/01-repetition-av-java/GrafteorimedJava-2.png)</span>

<span class="c2">Ett binärt sökträd är ett specialfall av en graf.</span>

<span class="c2">Ett praktiskt exempel på graf är en karta till ett gps-program. Där skulle vertex innehålla en stad och bågarna utgöras av vägar mellan städerna. Vikten på bågarna kan vara sträckan mellan städerna.</span>

<span class="c2"></span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 251.50px; height: 122.74px;">![](../../.img/01-repetition-av-java/GrafteorimedJava-3.png)</span>

<span class="c2">Det finns även grafer där en båge är riktad år bägge hållen (undirected), vilket hade fungerat bättre för grafen ovan.</span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 251.50px; height: 122.74px;">![](../../.img/01-repetition-av-java/GrafteorimedJava-4.png)</span>

## <span class="c4 c22 c10">Vertex</span>

<span class="c2">Vertex fyller samma funktion som en nod i en länkad lista. Denna är en behållare för någon form av objekt. Till behållaren finns ett antal bågar som kopplar samman olika objekt (e.g. vertex) med varandra.</span>

## <span class="c4 c22 c10">Båge, edge</span>

<span class="c2">En båge (edge på engelska) är en koppling mellan två vertex, noder. Bågen har en riktning från en vertex till en annan. Bågarna som utgår från en vertex kan lagras internt i vertex.</span>

<span class="c2">En båge har en vikt som är till för att kunna jämföra med andra bågar.</span>

<span class="c2">Det finns även grafer där en båge är riktad åt bägge hållen (undirected). Dessa bör inte sparas i vertex.</span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 255.00px; height: 86.00px;">![](../../.img/01-repetition-av-java/GrafteorimedJava-5.png)</span>

## <span class="c4 c22 c10">Begrepp inom grafteorin</span>

<span class="c2">Här kommer jag endast använda de engelska begreppen.</span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 178.50px; height: 97.81px;">![](../../.img/01-repetition-av-java/GrafteorimedJava-6.png)</span>

<span class="c2">För att förklara de olika begreppen används den oriktade grafen ovan med vertex A till E och bågarna a till g.</span>

|  |  |
|----|----|
| <span class="c4 c19 c10">Begrepp</span> | <span class="c4 c19 c10">Förklaring</span> |
| <span class="c9">Adjacent</span> | En vertex som som har en båge (edge) till en annan vertex. B är <span class="c16">adjacent</span><span class="c2"> till A.</span> |
| <span class="c9">Adjacent list</span> | En lista med alla vertex som har båge till en annan vertex. <span class="c33">En adjacent list </span><span class="c2">till A skall innehålla B och D.</span> |
| <span class="c9">Distance</span> | <span class="c2">Summan av vikterna( ∑weight) från en vertex till en annan.</span> |
| <span class="c9">Edge</span> | En <span class="c16">edge</span><span class="c2"> är en kopplingen mellan två vertex. a till g i figuren är bågar.</span> |
| <span class="c9">Neighbor</span> | Se <span class="c16">adjecent</span><span class="c2">!</span> |
| <span class="c9">Neighborhood</span> | A har grannarna B och D. Se <span class="c9">adjacent list</span> |
| <span class="c9">Vertex</span> | Behållare för någon form av objekt. A till E i figuren. I pluralis <span class="c16">vertices</span><span class="c2"> på engelska men vertex på svenska.</span> |
| <span class="c9">Weight</span> | <span class="c2">Vikten på en båge.</span> |

# <span class="c4 c44 c10">Graf med Java</span>

<span class="c2">Läs detta samtidigt som du implementerar de olika klasserna i avsnittet.</span>

<span class="c2">Vi kommer skapa en graf med riktade bågar (directed graph).</span>

<span class="c2">Vi kommer skapa följande klasser</span>

- <span class="c2">Graph</span>
- <span class="c2">Vertex</span>
- <span class="c2">Edge</span>

<span class="c16 c33">Graph</span><span class="c2"> är själva samlingsklassen för grafen. Eftersom grafen skall vara oberoende av typ kommer våra våra klasser bli generiska.</span>

<span class="c2">Bågens vikt kommer förenklas och representeras av ett heltal.</span>

## Vertex

<table class="c63">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c47 c64"><p><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">class</span><span class="c5"> Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> </span><span class="c4 c0 c3">{</span></p>
<p><span class="c5">   </span><span class="c0 c7">private</span><span class="c5"> T element</span><span class="c4 c0 c3">;</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c20 c5 c16">/** Bågar till intilliggande vertex. */</span></p>
<p><span class="c5">   </span><span class="c0 c7">private</span><span class="c5"> Map</span><span class="c0 c3">&lt;</span><span class="c5">Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;,</span><span class="c5"> Edge</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;&gt;</span><span class="c5"> adjacencyMap </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c7">new</span><span class="c5"> HashMap</span><span class="c0 c3">&lt;</span><span class="c5">Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;,</span><span class="c5"> Edge</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c4 c0 c3">&gt;&gt;();</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c20 c5 c16">/** För att markera om vertex varit besökt vid sökning. */</span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">boolean</span><span class="c5"> visited </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c7">false</span><span class="c4 c0 c3">;</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> Vertex</span><span class="c0 c3">(</span><span class="c5">T element</span><span class="c0 c3">){</span><span class="c5"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> T getElement</span><span class="c0 c3">()</span><span class="c5"> </span><span class="c0 c3">{</span><span class="c5"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">void</span><span class="c5"> addNeighbor</span><span class="c0 c3">(</span><span class="c5">Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> neighbor</span><span class="c0 c3">,</span><span class="c5"> </span><span class="c0 c7">int</span><span class="c5"> weight</span><span class="c0 c3">)</span><span class="c5"> </span><span class="c0 c3">{</span><span class="c5"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> Edge</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> removeNeighbor</span><span class="c0 c3">(</span><span class="c5">Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> neighbor</span><span class="c0 c3">){</span><span class="c5"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> Map</span><span class="c0 c3">&lt;</span><span class="c5">Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;,</span><span class="c5"> Edge</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;&gt;</span><span class="c5"> getNeighbors</span><span class="c0 c3">(){</span><span class="c5"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">int</span><span class="c5"> getWeight</span><span class="c0 c3">(</span><span class="c5">Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> v</span><span class="c0 c3">){</span><span class="c5"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c0 c3">}</span></p></td>
</tr>
</tbody>
</table>

### <span class="c28 c4">Förklaring till delar av klassen</span>

|  |
|----|
| <span class="c0 c7">private</span><span class="c5"> T element</span><span class="c0 c3">;</span> |

<span class="c2">\
Vertex skall lagra element av typen T.\
</span>

|  |
|----|
| <span class="c0 c7">private</span><span class="c5"> Map</span><span class="c0 c3">\<</span><span class="c5">Vertex</span><span class="c0 c3">\<</span><span class="c5">T</span><span class="c0 c3">\>,</span><span class="c5"> Edge</span><span class="c0 c3">\<</span><span class="c5">T</span><span class="c0 c3">\>\></span><span class="c5"> adjacencyMap </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c7">new</span><span class="c5"> HashMap</span><span class="c0 c3">\<</span><span class="c5">Vertex</span><span class="c0 c3">\<</span><span class="c5">T</span><span class="c0 c3">\>,</span><span class="c5"> Edge</span><span class="c0 c3">\<</span><span class="c5">T</span><span class="c0 c3">\>\>();</span> |

<span class="c2">\
Vår adjencent list lagras i en HashMap där nyckeln är vertex till grannen och värdet bågen.</span>

## <span class="c4 c22 c10">Edge</span>

<table class="c14">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c52 c47"><p><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">class</span><span class="c5"> Edge</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> </span><span class="c4 c0 c3">{</span></p>
<p><span class="c5">   </span><span class="c0 c7">private</span><span class="c5"> Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> from</span><span class="c0 c3">,</span><span class="c5"> to</span><span class="c4 c0 c3">;</span></p>
<p><span class="c5">   </span><span class="c0 c7">private</span><span class="c5"> </span><span class="c0 c7">int</span><span class="c5"> weight</span><span class="c4 c0 c3">;</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> Edge</span><span class="c0 c3">(</span><span class="c5">Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> from</span><span class="c0 c3">,</span><span class="c5"> Vertex</span><span class="c0 c3">&lt;</span><span class="c5">T</span><span class="c0 c3">&gt;</span><span class="c5"> to</span><span class="c0 c3">,</span><span class="c5"> </span><span class="c0 c7">int</span><span class="c5"> weight</span><span class="c0 c3">)</span><span class="c5"> </span><span class="c4 c0 c3">{ }</span></p>
<p><span class="c4 c5 c10">           </span></p>
<p><span class="c5">   </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">int</span><span class="c5"> getWeight</span><span class="c4 c0 c3">(){ }</span></p>
<p><span class="c0 c3">}</span></p></td>
</tr>
</tbody>
</table>

## Graph

<table class="c14">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c47 c52"><p><span class="c0 c7">public class Graph</span><span class="c0 c3">&lt;</span><span class="c0">T</span><span class="c0 c3">&gt;</span><span class="c0 c7"> </span><span class="c4 c0 c3">{</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           private Map</span><span class="c0 c3">&lt;</span><span class="c0">T</span><span class="c0 c3">,</span><span class="c0">Vertex</span><span class="c0 c3">&lt;</span><span class="c0">T</span><span class="c0 c3">&gt;&gt;</span><span class="c0 c7"> vertexMap </span><span class="c0 c3">=</span><span class="c0 c7"> new HashMap</span><span class="c0 c3">&lt;</span><span class="c0">T</span><span class="c0 c3">,</span><span class="c0">Vertex</span><span class="c0 c3">&lt;</span><span class="c0">T</span><span class="c4 c0 c3">&gt;&gt;();</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           public Graph</span><span class="c0 c3">(){ </span><span class="c5 c16 c65">/** Tom */</span><span class="c4 c0 c3"> }</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           public void addElement</span><span class="c0 c3">(</span><span class="c0">T e</span><span class="c4 c0 c3">){ }</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           public void addEdge</span><span class="c0 c3">(</span><span class="c0">T from</span><span class="c0 c3">,</span><span class="c0 c7"> T to</span><span class="c0 c3">,</span><span class="c0 c7"> int weight</span><span class="c4 c0 c3">){ }</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           public void removVertex</span><span class="c0 c3">(</span><span class="c0">T e</span><span class="c4 c0 c3">){ }</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           public void removerEdge</span><span class="c0 c3">(</span><span class="c0">T from</span><span class="c0 c3">,</span><span class="c0 c7"> T to</span><span class="c4 c0 c3">){ }</span></p>
<p><span class="c4 c0 c3"></span></p>
<p><span class="c0 c7">       public void setVisited</span><span class="c0 c3">(</span><span class="c0">T e</span><span class="c0 c3">){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">       public boolean isVisited</span><span class="c0 c3">(</span><span class="c0">T e</span><span class="c0 c3">){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">       public boolean allVisited</span><span class="c0 c3">(){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">       public void setAllUnVisited</span><span class="c0 c3">(){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7">       </span></p>
<p><span class="c0 c7">       public void setVisited</span><span class="c0 c3">(</span><span class="c0">T e</span><span class="c0 c3">){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">       public boolean isVisited</span><span class="c0 c3">(</span><span class="c0">T e</span><span class="c0 c3">){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">       public boolean allVisited</span><span class="c0 c3">(){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">       public void setAllUnVisited</span><span class="c0 c3">(){</span><span class="c0 c7"> </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c0 c7"></span></p>
<p><span class="c0 c7">           public int getWeight</span><span class="c0 c3">(</span><span class="c0">T from</span><span class="c0 c3">,</span><span class="c0 c7"> T to</span><span class="c4 c0 c3">){ }</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           public boolean adjacent</span><span class="c0 c3">(</span><span class="c0">T from</span><span class="c0 c3">,</span><span class="c0 c7"> T to</span><span class="c4 c0 c3">){ }</span></p>
<p><span class="c4 c0 c7"> </span></p>
<p><span class="c0 c7">           public Map</span><span class="c0 c3">&lt;</span><span class="c0">T</span><span class="c0 c3">,</span><span class="c0">Integer</span><span class="c0 c3">&gt;</span><span class="c0 c7"> getNeighbors</span><span class="c0 c3">(</span><span class="c0">T e</span><span class="c4 c0 c3">){ }</span></p>
<p><span class="c0 c3">}</span></p></td>
</tr>
</tbody>
</table>

### <span class="c28 c4">Förklaring till delar av klassen</span>

|  |
|----|
| <span class="c0 c7">private Map</span><span class="c0 c3">\<</span><span class="c0">T</span><span class="c0 c3">,</span><span class="c0">Vertex</span><span class="c0 c3">\<</span><span class="c0">T</span><span class="c0 c3">\>\></span><span class="c0 c7"> vertexMap </span><span class="c0 c3">=</span><span class="c0 c7"> new HashMap</span><span class="c0 c3">\<</span><span class="c0">T</span><span class="c0 c3">,</span><span class="c0">Vertex</span><span class="c0 c3">\<</span><span class="c0">T</span><span class="c0 c3">\>\>();</span> |

<span class="c2">\
Alla vertex lagras i en HashMap där elementet är nyckeln och värdet är vertex där elementet “lagras”.</span>

### <span class="c28 c4">GraphTest</span>

<span class="c2">Denna klass testar om vår grafklass fungerar. Vi utgår från grafen nedan.</span>

<span class="c2">Varje inritad båge består två olika bågar som pekar åt motsatta håll. Jag väljer att ge dessa par har samma vikt för att förenkla.</span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 178.50px; height: 97.81px;">![](../../.img/01-repetition-av-java/GrafteorimedJava-7.png)</span>

<span class="c2">Där bågarna har följande värden:</span>

<span class="c2"></span>

|  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|
| <span class="c33">Båge</span> | <span class="c2">a</span> | <span class="c2">b</span> | <span class="c2">c</span> | <span class="c2">d</span> | <span class="c2">e</span> | <span class="c2">f</span> | <span class="c2">g</span> |
| <span class="c33">Vikt</span> | <span class="c2">5</span> | <span class="c2">2</span> | <span class="c2">4</span> | <span class="c2">1</span> | <span class="c2">6</span> | <span class="c2">2</span> | <span class="c2">3</span> |

<span class="c2">\
OBS! Antal bågar blir det dubbla till antalet!</span>

## <span class="c4 c22 c10">GraphTest</span>

<span class="c2">Med denna klass kan du testa om dina klasser fungerar korrekt.</span>

<table class="c14">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c52 c47"><p><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">class</span><span class="c5"> GraphTest </span><span class="c4 c0 c3">{</span></p>
<p><span class="c5">           </span><span class="c0 c7">private</span><span class="c5"> Graph</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c0 c3">&gt;</span><span class="c5"> graph</span><span class="c4 c0 c3">;</span></p>
<p><span class="c4 c5 c10">           </span></p>
<p><span class="c5">           </span><span class="c20 c5 c16">// Vertices</span></p>
<p><span class="c5">           </span><span class="c0 c7">private</span><span class="c5"> String A </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c5 c37">"A"</span><span class="c0 c3">,</span><span class="c5"> B </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c5 c37">"B"</span><span class="c0 c3">,</span><span class="c5"> C </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c5 c37">"C"</span><span class="c0 c3">,</span><span class="c5"> D </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c5 c37">"D"</span><span class="c0 c3">,</span><span class="c5"> E </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c5 c37">"E"</span><span class="c4 c0 c3">;</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">           </span><span class="c20 c5 c16">// Edges x 2</span></p>
<p><span class="c5">           </span><span class="c0 c7">private</span><span class="c5"> </span><span class="c0 c7">int</span><span class="c5"> a </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c43">5</span><span class="c0 c3">,</span><span class="c5"> b </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c43">2</span><span class="c0 c3">,</span><span class="c5"> c </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c43">4</span><span class="c0 c3">,</span><span class="c5"> d </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c43">1</span><span class="c0 c3">,</span><span class="c5"> e </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c43">6</span><span class="c0 c3">,</span><span class="c5"> f </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c43">2</span><span class="c0 c3">,</span><span class="c5"> g </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c43">3</span><span class="c4 c0 c3">;</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">           </span><span class="c0 c7">public</span><span class="c5"> GraphTest</span><span class="c4 c0 c3">(){</span></p>
<p><span class="c5">                 createGraph</span><span class="c4 c0 c3">();</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 </span><span class="c20 c5 c16">/** DFS */</span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">println</span><span class="c0 c3">(</span><span class="c5 c37">"DFS"</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">print</span><span class="c0 c3">(</span><span class="c5 c37">"Start"</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 depthFirstSearch</span><span class="c0 c3">(</span><span class="c5">E</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">println</span><span class="c0 c3">(</span><span class="c5">graph</span><span class="c0 c3">.</span><span class="c5 c29">allVisited</span><span class="c4 c0 c3">());</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">setAllUnVisited</span><span class="c4 c0 c3">();</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 </span><span class="c20 c5 c16">/** BFS */</span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">println</span><span class="c0 c3">(</span><span class="c5 c37">"\nBFS"</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 breadthFirstSearch</span><span class="c0 c3">(</span><span class="c5">A</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">setAllUnVisited</span><span class="c0 c3 c4">();</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 </span><span class="c20 c5 c16">/** Djisktra */</span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">println</span><span class="c0 c3">(</span><span class="c5 c37">"\n\nShortes path"</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 Map</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c0 c3">,</span><span class="c5">VertexDistance</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c0 c3">&gt;&gt;</span><span class="c5"> path </span><span class="c0 c3">=</span><span class="c5"> graph</span><span class="c0 c3">.</span><span class="c5 c29">shortestPath</span><span class="c0 c3">(</span><span class="c5">A</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">println</span><span class="c0 c3">(</span><span class="c5">path</span><span class="c0 c3">.</span><span class="c5 c29">get</span><span class="c0 c3">(</span><span class="c5">C</span><span class="c0 c3">).</span><span class="c5 c29">getDistance</span><span class="c4 c0 c3">());</span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">println</span><span class="c0 c3">(</span><span class="c5">path</span><span class="c0 c3">.</span><span class="c5 c29">get</span><span class="c0 c3">(</span><span class="c5">C</span><span class="c0 c3">).</span><span class="c5 c29">getPrevius</span><span class="c4 c0 c3">());</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">           </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">           </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">void</span><span class="c5"> createGraph</span><span class="c4 c0 c3">(){</span></p>
<p><span class="c5">                 graph </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c7">new</span><span class="c5"> Graph</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c4 c0 c3">&gt;();</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 </span><span class="c5 c16 c20">// Add vertices</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addElement</span><span class="c0 c3">(</span><span class="c5">A</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addElement</span><span class="c0 c3">(</span><span class="c5">B</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addElement</span><span class="c0 c3">(</span><span class="c5">C</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addElement</span><span class="c0 c3">(</span><span class="c5">D</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addElement</span><span class="c0 c3">(</span><span class="c5">E</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 </span><span class="c20 c5 c16">// Add edges</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">A</span><span class="c0 c3">,</span><span class="c5"> B</span><span class="c0 c3">,</span><span class="c5"> a</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">A</span><span class="c0 c3">,</span><span class="c5"> D</span><span class="c0 c3">,</span><span class="c5"> b</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">B</span><span class="c0 c3">,</span><span class="c5"> A</span><span class="c0 c3">,</span><span class="c5"> a</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">B</span><span class="c0 c3">,</span><span class="c5"> C</span><span class="c0 c3">,</span><span class="c5"> e</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">B</span><span class="c0 c3">,</span><span class="c5"> D</span><span class="c0 c3">,</span><span class="c5"> c</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">B</span><span class="c0 c3">,</span><span class="c5"> E</span><span class="c0 c3">,</span><span class="c5"> g</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">C</span><span class="c0 c3">,</span><span class="c5"> B</span><span class="c0 c3">,</span><span class="c5"> e</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">C</span><span class="c0 c3">,</span><span class="c5"> E</span><span class="c0 c3">,</span><span class="c5"> f</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">D</span><span class="c0 c3">,</span><span class="c5"> A</span><span class="c0 c3">,</span><span class="c5"> b</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">D</span><span class="c0 c3">,</span><span class="c5"> B</span><span class="c0 c3">,</span><span class="c5"> c</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">D</span><span class="c0 c3">,</span><span class="c5"> E</span><span class="c0 c3">,</span><span class="c5"> d</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">E</span><span class="c0 c3">,</span><span class="c5"> B</span><span class="c0 c3">,</span><span class="c5"> g</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">E</span><span class="c0 c3">,</span><span class="c5"> C</span><span class="c0 c3">,</span><span class="c5"> f</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">addEdge</span><span class="c0 c3">(</span><span class="c5">E</span><span class="c0 c3">,</span><span class="c5"> D</span><span class="c0 c3">,</span><span class="c5"> d</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">           </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">           </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">void</span><span class="c5"> depthFirstSearch</span><span class="c0 c3">(</span><span class="c5">String start</span><span class="c4 c0 c3">){</span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">print</span><span class="c0 c3">(</span><span class="c5 c37">"-&gt; "</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">print</span><span class="c0 c3">(</span><span class="c5">start</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 Map</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c0 c3">,</span><span class="c5"> Integer</span><span class="c0 c3">&gt;</span><span class="c5"> adjacencyMap </span><span class="c0 c3">=</span><span class="c5"> graph</span><span class="c0 c3">.</span><span class="c5 c29">getNeighbors</span><span class="c0 c3">(</span><span class="c5">start</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">setVisited</span><span class="c0 c3">(</span><span class="c5">start</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 </span><span class="c0 c7">for</span><span class="c0 c3">(</span><span class="c5">String </span><span class="c5 c46">key:</span><span class="c5"> adjacencyMap</span><span class="c0 c3">.</span><span class="c5 c29">keySet</span><span class="c4 c0 c3">()){</span></p>
<p><span class="c5">                        </span><span class="c0 c7">if</span><span class="c0 c3">(!</span><span class="c5">graph</span><span class="c0 c3">.</span><span class="c5 c29">isVisited</span><span class="c0 c3">(</span><span class="c5">key</span><span class="c4 c0 c3">)){</span></p>
<p><span class="c5">                              System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">print</span><span class="c0 c3">(</span><span class="c5 c37">" -"</span><span class="c5"> </span><span class="c0 c3">+</span><span class="c5"> graph</span><span class="c0 c3">.</span><span class="c5 c29">getWeight</span><span class="c0 c3">(</span><span class="c5">start</span><span class="c0 c3">,</span><span class="c5"> key</span><span class="c4 c0 c3">));</span></p>
<p><span class="c5">                              depthFirstSearch</span><span class="c0 c3">(</span><span class="c5">key</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                        </span><span class="c4 c0 c3">}</span></p>
<p><span class="c5">                 </span><span class="c4 c0 c3">}</span></p>
<p><span class="c5">           </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">           </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">void</span><span class="c5"> breadthFirstSearch</span><span class="c0 c3">(</span><span class="c5">String start</span><span class="c4 c0 c3">){</span></p>
<p><span class="c5">                 graph</span><span class="c0 c3">.</span><span class="c5 c29">setVisited</span><span class="c0 c3">(</span><span class="c5">start</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 Queue</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c0 c3">&gt;</span><span class="c5"> queue </span><span class="c0 c3">=</span><span class="c5"> </span><span class="c0 c7">new</span><span class="c5"> LinkedList</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c4 c0 c3">&gt;();</span></p>
<p><span class="c5">                 queue</span><span class="c0 c3">.</span><span class="c5 c29">add</span><span class="c0 c3">(</span><span class="c5">start</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">print</span><span class="c0 c3">(</span><span class="c5 c37">"Start -&gt; "</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                 </span><span class="c0 c7">while</span><span class="c0 c3">(!</span><span class="c5">queue</span><span class="c0 c3">.</span><span class="c5 c29">isEmpty</span><span class="c4 c0 c3">()){</span></p>
<p><span class="c5">                        String element </span><span class="c0 c3">=</span><span class="c5"> queue</span><span class="c0 c3">.</span><span class="c5 c29">poll</span><span class="c4 c0 c3">();</span></p>
<p><span class="c5">                        System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">print</span><span class="c0 c3">(</span><span class="c5">element</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                        Map</span><span class="c0 c3">&lt;</span><span class="c5">String</span><span class="c0 c3">,</span><span class="c5"> Integer</span><span class="c0 c3">&gt;</span><span class="c5"> neighborHood </span><span class="c0 c3">=</span><span class="c5"> graph</span><span class="c0 c3">.</span><span class="c5 c29">getNeighbors</span><span class="c0 c3">(</span><span class="c5">element</span><span class="c4 c0 c3">);</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">                        </span><span class="c0 c7">for</span><span class="c0 c3">(</span><span class="c5">String neighbor </span><span class="c0 c3">:</span><span class="c5"> neighborHood</span><span class="c0 c3">.</span><span class="c5 c29">keySet</span><span class="c4 c0 c3">()){</span></p>
<p><span class="c5">                              </span><span class="c0 c7">if</span><span class="c0 c3">(!</span><span class="c5">graph</span><span class="c0 c3">.</span><span class="c5 c29">isVisited</span><span class="c0 c3">(</span><span class="c5">neighbor</span><span class="c4 c0 c3">)){</span></p>
<p><span class="c5">                                     queue</span><span class="c0 c3">.</span><span class="c5 c29">add</span><span class="c0 c3">(</span><span class="c5">neighbor</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                                     graph</span><span class="c0 c3">.</span><span class="c5 c29">setVisited</span><span class="c0 c3">(</span><span class="c5">neighbor</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                              </span><span class="c4 c0 c3">}</span></p>
<p><span class="c5">                        </span><span class="c4 c0 c3">}</span></p>
<p><span class="c5">                        </span><span class="c0 c7">if</span><span class="c0 c3">(!</span><span class="c5">queue</span><span class="c0 c3">.</span><span class="c5 c29">isEmpty</span><span class="c4 c0 c3">())</span></p>
<p><span class="c5">                              System</span><span class="c0 c3">.</span><span class="c5 c29">out</span><span class="c0 c3">.</span><span class="c5 c29">print</span><span class="c0 c3">(</span><span class="c5 c37">" --&gt; "</span><span class="c4 c0 c3">);</span></p>
<p><span class="c5">                 </span><span class="c4 c0 c3">}</span></p>
<p><span class="c5">           </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c5">           </span><span class="c0 c7">public</span><span class="c5"> </span><span class="c0 c7">static</span><span class="c5"> </span><span class="c0 c7">void</span><span class="c5"> main</span><span class="c0 c3">(</span><span class="c5">String</span><span class="c0 c3">[]</span><span class="c5"> args</span><span class="c0 c3">)</span><span class="c5"> </span><span class="c4 c0 c3">{</span></p>
<p><span class="c5">                 </span><span class="c0 c7">new</span><span class="c5"> GraphTest</span><span class="c4 c0 c3">();</span></p>
<p><span class="c5">           </span><span class="c4 c0 c3">}</span></p>
<p><span class="c4 c5 c10"> </span></p>
<p><span class="c0 c3">}</span></p></td>
</tr>
</tbody>
</table>

# <span class="c4 c44 c10">Sökning och traversering</span>

<span class="c2">Att förstå och implementera sökalgoritmer och traversera i grafer ger förmågan att tänka datalogiskt (computational thinking), vilket är den viktigaste förmågan vid problemlösning inom datavetenskapen. </span>

<span class="c2">Många av implementeringarna kan användas i modifierade varianter för att lösa andra typer av problem. Vissa typer av problem kan bli klumpiga om man löser dessa med grafer, men tekniken kan vara användbar.</span>

### <span class="c4 c28">Depth-First-Search</span>

<span class="c2">För att beskriva denna sökning hänvisar jag till filmen nedan.</span>

<span class="c40"><a href="https://www.google.com/url?q=https://youtu.be/Xmo6rlYxAxc&amp;sa=D&amp;source=editors&amp;ust=1796718633526834&amp;usg=AOvVaw2EWrbXm_N9P5kay0NFbYQg" class="c24">https://youtu.be/Xmo6rlYxAxc</a></span>

### <span class="c28 c4">Breadth-First-Search</span>

<span class="c2">För att beskriva denna sökning hänvisar jag till filmen nedan.</span>

<span class="c15"><a href="https://www.google.com/url?q=https://youtu.be/X-zQxuQD3x8&amp;sa=D&amp;source=editors&amp;ust=1796718633527012&amp;usg=AOvVaw16XH0gjb1q9VNZBqSufl5i" class="c24">https://youtu.be/X-zQxuQD3x8</a></span>

<span class="c4 c19 c10">Pseudokod</span>

<table class="c14">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c52"><p><span class="c0">besök</span><span class="c5">(</span><span class="c0 c16">nod</span><span class="c4 c5 c10">)</span></p>
<p><span class="c4 c5 c10">        skriv ut nodens innehåll</span></p>
<p><span class="c5">        sätt </span><span class="c0">nod</span><span class="c4 c5 c10"> till besökt</span></p>
<p><span class="c5">        För alla grannar till </span><span class="c0">nod</span><span class="c5"> som </span><span class="c0">granne</span></p>
<p><span class="c4 c5 c10">                om granne ej besökt</span></p>
<p><span class="c5">                        </span><span class="c0">besök</span><span class="c5">(</span><span class="c0 c16">granne</span><span class="c4 c5 c10">)</span></p>
<p><span class="c4 c5 c10">                </span></p>
<p><span class="c0">besök</span><span class="c5">(</span><span class="c0">A</span><span class="c5">)</span></p></td>
</tr>
</tbody>
</table>

<span class="c61 c35"></span>

### <span class="c28 c4">Shortest-Path-Search med Dijkstra algoritmen</span>

<span class="c2">Här handlar det om att hitta kortaste vägen, distance, mellan två vertex i en graf. Distansen mellan två noder beräknas genom att ta summan av bågarnas vikter som ger en möjlig väg.</span>

<span class="c2">För att beskriva denna sökning hänvisar jag till filmen nedan.</span>

<span class="c15"><a href="https://www.google.com/url?q=https://youtu.be/bwZTtCksf3E&amp;sa=D&amp;source=editors&amp;ust=1796718633528083&amp;usg=AOvVaw0o3e_CNfAYYb1CQWzcS8Is" class="c24">https://youtu.be/bwZTtCksf3E</a></span>

<span class="c4 c19 c10">Pseudokod</span>

<table class="c14">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c52"><p><span class="c0">shortestPath(from)</span></p>
<p><span class="c5">    </span><span class="c0">from</span><span class="c4 c5 c10">.distance = 0;</span></p>
<p><span class="c5">    </span><span class="c0">priorityQueue</span><span class="c5">.add(</span><span class="c0">from</span><span class="c4 c5 c10">)</span></p>
<p><span class="c4 c5 c10">        </span></p>
<p><span class="c5">    while </span><span class="c0">priorityQueue</span><span class="c4 c5 c10"> not empty</span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c5">         </span><span class="c0">from</span><span class="c5"> = </span><span class="c0">priorityQueue</span><span class="c4 c5 c10">.poll</span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c5">         for all </span><span class="c0">neighbors</span><span class="c5"> to </span><span class="c0">from</span><span class="c5"> as </span><span class="c4 c0 c10">to</span></p>
<p><span class="c4 c0 c10"></span></p>
<p><span class="c0">              </span><span class="c5">if not</span><span class="c0"> to.</span><span class="c4 c5 c10">visited</span></p>
<p><span class="c0">                  distance = from</span><span class="c5">.distance + </span><span class="c0">from</span><span class="c5">.weight(</span><span class="c0">to</span><span class="c4 c5 c10">)</span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c5">                  if </span><span class="c0">to</span><span class="c4 c5 c10">.distance&gt;distance</span></p>
<p><span class="c5">      </span><span class="c0">to</span><span class="c4 c5 c10">.distance = distance</span></p>
<p><span class="c5">      </span><span class="c23">to</span><span class="c57">.setPrevius = </span><span class="c23">from</span></p>
<p><span class="c5">      </span><span class="c0">priorityQueue</span><span class="c5">.remove(</span><span class="c0">from</span><span class="c4 c5 c10">)</span></p>
<p><span class="c5">      </span><span class="c0">priorityQueue</span><span class="c5">.add(</span><span class="c0">to</span><span class="c4 c5 c10">)  </span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c4 c5 c10">          from.visited = true</span></p></td>
</tr>
</tbody>
</table>

<span class="c35 c4"></span>

### <span class="c28 c4">Shortest-Path-Search med heuristisk sökning</span>

<span class="c15"><a href="https://www.google.com/url?q=https://youtu.be/u2WaTA0SLMI&amp;sa=D&amp;source=editors&amp;ust=1796718633530214&amp;usg=AOvVaw0mhsot_UI56tz4mtENQEij" class="c24">https://youtu.be/u2WaTA0SLMI</a></span>

Ett generellt sätt att förbättra sökning efter kortaste vägen mellan två noder är med heuristik<span class="c2"> försöka finna en lätt beräknad, heuristisk, metod som uppskattar hur långt från målet man är i en given nod.</span>

<span class="c2">På en karta har man m.h.a gps-koordinaterna möjlighet att beräkna fågelvägen mellan olika noder. Lämpligt är att hela tiden prioritera noder med kortast “fågelvägen” till destinationen.</span>

Denna typ av sökning fungerar med <span class="c16 c33">Dijkstra</span> algoritmen. Distansen för varje nod beräknas genom att lägga till fågelvägen,heuristik, från noden till målet. Nu kallas algoritmen ofta för <span class="c33">A\*</span><span class="c2"> (A-star).</span>

<span class="c2">För att pseudokoden nedan skall fungera måste våra vertex (nod) även innehålla koordinaterna x och y. </span>

<table class="c14">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c52"><p><span class="c0">shortestPath(startNod, endNode)</span></p>
<p><span class="c5">    </span><span class="c0">startNod</span><span class="c4 c5 c10">.distance = 0;</span></p>
<p><span class="c5">    </span><span class="c0">priorityQueue</span><span class="c5">.add(</span><span class="c0">startNod</span><span class="c4 c5 c10">)</span></p>
<p><span class="c4 c5 c10">        </span></p>
<p><span class="c5">    while </span><span class="c0">priorityQueue</span><span class="c4 c5 c10"> not empty</span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c5">         </span><span class="c0">from</span><span class="c5"> = </span><span class="c0">priorityQueue</span><span class="c4 c5 c10">.poll</span></p>
<p><span class="c5">        if </span><span class="c0">from</span><span class="c5"> = </span><span class="c0">endNode</span><span class="c4 c5 c10"> return</span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c5">         for all </span><span class="c0">neighbors</span><span class="c5"> to </span><span class="c0">from</span><span class="c5"> as </span><span class="c4 c0 c10">to</span></p>
<p><span class="c4 c0 c10"></span></p>
<p><span class="c0">            </span><span class="c5">if not</span><span class="c0"> to.</span><span class="c4 c5 c10">visited</span></p>
<p><span class="c0">              distance = from</span><span class="c5">.distance + </span><span class="c0">from</span><span class="c5">.weight(</span><span class="c0">to</span><span class="c5">) + </span><span class="c0">heuristic</span><span class="c5">(</span><span class="c0">to</span><span class="c5">, </span><span class="c0">endNode</span><span class="c4 c5 c10">)</span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c5">              if </span><span class="c0">to</span><span class="c4 c5 c10">.distance&gt;distance</span></p>
<p><span class="c5">   </span><span class="c0">to</span><span class="c4 c5 c10">.distance = distance</span></p>
<p><span class="c23">      to</span><span class="c57">.setPrevius = </span><span class="c23">from</span></p>
<p><span class="c5">   </span><span class="c0">priorityQueue</span><span class="c5">.remove(</span><span class="c0">from</span><span class="c4 c5 c10">)</span></p>
<p><span class="c5">   </span><span class="c0">priorityQueue</span><span class="c5">.add(</span><span class="c0">to</span><span class="c4 c5 c10">)  </span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c4 c5 c10">          from.visited = true</span></p>
<p><span class="c4 c5 c10"></span></p>
<p><span class="c4 c0 c10">heuristic(nod, endNod)</span></p>
<p><span class="c5">    return sqrt((nod.x - endNod.x)</span><span class="c5 c54">2</span><span class="c5"> + (nod.y - endNod.y)</span><span class="c5 c54">2</span></p></td>
</tr>
</tbody>
</table>

<span class="c2"></span>

<span class="c2"></span>

------------------------------------------------------------------------

<span class="c2"></span>

# <span class="c4 c10 c44">Uppgifter</span>

<span class="c4 c19 c10">Arbetet med uppgifterna kommer antagligen kräva att du bollar dina tankar och idéer med läraren. Uppgifterna ligger på högre universitetsnivå, men är bra att behärska för att lyckas i programmeringstävlingar.</span>

<span class="c4 c19 c10">Du kommer antagligen inte ha en direkt men däremot indirekt nytta av uppgifterna för att bli bättre på tävlingsprogrammering. Många av tankestrategierna är liknande de som används för att lösa olika datalogiska problem.</span>

<span class="c4 c19 c10">Uppgifterna kommer att direkt förbereda dig för högre studier på universitetet inom datavetenskap.</span>

## <span class="c4 c10 c22">Uppgift 1</span>

Skapa klasserna <span class="c16 c33">Vertex</span> och <span class="c16 c33">Edge</span><span class="c2">.</span>

## <span class="c4 c22 c10">Uppgift 2</span>

Skapa klassen <span class="c16 c33">Graph</span> och testkör mot <span class="c16 c33">GraphTest.java</span><span class="c2">.</span>

## <span class="c4 c22 c10">Uppgift 3</span>

Skapa metoden <span class="c16 c33">shortestPath(T from)</span> i klassen <span class="c16 c33">Graph</span><span class="c2"> med Dijksta’s algoritm. </span>

<span class="c2">Testa att metoden fungerar.</span>

## <span class="c4 c22 c10">Uppgift 4</span>

<span class="c2">Uppgiften ger insikt i hur navigeringsprogram fungerar för att ta fram bästa vägen till en destination.</span>

Du skall skapa en metod <span class="c16 c33">shortestPath(T from, T to)</span><span class="c2"> som med A\* sökning hittar kortaste vägen mellan två vertex. A\* sökning använder sig av Dijkstra’s algoritm med heuristik.</span>

<span class="c2">Testa med följande exempel och undersök hur man kör från A till K.</span>

<span class="c2"></span>

<table class="c14">
<tbody>
<tr class="c38">
<td class="c32 c47"><p><span class="c4 c19 c10">Nod</span></p></td>
<td class="c34 c47"><p><span class="c4 c19 c10">Koordinat</span></p></td>
<td rowspan="13" class="c17"><p><span class="c2"></span></p></td>
<td class="c13 c47"><p><span class="c4 c19 c10">Båge</span></p></td>
<td class="c50 c47"><p><span class="c4 c10 c19">Längd</span></p></td>
<td rowspan="13" class="c25"><p><span class="c2"></span></p></td>
<td class="c26 c47"><p><span class="c4 c19 c10">Båge</span></p></td>
<td class="c41 c47"><p><span class="c4 c19 c10">Längd</span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">A</span></p></td>
<td class="c34"><p><span class="c2">(5,10)</span></p></td>
<td class="c13"><p><span class="c2">a</span></p></td>
<td class="c50"><p><span class="c2">5</span></p></td>
<td class="c26"><p><span class="c2">m</span></p></td>
<td class="c41"><p><span class="c2">3</span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">B</span></p></td>
<td class="c34"><p><span class="c2">(3,11)</span></p></td>
<td class="c13"><p><span class="c2">b</span></p></td>
<td class="c50"><p><span class="c2">7</span></p></td>
<td class="c26"><p><span class="c2">n</span></p></td>
<td class="c41"><p><span class="c2">2</span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">C</span></p></td>
<td class="c34"><p><span class="c2">(1,9)</span></p></td>
<td class="c13"><p><span class="c2">c</span></p></td>
<td class="c50"><p><span class="c2">3</span></p></td>
<td class="c26"><p><span class="c2">o</span></p></td>
<td class="c41"><p><span class="c2">1</span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">D</span></p></td>
<td class="c34"><p><span class="c2">(8,11)</span></p></td>
<td class="c13"><p><span class="c2">d</span></p></td>
<td class="c50"><p><span class="c2">4</span></p></td>
<td class="c26"><p><span class="c2">p</span></p></td>
<td class="c41"><p><span class="c2">3</span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">E</span></p></td>
<td class="c34"><p><span class="c2">(5,5)</span></p></td>
<td class="c13"><p><span class="c2">e</span></p></td>
<td class="c50"><p><span class="c2">5</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">F</span></p></td>
<td class="c34"><p><span class="c2">(10,1)</span></p></td>
<td class="c13"><p><span class="c2">f</span></p></td>
<td class="c50"><p><span class="c2">2</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">G</span></p></td>
<td class="c34"><p><span class="c2">(3,4)</span></p></td>
<td class="c13"><p><span class="c2">g</span></p></td>
<td class="c50"><p><span class="c2">3</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">H</span></p></td>
<td class="c34"><p><span class="c2">(9,4)</span></p></td>
<td class="c13"><p><span class="c2">h</span></p></td>
<td class="c50"><p><span class="c2">6</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">I</span></p></td>
<td class="c34"><p><span class="c2">(3,7)</span></p></td>
<td class="c13"><p><span class="c2">i</span></p></td>
<td class="c50"><p><span class="c2">5</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">J</span></p></td>
<td class="c34"><p><span class="c2">(9,8)</span></p></td>
<td class="c13"><p><span class="c2">j</span></p></td>
<td class="c50"><p><span class="c2">4</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">K</span></p></td>
<td class="c34"><p><span class="c2">(6,3)</span></p></td>
<td class="c13"><p><span class="c2">k</span></p></td>
<td class="c50"><p><span class="c2">5</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
<tr class="c38">
<td class="c32"><p><span class="c2">L</span></p></td>
<td class="c34"><p><span class="c2">(7,6)</span></p></td>
<td class="c13"><p><span class="c2">l</span></p></td>
<td class="c50"><p><span class="c2">4</span></p></td>
<td class="c26"><p><span class="c2"></span></p></td>
<td class="c41"><p><span class="c2"></span></p></td>
</tr>
</tbody>
</table>

<span class="c2"></span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 601.70px; height: 521.33px;">![Skärmavbild 2017-03-21 kl. 09.21.15.png](../../.img/01-repetition-av-java/GrafteorimedJava-8.png)</span>

<span class="c2"></span>

<span class="c2"></span>

<span class="c2"></span>

<span class="c2"> </span>

<div>

<span class="c2"></span>

</div>
