**I detta moment kommer vi konstruera en missil som kan avfyras från vårt rymdskepp. Vi kommer även lära oss grunderna i kollisionshantering.**

**Upplägget av spelet är i första hand till för att tillämpa de kunskaper i OOP som vi lärt oss i tidigare moment. Vissa nya tillägg till OOP kommer vi vara tvungna att lära oss.**

**Det finns bättre sätt att skapa logiken i ett spel, men mitt fokus ligger på att tillämpa det vi lärt oss i OOP.**

*Allt eftersom vi lär oss mer kommer spelet utvecklas men även förändras i strukturen\
ganska kraftigt.*![](../.img/08-spelprogrammering-del-3/spelprogrammering-1.png)

# 1 Innan vi börjar![](../.img/08-spelprogrammering-del-3/spelprogrammering-2.png)

Börja med att se till att det finns ***åtkomstmetoder*** till till ***active*** samt ***xPos*** och ***yPos*** i klassen ***Entity***. Egenskapen *active* kommer användas för att avgöra om en alien är träffad eller på annat sätt eliminerad.\
Lägg även in en bild på missilen i resurskatalogen *resources*. Döp bilden till ***missile.png***.\
\
Vår kommande Missil-klass kommer använda denna egenskap för att avgöra om missilen är avfyrad och fortfarande inte exploderat.

Vi kommer att beröra begreppet ***överkuggning*** i OOP i avsnitt 2.

I detta teoriavsnitt kommer inte all kod vara med för att få ett fungerande spel. Det kommer behandlas i uppgifterna till momentet. Däremot går vi igenom allt som måste finnas med.

# 1 MissileEntity

En lämplig missil-bild kan hämtas här: [<u>https://data.egyweb.se/graphics/missile.png</u>](https://data.egyweb.se/graphics/missile.png)

Klassen för vår missil som kan skjutas iväg för att eliminera aliens.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import java.awt.Image;</p>
<p>public class MissileEntity extends Entity {<br />
<br />
public MissileEntity(Image image, double xPos, double yPos, int speed) {<br />
super(image, xPos, yPos, speed);<br />
dy = -1;<br />
this.setActive(false);<br />
}<br />
<br />
@Override<br />
public void move(long deltaTime) {<br />
yPos += dy*(deltaTime/1000000000.0)*speed;<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

# 2 Nya egenskaper hos ShipEntity

I ShipEntity skapar vi en har-relation (association) till en missil.

Lägg till följande kod före ***konstruktorn*** i ShitpEntity.

|                                                       |
|-------------------------------------------------------|
| public MissileEntity missile = null; // ingen missil! |

2.1 Metoden move

Vi måste även göra ändringar i metoden move eftersom skeppet skall kontrollera missilen.

I metoden ***move*** lägger vi till följande kod längst upp.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>if(missile != null &amp;&amp; missile.getActive()){<br />
missile.move(deltaTime);<br />
}</td>
</tr>
</tbody>
</table>

## 2.2 Metoden draw

Metoden **draw** som finns skriven i klassen *Entity* måste vi ***överskugga***. Vi skriver en ny metod *draw* i *ShipEntity*. Det är då den metoden som gäller och inte den i *Entity* klassen. Detta kallas i oop för att man ***överskuggar*** en metod.

I metoden kommer vi även anropa Entity’s draw metod. Det gör vi med nyckelordet ***super***.

Detta gör vi för att skeppet skall styra när och hur missilen skall renderas. Missilen tillhör skeppet och skall därmed styras av skeppet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public void draw(Graphics2D g){<br />
if(missile != null &amp;&amp; missile.getActive()){<br />
missile.draw(g);<br />
}<br />
super.draw(g);<br />
}</td>
</tr>
</tbody>
</table>

## 2.3 Metoden tryToFire()

Vi skall skapa en ny metod i *ShipEntity* som är unik för denna klass. Detta innebär att vi inte kan anropa denna metod direkt om den ligger i en *ArrayList* med *Entity* objekt.

Metoden skall om det är möjligt skjuta iväg en missil. Detta gör att medlemmen *missile* får en referens till ett nytt *MissileEntity* objekt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public boolean tryToFire(){<br />
if(missile == null || !missile.getActive()){<br />
missile = new MissileEntity(<strong>new</strong> ImageIcon(getClass().getResource("/missile.png")).getImage(), xPos+13, yPos, 90);<br />
missile.setActive(true);<br />
return true;<br />
}else<br />
return false;<br />
}</td>
</tr>
</tbody>
</table>

Metoden returnerar *true* om det gick bra, annars returneras *false*.

# 3 Kollisionshantering

## 3.1 Om kollisionshantering

I spelet måste vi kunna detektera kollisioner. Detta gör vi med en teknik som bygger på två rektanglar. I Java finns en klass *Rectangle*, som bl a. kan undersöka om en annan rektangel delvis täcker den egna ytan (*intersects*). Våra spelfigurer är till formen rektanglar.

Vi kommer låta våra entiteter äga varsin rektangel som motsvarar entitetens bild till storlek och placering. När vi undersöker om kollision sker, undersöker vi om rektanglarna delvis täcker varandra.

![](../.img/08-spelprogrammering-del-3/spelprogrammering-3.png)

Vi kommer skapa två nya metoder i *Entity* klassen. Den ena metoden skall returnera en rektangel som motsvarar den egna bilden till storlek och position och den andra skall undersöka en kollision skett med ett annat objekt av klassen *Entity*.

Det är viktigt att tänka på att rektangelns läge skall förändras, eftersom figurerna rör på sig.

Börja med att lägga till egenskapen ***rec*** ovanför konstruktorn

|                               |
|-------------------------------|
| private Rectangle rec = null; |

## 3.2 Entity

### 3.2.1 Konstruktorn

I konstruktorn skall rektangeln *rec* skapas. ***Detta måste ske efter det att bilden lästs in och xPos och yPos tilldelats i konstruktorn***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>rec = new Rectangle((int)xPos, (int)yPos, image.getWidth(null),</p>
<p>image.getHeight(null));</p></td>
</tr>
</tbody>
</table>

### 3.2.2 Metoden getRectangle

Returnerar entitetens omslutande rektangel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public Rectangle getRectangle(){<br />
rec.setLocation((int)xPos, (int)yPos);<br />
return rec;<br />
}</td>
</tr>
</tbody>
</table>

### 3.2.3 Metoden collision i Entity

Metoden tar emot en annan entitet som inparameter. Här undersöks om entiteterna överlappar varandra (kollision). Om så är fallet returneras *true* annars *false*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public boolean collision(Entity entity){<br />
getRectangle(); // Uppdaterar positionen på den egna rektangeln<br />
return rec.intersects(entity.getRectangle());<br />
}</td>
</tr>
</tbody>
</table>

## 3.3 GameMain

Här måste vi utveckla nya och befintliga metoder för att kunna skjuta iväg en missil och eliminera aliens.

### 3.3.1 Konstruktorn

Lägg till

|                              |
|------------------------------|
| keyDown.put("space", false); |

För att göra det möjligt att hantera mellanslagstangenten för att avfyra en missil.

### 3.3.2 keyPressed och keyReleased

Utvidgas dessa så att även mellanslag lagras i vår *hashmap* med rätt värden.

### 3.3.3 update

- Om mellanslag har tryckts ner skall skeppets metod ***tryToFire*** anropas.

- Om missilen är utanför skärmen, skall ***active*** sättas till *false*.\
  För att kontrollera att missilen finns eller är aktiv kan man testa det med\
  <span class="mark">if(ship.missile != null && ship.missile.getActive()){\
  // Egen kod för kontroll om missilen är utanför skärmen.\
  // Tips! ship.missile.getyPos()\
  }</span>

- Anropa metoden ***checkCollisionAndRemove()*** som vi skapar i nästa avsnitt.

### 3.3.4 checkCollisionAndRemove

Denna metod skall i första hand kontrollera om en aktiv missil har träffat en alien. Om så är fallet skall missilens och aliens *active* sättas till *false*. Dessutom skall den träffade alien läggas till i *removeList*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public void checkCollisionAndRemove(){<br />
ArrayList&lt;Entity&gt; removeList = new ArrayList&lt;&gt;();<br />
<br />
// alien &lt;-&gt; missile<br />
if(ship.missile != null &amp;&amp; ship.missile.getActive()){<br />
// Egen kod här! Undersök om missilen kolliderar med en alien.</p>
<p>// Om så är fallet. Lägg till den i removeList.<br />
}<br />
<br />
spriteList.removeAll(removeList); // Alt namnet på arraylist<br />
}</p></td>
</tr>
</tbody>
</table>

**spriteList**

Är namnet på min ArrayList med alla entiteter i spelet. På position 0 ligger ship-objektet följt av alla alien-objekten.

# 4 Animera text

Att skriva ut text i spelet kan på vissa datorer bli riktigt plågsamt. Detta beror på att java laddar in typsnitten från datorns system när programmet körs. Detta kan leda till långa laddningstider.

Tricket att komma runt detta är att på förhand ladda in de typsnitt som skall användas i spelet. För att visa hur man gör detta, skapar vi ett lite enkelt test i metoden render.

![](../.img/08-spelprogrammering-del-3/spelprogrammering-1.png)

**Tänk på att vi testar detta i vårt spel.**

## 4.1 Lägg in nödvändiga typsnitt i projektet

För att lägga in de typsnitt som spelet använder skall du

1.  Hämta typsnitten. Exempelvis *droidlover.ttf* från [<u>https://fonts2u.com/droid-lover.font</u>](https://fonts2u.com/droid-lover.font).

2.  Packa upp och lägg in typsnittet (droidlover.ttf) i katalogen ***resources***.

## 4.2 Läs in typsnittet till programmet

Deklarera instansvariabeln ***font*** i klassen ***Game***.

|                              |
|:-----------------------------|
| public Font font = **null**; |

I klassens konstruktorn skriver man (**OBS!** använd ***import java.io.File***)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>try</strong> {</p>
<p>String path = getClass().getResource("/droidlover.ttf").getFile();</p>
<p>path = URLDecoder.<em>decode</em>(path,"utf-8");</p>
<p>font = Font.<em>createFont</em>(Font.<em><strong>TRUETYPE_FONT</strong></em>, <strong>new</strong> File(path));</p>
<p>font = font.deriveFont(32f); // Typsnittsstorlek</p>
<p>} <strong>catch</strong> (Exception e) {</p>
<p>e.printStackTrace();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

om man valt typsnittet *droidlover.ttf*.

Typsnittet ***font*** är nu tillgängligt i hela klassen.

## 4.3 Skapa en instans av TxtContainer

Längst upp i den klass som har metoden render deklarera man en global variabel ***msg***.

|                               |
|-------------------------------|
| **private** TxtContainer msg; |

I klassens konstruktorn skriver man

|  |
|----|
| msg = **new** TxtContainer("Space Invader", 10, 32, font, Color.***GREEN***); |

## 4.4 Rendera text på spelytan

### 4.4.1 Rendering version 1

För att göra detta kommer vi nu skriva resterande kod i metoden ***render***.

Tyvärr får vi ett problem då GameScreen endast tar emot en lista när rendering skall ske. Samtidigt kan vi inte lägga in ***msg*** i ***spriteList*** efterson den inte ärver från ***Entity***.

För att komma runt det problemet kan vi kopiera in ***spriteList*** i en ny tillfällig ArrayList av typen ***Drawable*** och sedan lägga till ***msg*** i den listan. Detta fungerar eftersom både ***spriteList*** och ***msg*** implementerar ***Drawable***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> render(){</p>
<p>ArrayList&lt;Drawable&gt; renderList = <strong>new</strong> ArrayList&lt;Drawable&gt;();</p>
<p>renderList.addAll(spriteList);</p>
<p>renderList.add(msg);</p>
<p>gameScreen.render(renderList);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

4.4.2 Rendering version 2

Metoden ovan blir ineffektiv då vi kopierar en hel array till en ny varje gång vi skall rendera. För att slippa detta kommer vi börja använda några andra metoder i GameScreen.![](../.img/08-spelprogrammering-del-3/spelprogrammering-1.png)

För att detta skall fungera måste versionen av ***se.egy.graphics.v6.3.jar*** (eller senare) kopplas till projektet. [<u>https://data.egyweb.se/graphics/</u>](https://data.egyweb.se/graphics/)

I GameScreen klassen kan man nu starta en rendering på en s.k. "***backbuffert***". När alla renderingar är färdiga så kommer innehållet i backbuffterten att visas på skärmen.

För att åstadkomma detta utnyttjar vi några nya metoder i GameScreen.

<table style="width:96%;">
<colgroup>
<col style="width: 41%" />
<col style="width: 55%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>Kod/metod-enrop</strong></p></td>
<td style="text-align: left;"><p><strong>Förklaring</strong></p></td>
</tr>
<tr>
<td><p>gameScreen.beginRender();</p></td>
<td style="text-align: left;"><p>Startar rendering genom att skapa ny "backbuffert"</p></td>
</tr>
<tr>
<td><p>gameScreen.openRender(msg);</p>
<p>gameScreen.openRender(spriteList);</p></td>
<td style="text-align: left;"><p>Renderar på "backbuffert". Detta syns ej på skärmen.</p></td>
</tr>
<tr>
<td><p>gameScreen.show();</p></td>
<td style="text-align: left;"><p>Skärmen visar nu innehållet i "backbuffert"</p></td>
</tr>
</tbody>
</table>

I kod blir detta

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> render(){</p>
<p>gameScreen.beginRender();</p>
<p>gameScreen.openRender(msg);</p>
<p>gameScreen.openRender(spriteList);</p>
<p>gameScreen.show();</p>
<p>}</p></td>
</tr>
</tbody>
</table>
