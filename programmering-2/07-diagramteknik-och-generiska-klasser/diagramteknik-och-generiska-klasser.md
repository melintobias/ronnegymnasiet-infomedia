# 1 Relationer mellan klasser och UML

I OOP talar man om att olika klasser/objekt har relationer (kopplingar) till varandra. Vi kommer att titta på 4 olika typer av relationer.

Relationer kan beskrivas med hjälp av diagram, uml.

## 1.1 UML, **U**nified **M**odeling **L**anguage

UML är en diagramteknik som bl.a. kan användas för att beskriva klasser och relationer mellan klasser. Vi har redan tidigare tittat på klassdiagram, som beskriver en klass detaljerat.

###  Klassdiagram

|  |
|----|
| Ett klassdiagram är en grafisk beskrivning av en klass med dess instansvariabler och metoder. |

![](../.img/07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser-1.png)

Nedan beskrivs klassen Account i exempel 4.4.2 i ett klassdiagram.

![](../.img/07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser-2.png)

Här är **+** = public och **-** = private

## 1.2 Arv, generalisering

Denna form av relation har vi redan berört i moment 2. Med hjälp av diagram (UML) kan ett arv beskrivas enligt bilden nedan.

![](../.img/07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser-3.png)

Det är viktigt att använda den öppna pilen ◁ och en heldragen linje mellan klasserna när man beskriver arv mellan två klasser.

Relationen arv brukar även benämnas med generalisering.

## 1.3 Har-koppling mellan objekt

Kopplingar (relationer) mellan objekt kan delas in i 3 olika kategorier beroende på hur stark kopplingen är.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>Association</strong></p>
<p>En koppling mellan två objekt. Objekten skapas oberoende av varandra. Objekten känner till varandra.</p>
<p><strong>Aggregat</strong></p>
<p>Mer specificerad form av association, man kan tänka sig att ett objekt har ett annat objekt men inte ensamrätt till detta. Är oftast en referens till objektet.</p>
<p><strong>Komposition</strong></p>
<p>Mer specificerad form av aggregat. Objektet består av ett annat objekt. Om objektet förstörs så förstörs även det objekt som man har koppling till.</p></td>
</tr>
</tbody>
</table>

### Association

Två objekt som samarbetar men lever sina egna liv. Ofta kan man se detta när en klass används som inparameter till en metod i en annan klass.

Vi kan se detta i vårt spel. Vår Entity-klass tar emot ett Graphics2D-objekt i draw-metoden. Bägge klasserna känner till varandra utan att direkt vara beroende av varandra.

Med uml kan relationen beskrivas med diagrammet nedan.

![](../.img/07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser-3.png)

**I GameScreen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> render(Drawable drawable) {</p>
<p>Graphics2D g = (Graphics2D)backBuffer.getDrawGraphics();</p>
<p>drawable.draw(g);</p>
<p>show();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**I Entity**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public void draw(Graphics2D g) {</strong></p>
<p><strong>g.drawImage(img, (int)x, (int)y, null);</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

### Aggregat

Här är kopplingen starkare! Man kan tänka sig att ett objekt **har tillgång** till ett annat objekt. Däremot kan objektet leva vidare om ägar-objektet förstörs. Det kan även tillhöra andra objekt.

I vårt spel kan man se denna koppling i våra aliensobjekt. Varje objekt äger en bild, om en aliens förstörs kommer bilden leva vidare. Annars hade alla våra aliens försvunnit på skärmen.

![](../.img/07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser-3.png)

I Klassen Entity.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public abstract class Entity {<br />
private Image image;</p>
<p><strong>. . .</strong></p></td>
</tr>
</tbody>
</table>

### Komposition

Här är kopplingen ännu starkare! Man tänka sig att ett objekt består av ett annat objekt, som att en bil består av en motor, utan motor ingen bil. Om bilen förstörs så förstörs även motorn. Det samma gäller vi komposition, om ägarobjektet förstörs så förstörs även det objekt den äger.

Exemel på detta är vår canvas i klassen GameMain. När en instans av klassen GameMain försvinner så försvinner även vår canvas.

![](../.img/07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser-3.png)

Lägg märke till att diamanten nu är fylld.

### Hitta olika samband i kod

#### Association

När en klass kommer som parameter till en metod så har vi ***Association***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> draw(Graphics2D g) {</p>
<p>g.drawImage(img, (<strong>int</strong>)xPos, (<strong>int</strong>)yPos, <strong>null</strong>);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Aggregat och komposition

I båda fallen är en klass deklarerad inuti en annan klass som ***Image*** och ***Canvas*** nedan.

**Aggregat**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public abstract class Entity {<br />
private Image image;</p>
<p><strong>. . .</strong></p></td>
</tr>
</tbody>
</table>

Eftersom bilden till klassen kommer via konstruktorn är detta ***Aggregat***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public Entity (Image image, double xPos, double yPos, int speed){<br />
this.image = image;</p>
<p>. . .</p></td>
</tr>
</tbody>
</table>

**Komposition**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class GameMain implements KeyListener{<br />
<strong>private</strong> GameScreen gameScreen;</p>
<p>public GameMain(){<br />
gameScreen = <strong>new</strong> GameScreen("Game", 800, 600, <strong>false</strong>);</p>
<p>. . .</p></td>
</tr>
</tbody>
</table>

Eftersom insatansen av klassen *GameScreen* skapas i klassen *GameMain* är detta ***komposition***.

## 1.4 Beroende\*

Association är en form av beroende. Beroende används vid kortlivade beroende till objekt. Ofta finner man dessa lokalt i metoder, där de har en kort livslängd. Exempelvis används instanser av klassen string ofta som kortlivade objekt. Klassen Entity använder i metoden draw objekt av klassen Graphics2D.

![](../.img/07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser-3.png)

## 1.5 Verktyg

För att skapa olika typer av diagram kan man använda olika modelleringsverktyg. Ett enkelt verktyg är [<u>draw.io</u>](http://draw.io) som man även kan skapa layouter med.

**Några vanliga modelleringsverktyg:**

- [<u>Draw.io</u>](http://draw.io)

- [<u>Lucidchart</u>](https://www.lucidchart.com)

- [<u>StarUML</u>](https://staruml.io/)

- [<u>Umbrello UML (KDE)</u>](https://apps.kde.org/umbrello/)

# 2 Generiska klasser

***ArrayList*** är ett exempel på en generisk klass. En generisk klass kan utföra operationer på olika klasser. Mellan \< och \> anger man vilken klass den generiska klassen skall arbeta med.

Nedan visar koden för en enkel generisk klass.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Car&lt;T&gt; {</p>
<p>private T owner;</p>
<p>private String reg;</p>
<p>public Car(T owner, String reg){</p>
<p>this.owner = owner;</p>
<p>this.reg = reg;</p>
<p>}</p>
<p>public T getOwner(){</p>
<p>return owner;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**Testklass**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class CarTest {</p>
<p>public static void main(String[] args){</p>
<p>Car&lt;String&gt; car = new Car&lt;&gt;("Lisa", "REG 123");</p>
<p>System.<em>out</em>.println(car.getOwner());</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här kan man tänka sig att **T**:et står för en valfri klass. I klassen kan du sedan i "tanken" byta ut T:et mot den klass du skriver mellan **\<** och **\>**.

Exempel på om vi skriver ***Car\<String\>***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Car&lt;<strong>String</strong>&gt; {</p>
<p>private <strong>String</strong> owner;</p>
<p>private String reg;</p>
<p>public Car(<strong>String</strong> owner, String reg){</p>
<p>this.owner = owner;</p>
<p>this.reg = reg;</p>
<p>}</p>
<p>public <strong>String</strong> getOwner(){</p>
<p>return owner;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Om vi skriver ***Car\<Person\>***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Car&lt;<strong>Person</strong>&gt; {</p>
<p>private <strong>Person</strong> owner;</p>
<p>private String reg;</p>
<p>public Car(<strong>Person</strong> owner, String reg){</p>
<p>this.owner = owner;</p>
<p>this.reg = reg;</p>
<p>}</p>
<p>public <strong>Person</strong> getOwner(){</p>
<p>return owner;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 3 Fördjupning

För er som vill djupdyka i oop, datastrukturer och generiska klasser, rekommenderar jag följande.

[<u>Länkadelistor, teori</u>](https://docs.google.com/document/d/1SuYvqO6-BOj1JJt25S6Z93kb4FxgQKzSLzuuH8DWkwI/edit)

[<u>Länkadelistor, film</u>](https://www.youtube.com/watch?v=3eLnr1nusss&feature=youtu.be&list=PLJV19S69MnZpT-6jzNDU7Je3qom7LQm2u)
