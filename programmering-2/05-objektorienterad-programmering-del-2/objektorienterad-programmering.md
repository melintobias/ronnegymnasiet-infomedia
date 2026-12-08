# 1 Arv

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>Börja med att kopiera projektet där du skapade och renderade rektanglar och cirklar. Vi kommer att arbeta vidare med dessa klasser.</em><img src="../.img/05-objektorienterad-programmering-del-2/objektorienterad-programmering-1.png" /></p>
<p><em>Se till att även importer det senaste grafikbiblioteket från <a href="https://data.egyweb.se/graphics/"><u>https://data.egyweb.se/graphics/</u></a>. I skrivande stund är det se.egy.graphics.v6.9.4.jar. Glöm inte att ta bort den gamla versionen. Hur du gör detta hittar du i första momentet om spelprogrammering.</em></p></td>
</tr>
</tbody>
</table>

Ett par fördelen med arv är

- Problem kan brytas ner i mindre delar

- Kod kan "återvinnas" genom att hitta gemensamma nämnare.

## 1.1 Arv vs Gränssnitt

Man kan tänka sig att arv i Java är en vidareutveckling av gränssnitt. Faktum är att gränssnitt i Java kom bl.a till därför att java endast kan ärva från en klass. I många andra språk är s.k. multipla arv tillåtna.

Med ***gränssnitt*** så "tvingar" man en klass att implementera vissa metoder med nyckelordet ***implements***.

***Arv*** låter en ny klass "bygga vidare" på en annan klass. Här används nyckelordet ***extends*** för att ange att man ärver från en annan klass. Nu följer samtliga metoder och instansvariabler som deklarerats i den klass man ärver ifrån.

## 1.2 Arv i praktiken

För att visa detta fortsätter vi med exemplet ***Rectangle*** som vi gjort i tidigare moment*.* Vi skall skapa en klass *Square* (kvadrat). Faktum är att en kvadraten **är** en typ av rektangel.

Vi skall nu skapa en klass *Square* som ärver från *Rectangle*. Detta görs med nyckelordet ***extends***. Allt som finns i *Rectangle* finns nu även i *Square*. Det enda man **inte** kommer åt i *Rectangle* är det som är deklarerat som private. Hade man istället valt ***protected*** hade även dessa blivit synliga i Square. ***Rectangle*** kallas för en ***superklass*** till ***Square**.*

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Square <strong>extends</strong> Rectangle{</p>
<p>/**</p>
<p>* Konstruktor till Square</p>
<p>*/</p>
<p><strong>public</strong> Square(<strong>int</strong> w,<strong>int</strong> x, <strong>int</strong> y, Color c){</p>
<p><strong>super</strong>(w,w,x,y,c); // Anropar Rectangle's konstruktor</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Förklaring till koden ovan

**super**(w,w,x,y,c);

Här anropas konstruktorn i klassen ***Rectangle***. Anledningen till att vi skickar med ***w*** som parameter 2 ggr är att Rectangle's konstruktor tar emot parametrar för bredd och höjd. Dessa är för en kvadrat lika stora, **w**. Resten sköter rectangles konstruktor. Här kan det vara läge att gå in och studera konstruktorn för Rectangle i Eclipse.

Nyckelordet ***super*** används när man hänvisar till klassen man ärver ifrån.

I ***Square*** är nu allt som finns i ***Rectangel*** tillgängligt som inte är deklarerat som ***private***.

### Implementera Square

|  |
|----|
| *Börja med att byta namn på RectangleTest till **ShapeTest** i ditt nya projekt som du kopierade.*![](../.img/05-objektorienterad-programmering-del-2/objektorienterad-programmering-1.png) |

Skapa klassen ***Square*** enligt koden i avsnittet ovan.

I ***ShapeTest*** skriver vi nu

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>GameScreen gs = <strong>new</strong> GameScreen("Rektanglar", 800, 600, <strong>false</strong>);</p>
<p>Square square = <strong>new</strong> Square(100,50,70, Color.<em><strong>green</strong></em>);</p>
<p><strong>int</strong> area = square.getArea();</p>
<p>System.<em><strong>out</strong></em>.println("AREAN = " + area);</p>
<p>gs.render(square);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Nu renderas vår instans av klassen Square med hjälp av klassen Rectangles draw-metod. Här visar jag även hur metoden *getArea()* anropas och skrivs ut i konsolen.

Det blir förhoppningsvis tydlig med detta exempel, att metoderna i *Rectangle* nu tillhör klassen *Square*.

Det går naturligtvis utmärkt att skapa nya metoder i klassen square om så önskas. Dessa blir dock inte tillgängliga i klassen Rectangle.

## 1.3 Några begrepp

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>this</strong> refererar till instansen av klassen.</p>
<p>Nyckelordet <strong>extends</strong> används i Java vid arv.</p>
<p>Nyckelordet <strong>implements</strong> används i Java när ett gränssnitt skall implementeras.</p>
<p><strong>super</strong> refererar till klassen vi ärvt från (rectangle i detta fall).</p>
<p><strong>Superklass</strong> är den klass man ärver ifrån (rectangle).<br />
<br />
<strong>Subklass</strong> är den klass som ärver (Square).<br />
<br />
Rectangle är square’s <strong>superklass</strong>.<br />
Square är en <strong>subklass</strong> till Rectangle.</p>
<p><strong>Överskuggning</strong> innebär att en metod i subklassen även återfinns i superklassen. Subklassens metod överskuggar då superklassens metod. Det är subklassens metod som kommer köras av de två metoderna som har samma metod-namn.</p></td>
</tr>
</tbody>
</table>

## 1.4 Synlighet med protected

I stället för att i *Square’s* konstruktor anropa *rectangles* konstruktor (super) skulle vi kunna försöka ändra värdena på instansvariablerna deklarerade i Rectangle, superklassen.

Det skulle kunnat se ut på följande sätt

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Square <strong>extends</strong> Rectangle{</p>
<p><strong>public</strong> Square(<strong>int</strong> w,<strong>int</strong> x, <strong>int</strong> y, Color c){</p>
<p>width = height = w;</p>
<p>yPos = y;</p>
<p>color = c;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Detta går inte p.g.a. två olika orsaker. Den ena orsaken tittar vipå i filmen. Det andra, viktigast i nuläget, är att instansvariablerna är deklarerade med ***private*** i klassen Rectangle. Även om dessa nu tillhör klassen square så kan vi inte ändra värdena. Om vi däremot ändrar synligheten till ***protected*** blir det möjligt. Fortfarande kan inga instanser av klassen komma åt instansvariablerna.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>protected</strong></p>
<p>Som private men blir även synlig i subklasser.</p></td>
</tr>
</tbody>
</table>

## 1.5 Exempel med klassen Person

Här tänkte jag visa arv och överskuggning.

Vi utgår från klassen ***Person*** som vi gjort i tidigare moment.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> Person {</p>
<p><strong>private</strong> String name;</p>
<p><strong>private</strong> <strong>int</strong> age;</p>
<p>/** <u>Konstruktor</u> */</p>
<p><strong>public</strong> Person(String name, <strong>int</strong> age){</p>
<p><strong>this</strong>.name = name;</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p>/** <u>Åtkomstmetod</u>, set-<u>metod</u> */</p>
<p><strong>public</strong> <strong>void</strong> setAge(<strong>int</strong> age){</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p>/** <u>Åtkomstmetod</u>, get-<u>metod</u> */</p>
<p><strong>public</strong> <strong>int</strong> getAge(){</p>
<p><strong>return</strong> <strong>this</strong>.age;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> printInfo(){</p>
<p>System.<em><strong>out</strong></em>.println("Namn: " + name);</p>
<p>System.<em><strong>out</strong></em>.println("Ålder: " + age);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Vi skall nu skapa klassen ***Employe*** som skall ärva klassen ***Person***. Det som skiljer klasserna åt är att ***Employe*** även kommer tilldelas en lön, ***salary***.

En anställd är en person, men en utvidgad variant som även har egenskapen "lön".

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class Employe extends Person {</strong></p>
<p><strong>private int salary;</strong></p>
<p><strong>public Employe(int salary, String name, int age) {</strong></p>
<p><strong>super(name, age);</strong></p>
<p><strong>this.salary = salary;</strong></p>
<p><strong>}</strong></p>
<p><strong>public void setSalary(int salary) {</strong></p>
<p><strong>if(salary &gt;= 0)</strong></p>
<p><strong>this.salary = salary;</strong></p>
<p><strong>}</strong></p>
<p><strong>public int getSalary() {</strong></p>
<p><strong>return salary;</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

***Employe*** utvidgar superklassen ***Person*** med instansvariabeln ***salary*** och två metoder, ***getSalary*** och ***setSalary***..

Klassen har tillgång till alla metoder och instansvariabler i ***Person***. Dock är det som deklarerats som ***private*** inte synligt, går ej att "förändra" direkt i klassen.

Metoden **printInfo** i klassen ***Person*** är inte tillräcklig i klassen ***Employe***. Detta eftersom lönen inte skrivs ut, endast namn och ålder. Vi kan lösa detta genoma att ***överskugga*** metoden i ***Employe***.

Nytt är markerat med grönt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class Employe extends Person {</strong></p>
<p><strong>private int salary;</strong></p>
<p><strong>public Employe(int salary, String name, int age) {</strong></p>
<p><strong>super(name, age);</strong></p>
<p><strong>this.salary = salary;</strong></p>
<p><strong>}</strong></p>
<p><strong>public void setSalary(int salary) {</strong></p>
<p><strong>if(salary &gt;= 0)</strong></p>
<p><strong>this.salary = salary;</strong></p>
<p><strong>}</strong></p>
<p><strong>public int getSalary() {</strong></p>
<p><strong>return salary;</strong></p>
<p><strong>}</strong></p>
<p><strong>public void printInfo(){</strong></p>
<p><strong>super.printInfo();</strong></p>
<p><strong>System.<em>out</em>.println("Lön: " + salary);</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

När en instans av klassen ***Employe*** anropar metoden ***printInfo*** så kommer metoden som implementerats i ***Employe*** att köras.

Lägg märke till att vi utnyttjar metoden i ***Person*** genom att skriva.

**super.printInfo();**

Vi använder nyckelordet ***super*** för att ange att det är metoden i superklassen, ***Person***, vi syftar på. Detta gör att vi sparar kod när vi utnyttjar de delar som redan är skrivna i Person-klassens ***printInfo***.

# 2 Polyformism, dynamisk bindning & abstrakta klasser

## 2.1 Begreppen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Polymorfism</strong> möjliggör att en användare som endast utnyttjar generella egenskaper av ett objekt inte behöver känna till exakt vilken typ objektet tillhör.</p>
<p>Vid <strong>dynamisk bindning</strong> bestäms vilken operation/metod som skall anropas vid exekveringen, d.v.s. den dynamiska typen på objektet är avgörande för valet.</p>
<p><strong>Abstrakta klasser</strong> är klasser som inte kan instansieras, vilket innebär att det inte går att skapa objekt av klassen. I stället får man skapa en klass som ärver den abstrakta, och på så sätt skapa objekt</p></td>
</tr>
</tbody>
</table>

## 2.2 Praktisk tillämpning av begreppen

Jag tänkte förklara dessa begrepp med ett exempel som utgår från geometriska figurer, kvadrat, rektangel och nu även cirkel.

**Syftet** är att vi skall lägga upp ett antal geometriska figurer i en gemensam array för att sedan rendera samtliga figurer. Problemet är att ett fält endast kan innehålla en bestämd typ av objekt. Vi kan med andra ord inte blanda cirklar och rektanglar.

Vi kommer därför utnyttja **polymorfism** som säger att vi inte behöver känna till exakt vilken klass objektet tillhör, se faktarutan ovan. Detta fungerar om alla klasser ärver från samma **superklass** (eller implementerar samma gränssnitt). Denna superklass måste innehålla metoder som skall vara gemensam för alla klasser. I vårt fall ***draw***, ***getArea och getOmk***. Detta förklaras i faktarutan med

”***Polymorfism** möjliggör att en användare som endast utnyttjar generella egenskaper av ett objekt…*”.

Vår **superklass** kommer heta ***Shape*** och skall vara ***abstrakt***. Enligt faktarutan kan man inte skapa några objekt av en abstrakt klass. Varför skall man skapa en klass som inte kan användas? Den kan användas om *Circle* och *Rectangle* ärver den. *Shape* skall användas som det gemensamma som gör det möjligt att lägga upp olika typer av objekt i samma array.

***Shape*** kommer även ha metoder som deklareras som ***abstract***. Dessa metoder kommer ha ett namn men ingen kod. Detta tvingar klassen som ärver att skapa den metoden själv med samma namn.

När vi skapar klassen ***Shape*** skall vi skriva den kod som är gemensam för alla figurer. Detta är

- x och y position på skärmen, variablerna **xPos** och **yPos**

- Färg, variabeln **color**

- Metoderna ***draw***, ***getArea*** och ***getOmk***

### 2.2.1 Den abstrakt superklassen Shape

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>abstract</strong> <strong>class</strong> Shape <strong>implements</strong> Drawable{</p>
<p><strong>protected</strong> <strong>int</strong> xPos, yPos;</p>
<p><strong>protected</strong> Color color;</p>
<p>/**</p>
<p>* Konstruktor, kan inte användas för att skapa ett Shapeobjekt.</p>
<p>* Kan däremot anropas med super från klasser som ärver.</p>
<p>*/</p>
<p><strong>public</strong> Shape(<strong>int</strong> xPos, <strong>int</strong> yPos, Color color){</p>
<p><strong>this</strong>.xPos = xPos;</p>
<p><strong>this</strong>.yPos = yPos;</p>
<p><strong>this</strong>.color = color;</p>
<p>}</p>
<p><strong>public</strong> <strong>abstract</strong> <strong>void</strong> draw(Graphics2D g);</p>
<p><strong>public</strong> <strong>abstract</strong> <strong>int</strong> getArea();</p>
<p><strong>public</strong> <strong>abstract</strong> <strong>int</strong> getOmk();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### \
Förklaring till koden i Shape

|                                   |
|:----------------------------------|
| **protected** **int** xPos, yPos; |

Jag har bytt från *private* till *protected* för att mina instansvariabler skall kunna användas i klasser som ärver. *Circle* och de andra figurerna måste kunna nå dessa värden när figuren skall ritas ut. Att använda *public* hade fungerat, men bör undvikas av säkerhetsskäl. Inga andra klasser eller objekt skall ha åtkomst till dessa variabler.

|                       |
|-----------------------|
| **this**.xPos = xPos; |

Detta är vanligt i oop att man har samma namn på inparametrar och instansvariabler i klassen. För att skilja dem åt används nyckelordet ***this***.

Det går inte att skapa en instans av klassen Shape eftersom den är abstrakt.

|                                                         |
|---------------------------------------------------------|
| ~~Shape shape = **new** shape(400, 300, Color.*red*);~~ |

###

### Subklassen Circle

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Circle <strong>extends</strong> Shape {</p>
<p><strong>private</strong> <strong>int</strong> diameter;</p>
<p>/** Konstruktor */</p>
<p><strong>public</strong> Circle(<strong>int</strong> diameter, <strong>int</strong> xPos, <strong>int</strong> yPos, Color color) {</p>
<p><strong>super</strong>(xPos, yPos, color); // anropar Shapes konstruktor</p>
<p><strong>this</strong>.diameter = diameter;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> draw(Graphics2D g) {</p>
<p>g.setColor(color);</p>
<p>g.fillOval(xPos, yPos, diameter, diameter);</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getArea() {</p>
<p><strong>int</strong> area = (<strong>int</strong>) (Math.<em>PI</em>*(diameter/2)*(diameter/2));</p>
<p><strong>return</strong> area;</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getOmk() {</p>
<p><strong>int</strong> omk = (<strong>int</strong>) (Math.<em>PI</em>*diameter);</p>
<p><strong>return</strong> omk;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Förklaring till koden i Shape

|                                               |
|-----------------------------------------------|
| **public** **class** Circle **extends** Shape |

Här ärver klassen Circle från Shape. Nu finns allt i Shape även i Circle. Vi måste dock skapa metoderna drawOnSurface och getArea eftersom dessa är deklarerade som ***abstract*** i Shape-klassen.

|                               |
|-------------------------------|
| **private** **int** diameter; |

Det är vanligt att man bygger på med egenskaper som särskiljer klassen från övriga klasser vid arv. Instansvariabeln diameter är ett exempel på detta.

|                               |
|-------------------------------|
| **super**(xPos, yPos, color); |

Här skickar vi vidare *xPos*, *yPos*, och *color* till Shape’s konstruktor. Detta för att där finns redan kod som tar hand om dessa parametrar.

|                               |
|-------------------------------|
| **this**.diameter = diameter; |

Eftersom Circle har ytterligare en egenskap som beskriver storleken, diameter, så måste den “sparas” i instansensvariablen **this**.diameter. Nyckelordet **this** skiljer på instansvariabeln från parametern med samma namn.

### Subklassen Rectangle

Gör om din befintliga klass!

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Rectangle <strong>extends</strong> Shape{</p>
<p><strong>private</strong> <strong>int</strong> width;</p>
<p><strong>private</strong> <strong>int</strong> height;</p>
<p><strong>public</strong> Rectangle(<strong>int</strong> width, <strong>int</strong> height, <strong>int</strong> xPos, <strong>int</strong> yPos, Color color) {</p>
<p><strong>super</strong>(xPos, yPos, color);</p>
<p><strong>this</strong>.width = width;</p>
<p><strong>this</strong>.height = height;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> draw(Graphics2D g) {</p>
<p>g.setColor(color);</p>
<p>g.fillRect(xPos, yPos, width, height);</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getArea() {</p>
<p><strong>int</strong> area = width*height;</p>
<p><strong>return</strong> area;</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getOmk() {</p>
<p><strong>int</strong> omk = 2*(width+height);</p>
<p><strong>return</strong> omk;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Sub-klassen Square

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> Square <strong>extends</strong> Rectangle{</p>
<p><strong>public</strong> Square(<strong>int</strong> width, <strong>int</strong> xPos, <strong>int</strong> yPos, Color color) {</p>
<p><strong>super</strong>(width, width, xPos, yPos, color);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Förklaring till koden i Square

Klassen Square ärver från Rectangle som i sin tur ärver från Shape.

|                            |
|:---------------------------|
| Square → Rectangle → Shape |

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> Square(<strong>int</strong> width, <strong>int</strong> xPos, <strong>int</strong> yPos, Color color) {</p>
<p><strong>super</strong>(width, width, xPos, yPos, color);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Konstruktorn i *Square* anropar konstruktorn i *Rectangle*. *Rektangle’s* konstruktor anropar i sin tur *Shape’s* konstruktor (se 4.2.5).

### ShapeTest, Polymorfism och Dynamisk bindning

Här visas hur polymorfism och dynamiskbindning fungerar i praktiken.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> ShapeTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>GameScreen gs = <strong>new</strong> GameScreen("Rektanglar", 800, 600, <strong>false</strong>);</p>
<p>Shape[] shapeArray = <strong>new</strong> Shape[5];</p>
<p>// POLYMORFISM, olika klasser kan läggas till i samma array</p>
<p>shapeArray[0] = <strong>new</strong> Rectangle(30, 50, 10, 10, Color.<em><strong>black</strong></em>);</p>
<p>shapeArray[1] = <strong>new</strong> Square(60, 80, 10, Color. <em><strong>green</strong></em>);</p>
<p>shapeArray[2] = <strong>new</strong> Circle(100, 100, 100, Color.<em><strong>yellow</strong></em>);</p>
<p>shapeArray[3] = <strong>new</strong> Rectangle(60, 150, 300, 10, Color.<em><strong>red</strong></em>);</p>
<p>shapeArray[4] = <strong>new</strong> Circle(50, 300, 300, Color.<em><strong>blue</strong></em>);</p>
<p>// Skriver ut i konsolen</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; shapeArray.length; i++){</p>
<p>// DYNAMISK BINDNING, de olika objekten utför metoden</p>
<p>// getArea, getOmk olika beroende på vilken klass den tillhör.</p>
<p><strong>int</strong> area = shapeArray[i].getArea();</p>
<p><strong>int</strong> omk = shapeArray[i].getOmk();</p>
<p>System.<em><strong>out</strong></em>.println("Arean = " + area);</p>
<p>System.<em><strong>out</strong></em>.println("Omkretsen = " + omk);</p>
<p>}</p>
<p>// Renderar i gameScreen. Detta fungerar tack vare att Shape</p>
<p>// implementerar Drawable</p>
<p>gs.render(shapeArray);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Förklaring till koden i ShapeTest

#### Polymorfism

|                                            |
|:-------------------------------------------|
| Shape\[\] shapeArray = **new** Shape\[5\]; |

Här skapas en array till klassen Shape. Nu går det inte att skapa Shape-objekt, men det är tillåtet att lägga till objekt av klasser som ärver från Shape. Detta innebär att shapeArray inte behöver känna till vilken klass objektet tillhör, så länge klassen ärver från Shape. Detta kallas ***Polymorfism***.

#### Dynamisk Bindning

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; shapeArray.length; i++){</p>
<p><strong>int</strong> area = shapeArray[i].getArea();</p>
<p><strong>int</strong> omk = shapeArray[i].getOmk();</p>
<p>System.<em><strong>out</strong></em>.println("Arean = " + area);</p>
<p>System.<em><strong>out</strong></em>.println("Omkretsen = " + omk);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här kommer den **Dynamiska bindningen**. Eftersom *shapeArray* inte kan veta före programkörningen vilka klasser den kommer innehålla så kan den inte veta vilken ***getArea** eller **getOmk*** den skall anropa, metoderna beräknar area och omkrets olika beroende vilken klass den tillhör. Detta sker när programmet körs (dynamiskt). Det går bara att anropa metoder med samma metod-namn som finns i klassen *Shape*.

När vi renderar med ***GameScreen-klassen*** bygger detta också på dynamisk bindning. Dock fungerar det p.g.a att ***Shape*** implementerar gränssnittet ***Drawable*** och då tvingas implementerar metoden ***draw***. Alla klasser som ärver från ***Shape*** implementerar indirekt gränssnittet ***Drawable***.

Dynamisk bindning fungerar här ungefär som **“plug-and-play”**. Om vi “slänger in” en rektangel så renderas en rektangel på skärmen och om vi “kör in” en cirkel så renderas en cirkel. Programmet vet bara att metoden ***draw(g)*** skall anropas, vilket gör att programmet fungerar oberoende av vilken figur vi använder.

# 3 Arv eller inkapsling

Det är viktigt att förstå arv, men det är inte alltid det bästa valet.

### Exempel

Många som skapar egna "spelfönster" för att rendera grafik ärver från klassen JFrame eller Canvas.

GameScreen **extends** JFrame

Om vi nu skapar en klass på detta viset så följer samtliga metoder i klassen ***JFrame*** med och blir synliga i ***GameScreen***. Detta ställer till problem då ett antal metoder inte kommer fungera ihop med GameScreen's tänkta funktionealitet. Användandet av dessa metoder kan då få GameScreen att sluta fungera.

Ett bättre sätt är då att **kapsla in** JFrame i GameScreen.

**public** **class** GameScreen {

**private** JFrame jf;

. . .

Nu kan äger GameScreen sin JFrame, och bara det metoder vi skapar där kan anropas. Det är på detta sätt mycket lättare att få kontroll över klassen.,
