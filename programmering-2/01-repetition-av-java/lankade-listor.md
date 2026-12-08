# Länkad lista

**Förkunskap**: [<u>Generiska klasser i Java</u>](https://docs.google.com/document/d/1m-YiVdhYvwC0E2B7PzFNFANHDM025EAjD3j8HP4QhTM/edit#bookmark=id.6wttmr1evxq6) ( även [<u>https://dev.java/learn/generics/intro</u>](https://dev.java/learn/generics/intro)/)

![](../.img/01-repetition-av-java/lankade-listor-1.png) [<u>Filmer som förklarar teorin i praktiken</u>](https://youtu.be/3eLnr1nusss?si=ydeqfy-BIqYcbj5y)

När man skapar en instans av en klass lagras adressen till objektet i en ***referensvariabel***.

|                                            |
|--------------------------------------------|
| AlienEntity **alien** = new AlienEntity(); |

Här lagras adressen (i minnet) till det skapade objektet i variabeln **alien**.

En länkad lista består av noder. Varje nod har en referens till ett objekt samt en referens (next) till nästa nod. Sista noden skall inte peka på något, ***null***.

**Nod**

![](../.img/01-repetition-av-java/lankade-listor-2.png)

**Länkad lista**

![](../.img/01-repetition-av-java/lankade-listor-3.png)

**Klassen *Nod* ser ut som nedan.**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Node&lt;T&gt; {</p>
<p><strong>public</strong> Node&lt;T&gt; next;</p>
<p><strong>private</strong> T element;</p>
<p><strong>public</strong> Node(T element) {</p>
<p><strong>this</strong>.element = element;</p>
<p>next = <strong>null</strong>;</p>
<p>}</p>
<p><strong>public</strong> T getElement(){</p>
<p><strong>return</strong> element;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Uppgift 

Skapa en klass LinkedList som kan hantera objekt likt klassen ArrayList. Alla metoder skall vara väldokumenterade enligt Javadoc standarden.

Utgå från koden ovan och nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> linkedList&lt;T&gt; {</p>
<p><strong>private</strong> Node&lt;T&gt; head;</p>
<p><strong>private</strong> Node&lt;T&gt; tail;</p>
<p><strong>private</strong> <strong>int</strong> size;</p>
<p><strong>public</strong> linkedList() {</p>
<p>head = tail = <strong>null</strong>;</p>
<p>size = 0;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> add(T element){</p>
<p>Node&lt;T&gt; node = <strong>new</strong> Node&lt;T&gt;(element);</p>
<p><strong>// Egen kod!</strong></p>
<p>size ++;</p>
<p>}</p>
<p><strong>public</strong> T get(<strong>int</strong> pos){</p>
<p>Node&lt;T&gt; temp = head;</p>
<p><strong>// Egen kod!</strong></p>
<p><strong>return</strong> (T)temp.getElement();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Följande metoder skall vara med för betyg C

|  |  |
|:---|:---|
| **Metod** | **Beskrivning** |
| add(T element) | Lägger till ett element sist i listan |
| get(int pos) | Hämtar elementet på position ***pos***. |
| getSize() | Returnerar antalet element i listan. |
| isEmpty() | Returnerar ***true*** om listan är tom. Annars ***false***. |
| clear() | Tömmer listan. |

Följande metoder skall även ingå för betyg B-A

|                          |                                                |
|--------------------------|------------------------------------------------|
| **Metod**                | **Beskrivning**                                |
| removeLast()             | Tar bort sista elementet i listan.             |
| addFirst(element)        | Lägger till ett element först i Listan         |
| removeFirst()            | Tar bort första elementet listan.              |
| remove(int pos)          | Tar bort elementet på position ***pos***. (A)  |
| insert(element, int pos) | Infogar ett element på position ***pos***. (A) |

**Uppgiften redovisas muntligt samt ev. i ett praktiskt test där klassen skall modifieras.**
