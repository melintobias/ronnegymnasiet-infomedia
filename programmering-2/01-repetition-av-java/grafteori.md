---
titel: Grafteori
kurs: programmering-2
moment: 01-repetition-av-java
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, datastrukturer, grafer, dijkstra, a-stjärna, generiska klasser]
licens: CC-BY-NC-SA-4.0
---

# Grafteori

_Programmering 2 · Moment 1 · Repetition av Java · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

En graf består av ett antal noder, _vertex_, med bågar mellan sig. Varje båge kan ha en vikt. Läs [Länkade listor](lankade-listor.md) först, eftersom en vertex fungerar ungefär som en nod i en länkad lista.

```mermaid
flowchart TD
    v1[Vertex 1] -- 2 --> v2[Vertex 2]
    v2 -- 3 --> v1
    v1 -- 2 --> v4[Vertex 4]
    v3[Vertex 3] -- 4 --> v1
    v4 -- 1 --> v3
    v4 -- 2 --> v5[Vertex 5]
```

Ett binärt sökträd är ett specialfall av en graf.

Ett praktiskt exempel på en graf är kartan i ett GPS-program. Där innehåller varje vertex en stad, och bågarna är vägar mellan städerna. Vikten på en båge kan vara avståndet mellan städerna.

```mermaid
flowchart TD
    malmo[Malmö] -- 300 km --> goteborg[Göteborg]
    goteborg -- 300 km --> malmo
    malmo -- 600 km --> stockholm[Stockholm]
    stockholm -- 600 km --> malmo
    goteborg -- 400 km --> stockholm
    stockholm -- 400 km --> goteborg
```

En väg går att köra åt båda hållen. Därför passar en oriktad graf (undirected), där bågen gäller åt båda hållen, bättre för kartan ovan.

```mermaid
flowchart TD
    malmo[Malmö] -- 300 km --- goteborg[Göteborg]
    malmo -- 600 km --- stockholm[Stockholm]
    goteborg -- 400 km --- stockholm
```

## Vertex

En vertex fyller samma funktion som en nod i en länkad lista. Den är en behållare för något objekt. Från en vertex går ett antal bågar som kopplar ihop den med andra vertex.

## Båge (edge)

En båge (edge) är en koppling mellan två vertex. I en riktad graf går bågen från en vertex till en annan. Bågarna som utgår från en vertex kan lagras i den vertexen.

En båge har en vikt, så att den kan jämföras med andra bågar.

I en oriktad graf gäller bågen åt båda hållen. I implementationen nedan representeras en oriktad båge av två riktade bågar, en åt varje håll.

```mermaid
flowchart LR
    r1[Vertex 1] -- Riktad --> r2[Vertex 2]
    o1[Vertex 1] -- Oriktad --- o2[Vertex 2]
```

## Begrepp inom grafteorin

Begreppen anges på engelska, eftersom det är de termerna du möter i litteratur och kod.

```mermaid
flowchart TD
    A((A)) -- a --- B((B))
    B -- e --- C((C))
    A -- b --- D((D))
    B -- c --- D
    B -- g --- E((E))
    C -- f --- E
    D -- d --- E
```

Tabellen förklarar begreppen med den oriktade grafen ovan, med noderna A till E och bågarna a till g.

| Begrepp | Förklaring |
| --- | --- |
| _Adjacent_ | En vertex är adjacent (intilliggande) till en annan vertex om det finns en båge mellan dem. B är adjacent till A. |
| _Adjacency list_ | En lista med alla vertex som en viss vertex har bågar till. A:s adjacency list innehåller B och D. |
| _Distance_ | Summan av vikterna (∑ weight) längs en väg från en vertex till en annan. |
| _Edge_ | En båge, det vill säga kopplingen mellan två vertex. a till g i figuren är bågar. |
| _Neighbor_ | Samma som adjacent. |
| _Neighborhood_ | Alla grannar till en vertex. A har grannarna B och D. Se _adjacency list_. |
| _Vertex_ | En behållare för något objekt. A till E i figuren. Pluralformen på engelska är _vertices_. På svenska säger man oftast nod eller hörn. |
| _Weight_ | Vikten på en båge. |

## Graf med Java

Läs avsnittet samtidigt som du skriver klasserna. Du ska skriva en graf med riktade bågar (directed graph) och följande klasser:

- `Graph`
- `Vertex`
- `Edge`

`Graph` är samlingsklassen för grafen. Grafen ska fungera med alla typer av element, så klasserna är generiska. Bågens vikt förenklas till ett heltal.

Klasserna nedan är skelett. Metoderna kastar `UnsupportedOperationException` tills du ersätter innehållet med din egen kod. Då kompilerar koden redan från början.

### Vertex

```java
import java.util.HashMap;
import java.util.Map;

public class Vertex<T> {
    private T element;

    /** Bågar till intilliggande vertex. */
    private Map<Vertex<T>, Edge<T>> adjacencyMap = new HashMap<>();

    /** Markerar om vertexen har besökts vid en sökning. */
    public boolean visited = false;

    public Vertex(T element) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public T getElement() {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public void addNeighbor(Vertex<T> neighbor, int weight) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public Edge<T> removeNeighbor(Vertex<T> neighbor) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public Map<Vertex<T>, Edge<T>> getNeighbors() {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public int getWeight(Vertex<T> v) {
        throw new UnsupportedOperationException("Inte implementerad");
    }
}
```

Fältet `element` lagrar vertexens element av typen `T`.

Fältet `adjacencyMap` är vertexens adjacency list. Den lagras i en `HashMap` där nyckeln är grannens vertex och värdet är bågen dit.

### Edge

```java
public class Edge<T> {
    private Vertex<T> from, to;
    private int weight;

    public Edge(Vertex<T> from, Vertex<T> to, int weight) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public int getWeight() {
        throw new UnsupportedOperationException("Inte implementerad");
    }
}
```

### Graph

```java
import java.util.HashMap;
import java.util.Map;

public class Graph<T> {
    private Map<T, Vertex<T>> vertexMap = new HashMap<>();

    public void addElement(T e) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public void addEdge(T from, T to, int weight) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public void removeVertex(T e) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public void removeEdge(T from, T to) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public void setVisited(T e) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public boolean isVisited(T e) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public boolean allVisited() {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public void setAllUnvisited() {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public int getWeight(T from, T to) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public boolean adjacent(T from, T to) {
        throw new UnsupportedOperationException("Inte implementerad");
    }

    public Map<T, Integer> getNeighbors(T e) {
        throw new UnsupportedOperationException("Inte implementerad");
    }
}
```

Alla vertex lagras i `vertexMap`, en `HashMap` där elementet är nyckeln och värdet är den vertex som lagrar elementet.

### GraphTest

Klassen `GraphTest` testar om dina klasser fungerar. Testet använder grafen nedan.

Varje inritad båge består av två riktade bågar åt motsatt håll. Bågarna i ett par har samma vikt för enkelhetens skull. Grafen har alltså dubbelt så många bågar som figuren visar.

```mermaid
flowchart TD
    A((A)) <-- a --> B((B))
    B <-- e --> C((C))
    A <-- b --> D((D))
    B <-- c --> D
    B <-- g --> E((E))
    C <-- f --> E
    D <-- d --> E
```

Bågarna har följande vikter:

| Båge | a | b | c | d | e | f | g |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Vikt | 5 | 2 | 4 | 1 | 6 | 2 | 3 |

Kommentarerna i slutet av `run` testar Dijkstras algoritm från uppgift 3. Ta bort kommentarstecknen när du har gjort uppgiften. Kortaste vägen från A till C är 5 och går via E.

```java
import java.util.ArrayDeque;
import java.util.Map;
import java.util.Queue;

public class GraphTest {
    private Graph<String> graph;

    // Vertex
    private final String A = "A", B = "B", C = "C", D = "D", E = "E";

    // Bågarnas vikter, varje båge läggs till åt båda hållen
    private final int a = 5, b = 2, c = 4, d = 1, e = 6, f = 2, g = 3;

    public void run() {
        createGraph();

        System.out.println("DFS");
        System.out.print("Start");
        depthFirstSearch(E);
        System.out.println();
        System.out.println(graph.allVisited());
        graph.setAllUnvisited();

        System.out.println("\nBFS");
        breadthFirstSearch(A);
        graph.setAllUnvisited();

        // System.out.println("\n\nKortaste vägen");
        // Map<String, VertexDistance<String>> path = graph.shortestPath(A);
        // System.out.println(path.get(C).getDistance());
        // System.out.println(path.get(C).getPrevious());
    }

    public void createGraph() {
        graph = new Graph<>();

        graph.addElement(A);
        graph.addElement(B);
        graph.addElement(C);
        graph.addElement(D);
        graph.addElement(E);

        graph.addEdge(A, B, a);
        graph.addEdge(A, D, b);
        graph.addEdge(B, A, a);
        graph.addEdge(B, C, e);
        graph.addEdge(B, D, c);
        graph.addEdge(B, E, g);
        graph.addEdge(C, B, e);
        graph.addEdge(C, E, f);
        graph.addEdge(D, A, b);
        graph.addEdge(D, B, c);
        graph.addEdge(D, E, d);
        graph.addEdge(E, B, g);
        graph.addEdge(E, C, f);
        graph.addEdge(E, D, d);
    }

    public void depthFirstSearch(String start) {
        System.out.print(" -> " + start);
        Map<String, Integer> adjacencyMap = graph.getNeighbors(start);
        graph.setVisited(start);

        for (String key : adjacencyMap.keySet()) {
            if (!graph.isVisited(key)) {
                System.out.print(" -" + graph.getWeight(start, key));
                depthFirstSearch(key);
            }
        }
    }

    public void breadthFirstSearch(String start) {
        graph.setVisited(start);
        Queue<String> queue = new ArrayDeque<>();
        queue.add(start);
        System.out.print("Start -> ");

        while (!queue.isEmpty()) {
            String element = queue.poll();
            System.out.print(element);
            Map<String, Integer> neighborhood = graph.getNeighbors(element);

            for (String neighbor : neighborhood.keySet()) {
                if (!graph.isVisited(neighbor)) {
                    queue.add(neighbor);
                    graph.setVisited(neighbor);
                }
            }

            if (!queue.isEmpty()) {
                System.out.print(" --> ");
            }
        }
        System.out.println();
    }

    public static void main(String[] args) {
        new GraphTest().run();
    }
}
```

## Sökning och traversering

Att förstå och implementera sökning och traversering i grafer tränar datalogiskt tänkande (computational thinking), en central förmåga för problemlösning inom datavetenskap.

Många av implementationerna går att modifiera för att lösa andra typer av problem. Vissa problem blir klumpiga att lösa med grafer, men tekniken är ofta användbar.

### Djupet först (depth-first search)

Djupet först-sökning går så långt som möjligt längs en väg innan den backar och provar nästa granne. Filmen 🎞️ [Depth-first search](https://youtu.be/Xmo6rlYxAxc) visar hur sökningen fungerar.

```text
besök(nod)
    skriv ut nodens innehåll
    markera nod som besökt
    för varje granne till nod
        om granne inte är besökt
            besök(granne)

besök(A)
```

### Bredden först (breadth-first search)

Bredden först-sökning besöker alla grannar till en nod innan den går vidare till grannarnas grannar. Den använder en kö. Filmen 🎞️ [Breadth-first search](https://youtu.be/X-zQxuQD3x8) visar hur sökningen fungerar.

```text
bfs(start)
    markera start som besökt
    lägg start i kön
    så länge kön inte är tom
        nod = ta första noden ur kön
        skriv ut nodens innehåll
        för varje granne till nod
            om granne inte är besökt
                markera granne som besökt
                lägg granne i kön
```

### Kortaste vägen med Dijkstras algoritm

Dijkstras algoritm hittar den kortaste vägen (distance) från en vertex till alla andra i en graf. Avståndet längs en väg är summan av vikterna på bågarna. Algoritmen kräver att ingen vikt är negativ. Filmen 🎞️ [Dijkstras algoritm](https://youtu.be/bwZTtCksf3E) visar hur sökningen fungerar.

Prioritetskön sorterar noderna efter `distance`, så att `poll` alltid ger noden med kortast avstånd hittills. Javas `PriorityQueue` fungerar.[^dijkstra]

```text
shortestPath(start)
    sätt distance till oändligheten för alla noder
    start.distance = 0
    priorityQueue.add(start)
    så länge priorityQueue inte är tom
        from = priorityQueue.poll()
        om from är besökt
            fortsätt med nästa varv
        markera from som besökt
        för varje granne to till from
            om to inte är besökt
                distance = from.distance + vikt(from, to)
                om distance < to.distance
                    to.distance = distance
                    to.previous = from
                    priorityQueue.add(to)
```

### Kortaste vägen med heuristisk sökning (A*)

När du söker kortaste vägen till ett bestämt mål kan du ofta snabba upp sökningen med en _heuristik_: en enkel beräkning som uppskattar hur långt det är kvar till målet från en viss nod. Filmen 🎞️ [Heuristisk sökning](https://youtu.be/u2WaTA0SLMI) visar idén.

På en karta kan du räkna ut fågelvägen mellan två noder med hjälp av deras koordinater. Sökningen prioriterar då noder där avståndet hittills plus fågelvägen till målet är kortast.

Det är Dijkstras algoritm där prioriteten är `distance` plus heuristiken. Varianten kallas **A\*** (A-stjärna). För att pseudokoden ska fungera måste varje vertex också ha koordinaterna `x` och `y`.[^astar]

```text
shortestPath(start, end)
    sätt distance till oändligheten för alla noder
    start.distance = 0
    priorityQueue.add(start, prioritet = heuristic(start, end))
    så länge priorityQueue inte är tom
        from = priorityQueue.poll()
        om from == end
            returnera
        om from är besökt
            fortsätt med nästa varv
        markera from som besökt
        för varje granne to till from
            om to inte är besökt
                distance = from.distance + vikt(from, to)
                om distance < to.distance
                    to.distance = distance
                    to.previous = from
                    priorityQueue.add(to, prioritet = distance + heuristic(to, end))

heuristic(node, end)
    returnera √((node.x − end.x)² + (node.y − end.y)²)
```

## Uppgifter

Du behöver antagligen diskutera dina tankar och idéer med läraren under arbetet. Uppgifterna motsvarar universitetsnivå. De förbereder dig för högre studier i datavetenskap och tränar tankestrategier som är användbara i tävlingsprogrammering.

### Uppgift 1

Skriv klasserna `Vertex` och `Edge`.

### Uppgift 2

Skriv klassen `Graph` och testkör den med `GraphTest`.

### Uppgift 3

Skriv metoden `shortestPath(T from)` i klassen `Graph` med Dijkstras algoritm. Metoden ska returnera en `Map<T, VertexDistance<T>>`, där klassen `VertexDistance` har metoderna `getDistance()` och `getPrevious()`. Testa metoden med `GraphTest`.

### Uppgift 4

Uppgiften visar hur navigeringsprogram hittar den bästa vägen till ett mål.

Skriv metoden `shortestPath(T from, T to)`, som hittar kortaste vägen mellan två vertex med A\*-sökning. A\* bygger på Dijkstras algoritm med en heuristik.

Testa med exemplet nedan och ta reda på hur man kör från A till K.[^karta]

<table>
<tr>
<td valign="top">

| Nod | Koordinat |
| :-: | --- |
| A | (5, 10) |
| B | (3, 11) |
| C | (1, 9) |
| D | (8, 11) |
| E | (5, 5) |
| F | (10, 1) |
| G | (3, 4) |
| H | (9, 4) |
| I | (3, 7) |
| J | (9, 8) |
| K | (6, 3) |
| L | (7, 6) |

</td>
<td valign="top">

| Båge | Mellan | Längd |
| :-: | :-: | :-: |
| a | K–H | 5 |
| b | B–L | 7 |
| c | B–A | 3 |
| d | A–D | 4 |
| e | B–D | 5 |
| f | C–B | 2 |
| g | C–I | 3 |
| h | A–J | 6 |
| i | J–H | 5 |
| j | H–F | 4 |
| k | K–F | 5 |
| l | G–K | 4 |
| m | I–G | 3 |
| n | I–E | 2 |
| o | E–L | 1 |
| p | L–J | 3 |

</td>
</tr>
</table>

Koordinatsystemet visar noderna A till L på sina koordinater och de oriktade bågarna a till p mellan dem.

```mermaid
---
config:
  themeCSS: ".edge-pattern-dotted { stroke: #bdbdbd !important; stroke-opacity: 0.75; stroke-dasharray: 4 16; }"
---
block-beta
    columns 14
    space yTopp["y"] space:12
    y11["11"] space:3 B(("B")) space:4 D(("D")) space:4
    y10["10"] space:5 A(("A")) space:7
    y9["9"] space C(("C")) space:11
    y8["8"] space:9 J(("J")) space:3
    y7["7"] space:3 I(("I")) space:9
    y6["6"] space:7 L(("L")) space:5
    y5["5"] space:5 E(("E")) space:7
    y4["4"] space:3 G(("G")) space:5 H(("H")) space:3
    y3["3"] space:6 K(("K")) space:6
    y2["2"] space:13
    y1["1"] space:10 F(("F")) space:2
    space origo["0"] space:11 xSlut["x"]
    space:2 x1["1"] x2["2"] x3["3"] x4["4"] x5["5"] x6["6"] x7["7"] x8["8"] x9["9"] x10["10"] x11["11"] space
    origo --> yTopp
    origo --> xSlut
    x5 -.- A
    y10 -.- A
    x3 -.- B
    y11 -.- B
    x1 -.- C
    y9 -.- C
    x8 -.- D
    y11 -.- D
    x5 -.- E
    y5 -.- E
    x10 -.- F
    y1 -.- F
    x3 -.- G
    y4 -.- G
    x9 -.- H
    y4 -.- H
    x3 -.- I
    y7 -.- I
    x9 -.- J
    y8 -.- J
    x6 -.- K
    y3 -.- K
    x7 -.- L
    y6 -.- L
    K -- "a" --- H
    B -- "b" --- L
    B -- "c" --- A
    A -- "d" --- D
    B -- "e" --- D
    C -- "f" --- B
    C -- "g" --- I
    A -- "h" --- J
    J -- "i" --- H
    H -- "j" --- F
    K -- "k" --- F
    G -- "l" --- K
    I -- "m" --- G
    I -- "n" --- E
    E -- "o" --- L
    L -- "p" --- J
    classDef nod fill:#c32c35,stroke:#ff7575,color:#fff
    class A,B,C,D,E,F,G,H,I,J,K,L nod
    classDef axel fill:none,stroke:none
    class yTopp,origo,xSlut,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11 axel
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Filmer

- 🎞️⭐ [Grafteori i praktiken](https://www.youtube.com/playlist?list=PLJV19S69MnZpT-6jzNDU7Je3qom7LQm2u) är en spellista med filmer om länkade listor och grafteori.

[^dijkstra]: Pseudokoden är en vanlig variant som lägger till noden i kön igen när ett kortare avstånd hittas och hoppar över noder som redan är besökta. Se 📖 [Javas dokumentation av `PriorityQueue`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html) och 🌐 [Dijkstra, ”A note on two problems in connexion with graphs” (1959)](https://doi.org/10.1007/BF01386390).

[^astar]: Heuristiken ska bara påverka prioriteten i kön. Läggs den till själva avståndet summeras uppskattningarna för varje steg och avståndet blir fel. Se 🌐 [Hart, Nilsson och Raphael, ”A Formal Basis for the Heuristic Determination of Minimum Cost Paths” (1968)](https://doi.org/10.1109/TSSC.1968.300136).

[^karta]: A\* hittar garanterat kortaste vägen bara om heuristiken aldrig överskattar den verkliga sträckan. Bågarna f, n och o är kortare än fågelvägen mellan sina noder, så fågelvägen kan överskatta. I just det här exemplet hittar A\* ändå samma väg som Dijkstras algoritm.
