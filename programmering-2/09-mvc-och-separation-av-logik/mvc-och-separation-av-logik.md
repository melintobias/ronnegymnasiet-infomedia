# Viktigt

|  |
|:---|
| **För dig som har målet E-D i detta moment behöver endast göra kap 1 och 2.** |

# 1 MVC-Arkitekturen

**Model-View-Controller är en modell som används vid programvaruutveckling . Vid utveckling av stora program är det lämpligt att separera data (Model, Modell) och gränssnittet mot användaren (View,Vy) . Detta för att gränssnittet mot användaren skall kunna ändras och se olika ut för olika användare utan att exempelvis databasen struktur skall behöva ändras. MVC löser detta genom att introducera en mellanliggande komponent (Controller). Controllern sköter kommunikationen mellan Modellen och Vyn.**

I kursen webbserverprogrammering blir detta ett naturligt upplägg. Här skapar vi vår html fil med ett eventuellt formulär (View). Formuläret skickar datan till en php-fil (Controller) som bearbetar informationen och kontaktar databas (Model). Databasen skickar tillbaka eventuell data till php filen som bearbetar datan och presenterar den.

## 1.1 Model

Programmets bild av verkligheten. I Webbserverprogrammeringen är detta oftast databasen med dess tabeller. I vårt spel är det våra Entiteter som *AlienEntity*, *ShipEntity* och *MissileEntity*. Förändringar i dessa skall inte medföra att förändringar måste göras i de övriga delarna.

## 1.2 View

Gränssnittet mot användaren. I Webbserverprogrammeringen är detta html/css filer med formulär mm. I vårt spel är det vårt fönster (GameScreen). Gränssnittet behöver inte bara vara grafiskt. Vår tangentbordslyssnare i spelet räknas också som ett gränssnitt mot användaren.

I detta moment skall vi även prova på att skapa en egen vy och på så sätt slippa vara beroende av min färdiga klass GameScreen.

## 1.3 Controller

Controllern är programmets logik och sköter samspelet mellan modellen och vyn. I Webbserverprogrammeringen är det oftast php-kod som skickar kommandon och tar emot information från databasens tabeller.

![](../.img/09-mvc-och-separation-av-logik/mvc-och-separation-av-logik-1.png)

I nuläget ligger vår logik i GameMain.

## 1.4 Exempel från Webbserverprogrammering

I kursen Webbserverprogrammering blir detta ett naturligt upplägg. Här skapar vi vår html fil med ett eventuellt formulär (View). Formuläret skickar datan till en php-fil (Controller) som bearbetar informationen och kontaktar databas (Model). Databasen skickar tillbaka eventuell data till php filen som bearbetar datan och presenterar den.

## 1.5 Fördelarna med MVC

En stor fördel med MVC är att de olika delarna kan utvecklas och underhållas separat. Det är också enkelt att byta användargränssnitt utan det påverkar modellen.

Om vi vill ändra spelplanens storlek och utseende kommer det inte påverka vara Entity-klasser.

# 2 MVC i praktiken

Här utgår vi ifrån vårt spel. Spelet följer MVC-arkitekturen. Det vi saknar är att studera hur gränssnittet mot användaren, view, fungerar.

Vårt arbete kommer därför fokuseras på att skapa en egen "view".

![](../.img/09-mvc-och-separation-av-logik/mvc-och-separation-av-logik-2.png)

### Skapa projektet **🛠️**

1.  Skapa ett ny projekt genom att kopiera ert senaste spel-projekt.

## 2.1 Model

Detta är våra modellklasser

- Entity

- AlienEntity

- ShipEntity

- MissileEntity

och dessa ska vi inte ändra.

## 2.2 View

I **nuläget** använder ni ***GameScreen*** som er "view".

## 2.3 Controller **🛠️**

Klassen ***GameController*** tillhandahåller metoder som styr spelet. Förändringar i View och Model skall inte påverka vår Controller i någon större utsträckning.

Tänk på att er nuvarande GameMain-klass ***är*** en "controller", varför klassen endast behöver byta namn.

Byt namn på ***GameMain*** till ***GameController***. Använd ***Refractor***.

Gör följande förändringar i ***GameController***

- Skapa en instansvariabel ***gameScreen*** av klassen ***GameScreen***.

- Gör så att ***konstruktorn*** tar emot ett ***GameScreen*** objekt och tilldelar instansvariabel ***gameScreen*** detta. Du skall inte längre skapa en egen instans av GameScreen inne i GameController, ta bort detta. Se ***2.4 Game*** nedan, hur gameScreen används. Vi gör detta för att få svagare koppling mellan GameScreen och GameController

- Ta bort **main-metoden** i ***GameController*.**

- Byt namn på metoden ***gameLoop*** till ***run***. Konstruktorn skall **inte** anropa spelloopen, som nu heter ***run()***.

## 2.4 Game **🛠️**

Denna kod behöver inte kommenteras.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Game {<br />
<br />
public static void main(String[] args){</p>
<p>GameScreen gs = <strong>new</strong> GameScreen(<strong>"Game"</strong>, 800, 600, <strong>false</strong>);</p>
<p>GameController gc = <strong>new</strong> GameController(gs);</p>
<p>gc.run();<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

Testa att allt fungerar!

# 3 Skapa en egen GameScreen-klass **🛠️**

Börja med att skapa ett nytt projekt för detta.

Vi ska nu göra ett grafiskt gränssnitt, view, till vårt spel. Klassen kommer att vara en förenklad version av GameScreen-klassen men vi döper klassen till GameView för att skilja klasserna åt..

Börja med att skapa klassen **GameView.java** i det **nya** projektet.

## 3.1 Fönstret **🛠️**

Vi skall börja med att skapa ett fönster med en "Canvas" där vi kan rendera grafiken.

Till konstruktorn skall vi ta emot bredd , höjd och fönstrets titel.

I koden är det mesta förklarat med kommentarer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> java.awt.*;</p>
<p><strong>import</strong> java.awt.event.KeyListener;</p>
<p><strong>import</strong> javax.swing.JFrame;</p>
<p><strong>public class</strong> GameView {</p>
<p><strong>private int height</strong>, <strong>width</strong>;</p>
<p><strong>private</strong> String <strong>title</strong>;</p>
<p><strong>private</strong> JFrame <strong>jf</strong>; <em>// Fönstret</em></p>
<p><strong>private</strong> Canvas <strong>canvas;</strong> <em>// ritytan där renderingen sker</em></p>
<p><strong>public</strong> GameView(<strong>int</strong> width, <strong>int</strong> height, String title) {</p>
<p><strong>this</strong>.<strong>height</strong> = height;</p>
<p><strong>this</strong>.<strong>width</strong> = width;</p>
<p><strong>this</strong>.<strong>title</strong> = title;</p>
<p><em>// Skapar vår rityta canvas med rätt bredd och höjd</em></p>
<p><strong>canvas</strong> = <strong>new</strong> Canvas();</p>
<p><strong>canvas</strong>.setSize(<strong>new</strong> Dimension(width, height));</p>
<p><em>// Skapar fönstret.</em></p>
<p><strong>jf</strong> = <strong>new</strong> JFrame(title);</p>
<p><em>// Lägger in ritytan i fönstret.</em></p>
<p><strong>jf</strong>.add(<strong>canvas</strong>);</p>
<p><em>// Lite inställningar</em></p>
<p><strong>jf</strong>.setResizable(<strong>false</strong>); <em>// Går ej att ändra storlek på fönster</em></p>
<p><strong>jf</strong>.pack(); <em>// Packar så att inget tomrum visas</em></p>
<p><strong>jf</strong>.setLocationRelativeTo(<strong>null</strong>); <em>// Placeras i mitten på skärmen</em></p>
<p><em>// Går att stänga av med x-rutan</em></p>
<p><strong>jf</strong>.setDefaultCloseOperation(JFrame.<em><strong>EXIT_ON_CLOSE</strong></em>);</p>
<p><strong>jf</strong>.setIgnoreRepaint(<strong>true</strong>); <em>// Ritas inte om av JVM.</em></p>
<p><strong>jf</strong>.setVisible(<strong>true</strong>); <em>// Gör allt synligt!</em></p>
<p><strong>canvas</strong>.requestFocus(); <em>// Ger vår canvas fokus</em></p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 3.1.1 Inkapsling![](../.img/09-mvc-och-separation-av-logik/mvc-och-separation-av-logik-3.png)

**Viktigt att förstå inkapsling som begrepp**

Vår klass GameView har ***privata*** instanser av en ***JFrame*** och en ***Canvas***. Detta förfarande kallas ***inkapsling***. Instanserna är ***inkapslade*** i GameView och kan inte direkt nås genom en instans av GameView. Fördelen är att JFrame's liksom Canvas många publika metoder nu inte kan användas.

I vissa resurser på nätet kan man se att motsvarande "GameView-klasser" i stället ärver från antingen JFrame eller Canvas. Då blir dess publika metoder tillgängliga. Många av dess publika metoder kan vara rent förödande om de anropas. I och med inkapslingen av JFrame och Canvas så skyddas dessa av GameView. All påverkan på instanserna av dessa klasser sköts intern i GameView vid inkapsling.

## 3.2 Rendering

Denna metod skall (endast förklaring av kod)

1.  Ta emot ett objekt som skall renderas. Exempelvis en Entity.

|                                          |
|------------------------------------------|
| **public void** render(Drawable drawObj) |

2.  Hämta vår canvas grafik-objekt på vilket rendering kan ske.

|                                                      |
|------------------------------------------------------|
| Graphics2D g = (Graphics2D)**canvas**.getGraphics(); |

3.  Rendera en svart fylld rektangel över hela vår canvas yta. Detta raderar gammal grafik.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td>g.setColor(Color.<em><strong>black</strong></em>);<br />
g.fillRect(0, 0, <strong>width</strong>, <strong>height</strong>);</td>
</tr>
</tbody>
</table>

4.  Anropa det objekt som skall renderas och då dess metod som renderar, draw(). Skicka med vår canvas grafikobjekt, **g**, till denna metod.

|                  |
|------------------|
| drawObj.draw(g); |

**Render i sin helhet 🛠️**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public void</strong> render(Drawable drawObj) {</p>
<p>Graphics2D g = (Graphics2D)<strong>canvas</strong>.getGraphics();</p>
<p>g.setColor(Color.<em><strong>black</strong></em>);</p>
<p>g.fillRect(0, 0, <strong>width</strong>, <strong>height</strong>);</p>
<p>drawObj.draw(g);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Problemet är Drawable. Vad är det?

Eftersom ***render*** skall kunna anropa ***drawObj.draw(g)*** (se punkt 4), så **måste** en draw-metod tillhöra objektet ***drawObj***. En garant för detta får vi genom att skapa ett gränssnitt med metoden ***draw***. I detta fall har jag valt namnet ***Drawable***. Den kommer vara identisk med gränssnittet i vi använt till GameScreen tidigare. Anledningen att jag använder samma namn är att ni då slipper ändra i era Entityklasser som skall implementera detta gränssnitt.

**Gränssnittet Drawable.java 🛠️**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>import</strong> java.awt.Graphics2D;</p>
<p><strong>public interface</strong> Drawable {</p>
<p><strong>public void</strong> draw(Graphics2D g);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Lägg till metoden ***render*** till GameView-klassen och gränssnittet ***Drawable.java*** till projektet.

## 3.3 Gränssnitt/interface en repetition

Ett gränssnitt anger **metoder** som de klasser som implementerar gränssnittet måste implementera. Gränssnittet ***Drawable*** "kräver" endast en metod, ***draw***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public interface</strong> Drawable {</p>
<p><strong>public void</strong> draw(Graphics2D g);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Det går att skapa array:er av samma typ som ett gränssnitt. I arrayen kan man då endast lagra instanser av klasser som implementerar detta gränssnitt. Arrayens lagrade objekt kan endast hantera de metoder som finns i gränssnittet, d.v.s. ***draw*** i detta fall.

På samma sätt kan gränssnitt användas som typ till metoders inparametrar. Objektet som då kommer som parameter till funktionen kan då enbart hantera metoder som anges i gränssnittet. I vårt fall metoden ***draw***. Och det är precis detta som vi önskar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public void</strong> render(<mark>Drawable</mark> <mark>drawObj</mark>) {</p>
<p>Graphics2D g = (Graphics2D)<strong>canvas</strong>.getGraphics();</p>
<p>g.setColor(Color.<em><strong>black</strong></em>);</p>
<p>g.fillRect(0, 0, <strong>width</strong>, <strong>height</strong>);</p>
<p><mark>drawObj</mark>.<mark>draw</mark>(g);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här är ***Drawable*** typen till parametern ***drawObj***. Denna metod, ***render***, kan ta emot alla instanser så länge klassen implementerat ***Drawable***.

I metoden kan nu ***drawObj*** endast hantera sin metod ***draw*** eftersom det är den enda metod som finns med i gränssnittet ***Drawable***. Men det är endast den metod (draw) som vi behöver tillgång till för att rendera.

## 3.4 Händelselyssnare **🛠️**

För att vår ***canvas*** skall veta "vem" som lyssnar på tangentbordshändelser måste vi skapa en metod för detta. I vårt fall kommer ***GameController*** vilja hantera tangentbordshändelser som utlöses när canvasen är aktiv.

Lägg till denna metod i ***GameView***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public void</strong> setKeyListener(KeyListener keyListener) {</p>
<p><strong>canvas</strong>.addKeyListener(keyListener);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I ***GameController*** utnyttjas detta i konstruktorn. Kontrollera detta så förstår ni bättre.

## 3.5 Test av GameView-klassen **🛠️**

Kopiera in följande i ditt projekt från tidigare moment

- Entity

- AlienEntity

- ShipEntity

- MissileEntity

- Skapa en resurskatalog och kopiera in bilderna

Skapa klassen ***Game.java*** med en ***main-metod***.

Det vi kommer göra i ***main*** är att

- skapa en instans av klassen GameView.

- läsa in en bild, ***ship.png***

- skapa en instans, ***ship***, av klassen ***ShipEntity***

- rendera ***ship*** på vår ***GameView***, ***gv***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> java.awt.Image;</p>
<p><strong>import</strong> javax.swing.ImageIcon;</p>
<p><strong>public class</strong> Game {</p>
<p><strong>public static void</strong> main(String[] args) {</p>
<p>GameView gv = <strong>new</strong> GameView(800, 600,<strong>"Game"</strong>);</p>
<p>Image shipImg = <strong>new</strong> ImageIcon(Game.<strong>class</strong>.getResource(<strong>"/ship.png"</strong>)).getImage();</p>
<p>ShipEntity ship = <strong>new</strong> ShipEntity(shipImg, 300, 300, 20);</p>
<p>gv.render(ship);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 3.6 Förbättringar av rendering **🛠️**![](../.img/09-mvc-och-separation-av-logik/mvc-och-separation-av-logik-3.png)

**Viktigt att förstå överlagring som begrepp**

Metoden ***render*** kan i nuläget endast rendera en enda "spelfigur". Detta innebär att om vi vill att flera "figurer/bilder" skall renderas i spelet kommer detta inte att fungera.

För att åtgärda detta så kommer vi att ***överlagra*** metoden ***render*** med flera varianter. ***Överlagring*** innebär att man har samma metodnamn men paramertrarna till metodenerna skiljer sig åt. I detta fall kommer vi att skapa en metod som tar emot en primitiv array med Drawable och en tredje som tar emot en ArrayList. Den sistnämnda är lite mer komplicerad.

Lägg till dessa metoder i klassen ***GameView***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public void</strong> render(Drawable[] drawArray) {</p>
<p>Graphics2D g = (Graphics2D)canvas.getGraphics();</p>
<p>g.setColor(Color.black);</p>
<p>g.fillRect(0, 0, width, height);</p>
<p><strong>for</strong>(Drawable drawoObj : drawArray) {</p>
<p>drawoObj.draw(g);</p>
<p>}</p>
<p>}</p>
<p><strong>public void</strong> render(Collection&lt;? <strong>extends</strong> Drawable&gt; drawList) {</p>
<p>Graphics2D g = (Graphics2D)canvas.getGraphics();</p>
<p>g.setColor(Color.black);</p>
<p>g.fillRect(0, 0, width, height);</p>
<p><strong>for</strong>(Drawable drawoObj : drawList) {</p>
<p>drawoObj.draw(g);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 3.7 Ett enkelt spel **🛠️**

Kopiera in i ditt projekt följande

- Entity

- AlienEntity

- ShipEntity

- MissileEntity

- Skapa en resurskatalog och kopiera in bilderna från tidigare spel.

### GameController

Eftersom vi nu har kopierat in alla ***modeller*** och skapat en ***view*** så återstår att göra en ***controller***. Vi döper den till ***GameController***.

Detta blir en förenklad variant av det vi gjort tidigare.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> java.awt.Image;</p>
<p><strong>import</strong> java.awt.event.*;</p>
<p><strong>import</strong> java.util.ArrayList;</p>
<p><strong>import</strong> javax.swing.ImageIcon;</p>
<p><strong>public class</strong> GameController <strong>implements</strong> KeyListener {</p>
<p><strong>private</strong> ShipEntity <strong>ship</strong>;</p>
<p><strong>private</strong> GameView <strong>gv</strong>;</p>
<p><strong>private boolean gameRunning</strong> = <strong>true</strong>;</p>
<p><strong>private</strong> ArrayList&lt;Entity &gt; <strong>entityList</strong> = <strong>new</strong> ArrayList&lt;&gt;();</p>
<p><strong>public</strong> GameController(GameView gv) {</p>
<p><strong>this</strong>.<strong>gv</strong> = gv;</p>
<p>gv.setKeyListener(<strong>this</strong>);</p>
<p>loadImages();</p>
<p>}</p>
<p><strong>private void</strong> loadImages() {</p>
<p>Image shipImg = <strong>new</strong> ImageIcon(getClass().getResource(<strong>"/ship.png"</strong>)).getImage();</p>
<p><strong>ship</strong> = <strong>new</strong> ShipEntity(shipImg, 300, 300, 30);</p>
<p><strong>entityList</strong>.add(<strong>ship</strong>);</p>
<p><strong>entityList</strong>.add(<strong>new</strong> AlienEntity(<strong>new</strong> ImageIcon(getClass().getResource(<strong>"/alien.png"</strong>)).getImage(), 100,40,20));</p>
<p>}</p>
<p><strong>private void</strong> update(<strong>long</strong> deltaTime) {</p>
<p><strong>for</strong>(Entity e : <strong>entityList</strong>) {</p>
<p>e.move(deltaTime);</p>
<p>}</p>
<p>}</p>
<p><strong>public void</strong> render() {</p>
<p><strong>gv</strong>.render(<strong>entityList</strong>);</p>
<p>}</p>
<p><strong>public void</strong> run() {</p>
<p><strong>long</strong> lastUpdateTime = System.<em>nanoTime</em>();</p>
<p><strong>long</strong> deltaTime;</p>
<p><strong>while</strong>(<strong>gameRunning</strong>) {</p>
<p><em>/** Tiden som gått sedan senaste uppdateringen */</em></p>
<p>deltaTime = System.<em>nanoTime</em>() - lastUpdateTime;</p>
<p>lastUpdateTime = System.<em>nanoTime</em>();</p>
<p>update(deltaTime); <em>// gör inget i nuläget</em></p>
<p>render();</p>
<p><strong>try</strong> {Thread.<em>currentThread</em>().<em>sleep</em>(5);}<strong>catch</strong> (Exception e) {} <em>// Paus 5 ms</em></p>
<p>}</p>
<p>}</p>
<p>@Override</p>
<p><strong>public void</strong> keyTyped(KeyEvent e) {</p>
<p>}</p>
<p>@Override</p>
<p><strong>public void</strong> keyPressed(KeyEvent e) {</p>
<p><strong>if</strong>(e.getKeyCode() == KeyEvent.<em><strong>VK_RIGHT</strong></em>) {</p>
<p><strong>ship</strong>.setDirectionX(1);</p>
<p>} <strong>else if</strong>(e.getKeyCode() == KeyEvent.<em><strong>VK_LEFT</strong></em>) {</p>
<p><strong>ship</strong>.setDirectionX(-1);</p>
<p>}</p>
<p>}</p>
<p>@Override</p>
<p><strong>public void</strong> keyReleased(KeyEvent e) {</p>
<p><strong>if</strong>(e.getKeyCode() == KeyEvent.<em><strong>VK_RIGHT</strong></em> || e.getKeyCode() == KeyEvent.<em><strong>VK_LEFT</strong></em>) {</p>
<p><strong>ship</strong>.setDirectionX(0);</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### GameMain

Det är här spelet startar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public class</strong> GameMain {</p>
<p><strong>public static void</strong> main(String[] args) {</p>
<p>GameView gv = <strong>new</strong> GameView(800, 600,<strong>"Game"</strong>);</p>
<p>GameController gc = <strong>new</strong> GameController(gv);</p>
<p>gc.run();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 3.8 Dubbelbuffring

Renderingen av grafiken till vårt spel har vissa brister. Detta beror på att vi renderar på vår canvas samtidigt som den visas. Detta kan leda till flimmer.

Vi skall nu istället rita på en grafikyta i minnet som inte visas, en s.k. buffert. När vi ritat klart kommer vår canvas byta adress på grafikobjektet och den nya bilden visas. Den gamla canvas-adressen kommer nu bli vår “virtuella” rityta. Vi kan nu fortsätta vårt ritande på den och när nästa bild är färdigritad gör vår canvas åter ett adressbyte för grafikobjektet.

![](../.img/09-mvc-och-separation-av-logik/mvc-och-separation-av-logik-2.png)

### 3.8.1 BufferStrategy

I java finns det en klass för detta, ***BufferStrategy***, och även stöd för detta i klassen *Canvas*.

Längst upp i vår klass **GameView** deklarerar vi nu en buffert.

|                                    |
|------------------------------------|
| private BufferStrategy backBuffer; |

Längst ner i konstruktorn kopplar vi ihop bufferten, *backbuffer*, med vår canvas, *gameCanvas*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>canvas.createBufferStrategy(2);<br />
backBuffer = canvas.getBufferStrategy();</td>
</tr>
</tbody>
</table>

Metoderna **render** kommer nu att se ut som nedan.

**Visar endast för en av metoderna!!**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public void</strong> render(Drawable drawObj) {</p>
<p><mark>Graphics2D g = (Graphics2D)backBuffer.getDrawGraphics();</mark></p>
<p>g.setColor(Color.black);</p>
<p>g.fillRect(0, 0, width, height);</p>
<p>drawObj.draw(g);</p>
<p><mark>g.dispose();</mark></p>
<p><mark>backBuffer.show();</mark></p>
<p>}</p></td>
</tr>
</tbody>
</table>

- **Graphics2D g = (Graphics2D)backBuffer.getDrawGraphics();\**
  Hämtar grafikobjektet till den “virtuella” bufferten som vi kan rita på och som inte visas i vår canvas

- **backBuffer.show();\**
  Gör att canvasen växlar till att visa den “virtuella” bufferten. Den gamla som visade blir nu “osynlig” och blir nu den nya “virtuella” bufferten.

**Testa att köra med dubbel-buffring!**
