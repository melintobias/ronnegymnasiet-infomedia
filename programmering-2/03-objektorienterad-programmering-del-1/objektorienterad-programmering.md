**Börja med att repetera grundläggande OOP från programmering 1.\
[<u>https://docs.google.com/document/d/12Vjq4qFyjm6mwVlU7xAm53C6OXC8CXzWQv_mw7uUP6M/edit?usp=sharing</u>](https://docs.google.com/document/d/12Vjq4qFyjm6mwVlU7xAm53C6OXC8CXzWQv_mw7uUP6M/edit?usp=sharing)**

# 1 Repetition av grundläggande OOP 

Detta avsnitt är en snabbrepetition av OOP från programmering 1. För att snabbt komma in i och förstå OOP kommer vi studera ett antal programmeringsexempel för att repetera. Alla import satser är bortplockade p.g. a. platsbrist

## 1.1 Klasser och metoden main

Alla Javaprogram består av minst en klass.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Hello {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] arg) {</p>
<p>System.<em>out</em>.println("Hello World");</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här heter klassen Hello och Java-filen döptes även till detta namn. I ett projekt måste det finnas en klass som Java startar med. Den och endast den klassen skall även innehålla en *main* metod,

|                                                     |
|-----------------------------------------------------|
| **public** **static** **void** main(String\[\] arg) |

*\*
som JVM anropar när programmet startar. Det är därför vi skrivit all vår programkod i denna metod. Metoden tillhör klassen Hello, vilket fler metoder och variabler kan göra.

En klass är passiv på samma sätt som en *int* fram tills en deklaration och tilldelning. Med andra ord kan man inte använda klasser i programmering. Undantaget är de metoder i en klass som är deklarerade som ***static***. Tur är väl detta, annars hade vi inte kunnat skapa ett enda program fram tills nu.

|  |
|:---|
| Alla metoder som är typdeklarerade som **static** kan *anropas* i en klass. |

Dessa kallas även för *statiska medlems-metoder* eller *klassmedlemmar*.

Exempel på statisk medlems-metod som vi redan använt är *parseDouble* i klassen *Double*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>String talStrang = "12.34";</p>
<p><strong>double</strong> talDouble = Double.<em>parseDouble</em>(talStrang);</p></td>
</tr>
</tbody>
</table>

***Double*** är en klass och till den hör metoden *parseDouble*, vilken är deklarerad som *static*.

## 1.2 Skapa egna klasser

|  |
|----|
| Före varje deklaration, <u>utanför main</u>, kommer jag använda ett av nyckelorden **private** eller **public**. Detta har med synlighet att göra. Det som deklarerats som public kan instanser av klassen (objekt) anropa. Om man deklarera en variabel eller metod som private kan den bara hanteras internt i instansen, den svarta låda. |

### 1.2.1 En enkel klass

Första klassen kommer innehålla en metod och två variabler. Dessa variabler kallas **instansvariabler**, **attribut** eller **medlemsvariabler**. Kärt barn …

Vår klass skall beskriva en person med två egenskaper, namn och ålder.

**Klassen Person.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> Person {</p>
<p><strong>public</strong> String name;</p>
<p><strong>public</strong> <strong>int</strong> age;</p>
<p>/** Konstruktor */</p>
<p><strong>public</strong> Person(String name, <strong>int</strong> age){</p>
<p><strong>this</strong>.name = name;</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> printInfo(){</p>
<p>System.<em><strong>out</strong></em>.println("Namn: " + name);</p>
<p>System.<em><strong>out</strong></em>.println("Ålder: " + age);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Lägg märket till nyckelordet ***this***. Det används för att skilja på instansvariablerna och parametrarna som konstruktorn tar emot. Dessa har samma namn och måste skiljas åt.

|                                                                          |
|--------------------------------------------------------------------------|
| Nyckelordet ***this*** refererar till den aktuell instansen av en klass. |

Vi skapar ytterligare en klass för att testa klassen *Person*. Vi skapar två personer och anger namn och ålder. Därefter anropar vi metoden *printInfo()* för bägge objekten (instanserna).

**Klassen PeronTest.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> PersonTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>/* Skapar en instanser av klassen Person med referensen person1</p>
<p>och person2 till objekten */</p>
<p>Person person1 = <strong>new</strong> Person("Henrik Bygren", 52);</p>
<p>Person person2 = <strong>new</strong> Person("Ewa Larsson", 32);</p>
<p>person1.printInfo();</p>
<p>person2.printInfo();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

På raderna

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Person person1 = <strong>new</strong> Person("Henrik Bygren", 52);</p>
<p>Person person2 = <strong>new</strong> Person("Ewa Larsson", 32);</p></td>
</tr>
</tbody>
</table>

skapas två objekt i minnet där *person1* och *person2* är **referenser** till dessa. Även om instansvariablerna har samma namn i bägge objekten så är det olika variabler med olika innehåll, se figuren.

![](../.img/03-objektorienterad-programmering-del-1/objektorienterad-programmering-1.png)

Alla klasser har en konstruktor. Om ingen skapas så skapar Java själv en konstruktor som är helt tom.

|                                                                       |
|-----------------------------------------------------------------------|
| Konstruktorn är en metod som anropas då en instans av klassen skapas. |

En konstruktor döps till samma namn som klassen och har ingen returtyp, inte ens void.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> Person(String name, <strong>int</strong> age){</p>
<p><strong>this</strong>.name = name;</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 1.3 Åtkomstmetoder, set- och get-metoder

Vi kan betrakta ett objekt som en svart låda. Att tillåta någon utanför den svarta lådan få tillgång till instansvariabler är en säkerhetsrisk. Därför brukar man skydda alla instansvariabler med nyckelordet **private**.

|  |
|----|
| Vill man ge åtkomst till privata instansvariabler, får man skapa metoder för detta. Dessa metoder kallas **åtkomstmetoder**. |

#### Exempel

Vi skall nu säkra våra instansvariabler i klassen Person med nyckelordet ***private***. Samtidigt skapar vi åtkomstmetoder, dock endast för *age*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> Person {</p>
<p><strong>private</strong> String name;</p>
<p><strong>private</strong> <strong>int</strong> age;</p>
<p>/** Konstruktor */</p>
<p><strong>public</strong> Person(String name, <strong>int</strong> age){</p>
<p><strong>this</strong>.name = name;</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p>/** Åtkomstmetod, set-metod */</p>
<p><strong>public</strong> <strong>void</strong> setAge(<strong>int</strong> age){</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p>/** Åtkomstmetod, get-metod */</p>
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

Det går inte längre att skriva

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>person1.age = 52;</p>
<p>System.<em><strong>out</strong></em>.println(person1.age);</p></td>
</tr>
</tbody>
</table>

om åldern skall ändras eftersom *age* är skyddade med **private**. I stället får vi skriva på följande sätt för att uppnå önskat resultat.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>person1.setAge(33);</p>
<p>System.<em><strong>out</strong></em>.println(person1.getAge());</p></td>
</tr>
</tbody>
</table>

Gör egna tester med klassen PersonTest.

## 1.4 Varför kan vi starta ett program från en klass?

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Ett körbart program i java har en klass med metoden <strong>public static void main(String[] args)</strong>. Eftersom metoden är deklarerad static behövs inte en instans av klassen skapas för att nå mainmetoden.</p>
<p>När JVM startar en klass letar den efter main-metoden och kör den.</p></td>
</tr>
</tbody>
</table>

Våra program har fungerat p.g.a. main-metoden och att alla egna metoder är deklarerade med static.

För att skapa ett objekt och arbeta mer objektorienterat går det att skapa en instans av klassen i *main* och lägga övrig kod i konstruktorn. Metoderna behöver då inte deklareras med *static*.

#### Exempel 

Här visas två varianter på en klass som kvadrerar heltal.

**Gamla varianten**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> SquareCalc {</p>
<p><strong>public</strong> <strong>static</strong> <strong>int</strong> square(<strong>int</strong> a) {</p>
<p><strong>return</strong> a*a;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong> x = 5;</p>
<p>System.<em><strong>out</strong></em>.println("Kvadraten på " + x + " = " + <em>square</em>(x));</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**Nya varianten**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> SquareCalc {</p>
<p><strong>public</strong> SquareCalc() {</p>
<p><strong>int</strong> x = 5;</p>
<p>System.<em><strong>out</strong></em>.println("Kvadraten på " + x + " = " + square(x));</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> square(<strong>int</strong> a) {</p>
<p><strong>return</strong> a*a;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>new</strong> SquareCalc();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I main-metoden skapar vi bara en instans av klassen utan någon referens till den. Ett objekt skapas och koden i konstruktorn körs. Vi slipper dessutom deklarera vår metod med static.

### 1.5 Synlighet 

Metoder och instansvariabler (fält) deklareras oftast med något av nyckelorden *public, private eller protected*. Dessa nyckelord talar om vem som har rättigheter till en metod eller variabel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong></p>
<p>Ger fullständiga rättigheter till medlemmen.</p>
<p><strong>private</strong></p>
<p>Dessa medlemmar kan endast anropas internt i objektet</p>
<p><strong>protected</strong></p>
<p>Ett mellanting mellan public och private. Används vid arv och tas upp senare.</p></td>
</tr>
</tbody>
</table>

# 2 Mer om OOP och grafik

Tänk på att de program vi gör kommer att utvecklas vidare i kommande delar. Det är därför viktigt att göra/följa alla exempel.

## 2.1 En enkel rektangelklass

Vi börjar med klassen *Rectangle* som skapas i en separat fil. Alla importerade bibliotek har jag valt att inte ta med av platsbrist.

Det är viktigt att du lagt till [<u>se.egy.graphics.v\*.jar</u>](https://data.egyweb.se/graphics/) till ditt projekt. Högerklicka på projektet och välj "build Path/Add External Archives". Leta nu rätt på filen ***se.egy.graphics.v\*.jar.***

I Java finns redan en inbyggd klass som heter *Rectangle*. Den kan med lite otur leda till krockar med “märkliga” fel.![info-803717_960_720.png](../.img/03-objektorienterad-programmering-del-1/objektorienterad-programmering-2.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Rectangle {</p>
<p><strong>private</strong> <strong>int</strong> width;</p>
<p><strong>private</strong> <strong>int</strong> height;</p>
<p><strong>private</strong> <strong>int</strong> xPos, yPos;</p>
<p><strong>private</strong> Color color;</p>
<p>/**</p>
<p><strong>*</strong> Konstruktor</p>
<p>*/</p>
<p><strong>public</strong> Rectangle(<strong>int</strong> w, <strong>int</strong> h, <strong>int</strong> x, <strong>int</strong> y, Color c){</p>
<p>width = w;</p>
<p>height = h;</p>
<p>xPos = x;</p>
<p>yPos = y;</p>
<p>color = c;</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getArea(){</p>
<p><strong>int</strong> area = width*height;</p>
<p><strong>return</strong> area;</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getOmk(){</p>
<p><strong>int</strong> omk = 2*width + 2*height;</p>
<p><strong>return</strong> omk;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Den andra filen som skall testa klassen, *RectangleTest.java*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> RectangleTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(<strong>String</strong>[] args) {</p>
<p>Rectangle rect = <strong>new</strong> Rectangle(100,300,50,70, Color.green);</p>
<p><strong>int</strong> area = rect.getArea();</p>
<p><strong>System</strong>.out.println("Arean är = " + area);</p>
<p><strong>System</strong>.out.println("Omkretsen är = " + rect.getOmk());</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 2.2 Gränssnitt, interface

Ett gränssnitt i java påminner om en klass. I ett gränssnitt anger man ett antal metoder. Dessa metoder måste sedan skapas i de klasser som implementerar gränssnittet.

Vi har använt gränsnittet ***KeyListener***. Om vi inte implementerar dess metoder *keyPressed*, *KeyReleased* och *keyTyped* får vi felmeddelanden. Nu är *KeyListener* ett speciellt gränssnitt då det styrs av JVM. Metoderna anropas per automatik då någon trycker på en tangent.

### 2.2.1 Skapa egna gränssnitt

Jag skapar ett gränssnitt och sedan en klass som implementerar detta. Detta för att förstå hur det fungerar. Dessa kod-rutor behöver ni inte testa.

Vi kommer senare implementera ett gränssnitt till vår rektangelklass.

#### Gränssnittet

För att skapa ett interface väljer man *File/New/Interface*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>interface</strong> CalculatorXY {</p>
<p><strong>public</strong> <strong>double</strong> calc();</p>
<p><strong>public</strong> <strong>double</strong> getX();</p>
<p><strong>public</strong> <strong>double</strong> getY();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Klass som implementerar gränssnittet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> AddXY <strong>implements</strong> CalculatorXY{</p>
<p><strong>private</strong> <strong>double</strong> x,y;</p>
<p><strong>public</strong> AddXY(<strong>double</strong> x, <strong>double</strong> y) {</p>
<p><strong>this</strong>.x = x;</p>
<p><strong>this</strong>.y = y;</p>
<p>}</p>
<p>// Nedanstående 3 metoder MÅSTE implementeras</p>
<p><strong>public</strong> <strong>double</strong> calc() {</p>
<p><strong>double</strong> sum = x + y;</p>
<p><strong>return</strong> sum;</p>
<p>}</p>
<p><strong>public</strong> <strong>double</strong> getX() {</p>
<p><strong>return</strong> x;</p>
<p>}</p>
<p><strong>public</strong> <strong>double</strong> getY() {</p>
<p><strong>return</strong> y;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I klassen *måste* nu de metoder som angavs i gränssnittet “kodas”. Självklart kan klassen ha andra metoder också.

### 2.2.2 Fördelen med att använda gränssnitt

***Vi kommer inte skap så många egna gränssnitt i kursen utan snarare använda färdiga.***

#### 2.2.2.1 Polymorfism 

En av fördelarna med gränssnitt är att de kan användas som inparameter till metoder. Detta innebär att alla instanser av klasser som implementerar ett visst gränssnitt kan också skickas till metoder som tar emot detta gränssnitt. Detta brukar kalla ***polymorfism***, olika klasser kan skickas till samma metod. Detta tack vare att de implementerar samma gränssnitt.

I spelbiblioteket ni importerat följer gränssnittet ***Drawable*** med.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>interface</strong> Drawable {</p>
<p>/**</p>
<p><strong>*</strong> Renderar figuren<strong>/</strong>bilden</p>
<p><strong>*</strong> <strong>@param</strong> g grafikobjekt som figuren skall renderas av.</p>
<p>*/</p>
<p><strong>public</strong> <strong>void</strong> draw(Graphics2D g);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Detta gör att alla klasser som implementerar ***Drawable*** **måste** implementera metoden ***draw***.

Om vi tittar på Klassen ***GameScreen*** och specifikt hur en av metoderna ***render*** är implementerad.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/**</p>
<p><strong>*</strong> Renderar en enskild Drawable.</p>
<p><strong>*</strong> Kan exempelvis vara en bild som lagrats i en {<strong>@</strong>link ImgContainer}.</p>
<p><strong>*</strong></p>
<p><strong>*</strong> <strong>@param</strong> drawable Bildbehållaren</p>
<p>*/</p>
<p><strong>public</strong> void render(Drawable drawable) {</p>
<p>beginRender();</p>
<p>drawable.draw(g);</p>
<p>show();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Lägg märke till att metoden tar emot ett objekt av typen ***Drawable***. Detta innebär att objektet garanterat har en metoden ***draw***. Man kan förenklat säga att det enda krav render-metoden har är att objektet man skickar till metoden har en draw-metod.

Här använder man objektet genom att anropas dess draw-metod.

Detta innebär att en klass som implementerar gränssnittet ***Drawable*** kan per automatik även renderas av ***GameScreen*** och då med metoden ***render***. Självklart ställer det vissa krav på hur vi kodar i metoden ***draw*** för att det skall fungera i praktiken.

## 2.3 Praktiskt exempel med gränssnitt

Här kommer vi fortsätta vårt exempel med rektangelklassen. Det är viktigt att du lagt till [<u>se.egy.graphics.v\*.jar</u>](https://data.egyweb.se/graphics/) till ditt projekt.

### 2.3.1 Klassen Rectangle

Vi börjar med att implementera gränssnittet ***Drawable***. Då kommer vi tvingas att skapa metoden ***draw*** och därmed kommer rektangeln kunna renderas av ***GameScreen***.

Metoden ***draw*** måste enligt gränssnittet ta emot ett objekt av klassen ***Graphics2D***. På dessa objekt kan man rendera grafik. I det här fallet kommer det *GameScreen* vi renderar på.

Ny kod är markerad med grön färg.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> Rectangle <strong>implements</strong> <strong>Drawable</strong> {</p>
<p><strong>private</strong> <strong>int</strong> width;</p>
<p><strong>private</strong> <strong>int</strong> height;</p>
<p><strong>private</strong> <strong>int</strong> xPos, yPos;</p>
<p><strong>private</strong> Color color;</p>
<p>/**</p>
<p><strong>*</strong> Konstruktor</p>
<p>*/</p>
<p><strong>public</strong> Rectangle(<strong>int</strong> w, <strong>int</strong> h, <strong>int</strong> x, <strong>int</strong> y, Color c){</p>
<p>width = w;</p>
<p>height = h;</p>
<p>xPos = x;</p>
<p>yPos = y;</p>
<p>color = c;</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getArea(){</p>
<p><strong>int</strong> area = width*height;</p>
<p><strong>return</strong> area;</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getOmk(){</p>
<p><strong>int</strong> omk = 2*width + 2*height;</p>
<p><strong>return</strong> omk;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> draw(Graphics2D g) {</p>
<p>g.setColor(color);</p>
<p>g.fillRect(xPos, yPos, width, height);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Draw metodens kod är tydlig och kommenteras inte.

### 2.3.2 Klassen RectangleTest

Vi kommer skapa en instans av klassen ***GameScreen*** för att sedan rendera vår rektangel på den.

Det behövs endast **två** rader för att åstadkomma detta. Dock måste naturligtvis koden ligga på rätt ställe.

Skapa en instans av GameScreen.

|                                                                        |
|------------------------------------------------------------------------|
| GameScreen gs = **new** GameScreen("Rektanglar", 800, 600, **false**); |

Rendera rektangeln.

|                  |
|------------------|
| gs.render(rect); |

### 2.3.3 Lagra instanser i en array

För att skapa ett fält med objekt får man dela upp detta på flera rader kod. Först skapar man ett tomt fält . I detta fall så skapas ett fält med plats för 4 *Rectangle*-objekt.

|                                                  |
|--------------------------------------------------|
| Rectangle\[\] recArray = **new** Rectangle\[4\]; |

Därefter skall vi skapa objekt och lägga in i fältet. Jag visa endast två. Ni får själva skap de två andra.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>recArray[0] = <strong>new</strong> Rectangle(200, 100,100 ,200, Color.<em>green</em>);</p>
<p>recArray[1] = <strong>new</strong> Rectangle(200, 100,500 ,400, Color.<em>red</em>);</p></td>
</tr>
</tbody>
</table>

***GameScreen*** renderar alltid om hela-skärmen vid anrop av render-metoden. Nu kan render även ta emot en array av objekt som skall renderas. Detta är egentligen en annan metod med samma namn. Mer om hur det fungerar tar vi upp senare i kursen.

|                      |
|----------------------|
| gs.render(recArray); |

# 3 Klasser som inte kan instansieras 

Ibland vill man skapa klasser med ett antal bra-att-ha metoder inom ett område, som Java’s egna Math-klass. För att göra detta vill man förhindra att objekt av klassen kan skapas samt att andra klasser kan ärva från klassen.

Detta gör vi genom att skapa en tom **konstruktor** som är deklarerad med ***private**.* Då kan inga instanser av klassen skapas. För att förhindra att man kan ärva från klassen använder man nyckelordet ***final*** vid klass-deklarationen. Ordet ***final*** betyder oföränderlig.

Alla metoder som skall vara synliga måste nu deklareras med ***static***.

## 3.1 Exempel med en fysik-klass

Här beskrivs även JavaDoc-standarden när man skriver kommentarer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>/**</p>
<p>* Klassen består av ett antal hjälpmetoder för att förenkla</p>
<p>* fysikaliska beräkningar.</p>
<p>*</p>
<p>* <strong>@author</strong> Henrik Bygren</p>
<p>* <strong>@version</strong> 1.0</p>
<p>* <strong>@since</strong> 2017-02-14</p>
<p>*/</p>
<p><strong>public</strong> <strong>final</strong> <strong>class</strong> Physics {</p>
<p><strong>private</strong> Physics(){}</p>
<p>/**</p>
<p>* Beräknar sträckan vid konstant hastighet</p>
<p>*</p>
<p>* <strong>@param</strong> velocity Hastigheten</p>
<p>* <strong>@param</strong> time Färdtiden</p>
<p>* <strong>@return</strong> Sträckan</p>
<p>*/</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> distance(<strong>double</strong> velocity, <strong>double</strong> time){</p>
<p><strong>return</strong> velocity*time;</p>
<p>}</p>
<p>/**</p>
<p>* Beräknar medelhastigheten.</p>
<p>*</p>
<p>* <strong>@param</strong> distance Sträcka som tillryggalagts</p>
<p>* <strong>@param</strong> time Tiden för färden</p>
<p>* <strong>@return</strong> Medelhastigheten</p>
<p>*/</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> velocity(<strong>double</strong> distance, <strong>double</strong> time){</p>
<p><strong>return</strong> distance/time;</p>
<p>}</p>
<p>/**</p>
<p>* Beräknar tiden vid rörelse med konstant hastighet</p>
<p>*</p>
<p>* <strong>@param</strong> distance Sträckan</p>
<p>* <strong>@param</strong> velocity Medelhastigheten</p>
<p>* <strong>@return</strong> tiden som färden tagit</p>
<p>*/</p>
<p><strong>public</strong> <strong>static</strong> <strong>double</strong> time(<strong>double</strong> distance, <strong>double</strong> velocity){</p>
<p><strong>return</strong> distance/velocity;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>
