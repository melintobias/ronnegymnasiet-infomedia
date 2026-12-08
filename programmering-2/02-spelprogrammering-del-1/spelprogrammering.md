<div>

<span class="c38 c42 c48"></span>

<span class="c38">Spelprogrammering 1  </span><span class="c38">                                                                    </span><span class="c38">Henrik Bygren\
</span>

</div>

<span class="c34 c42 c9">\
I detta moment kommer vi att titta på hur man skapar animeringar och interaktiv grafik med Java. Detta är grunden och hjärtat i spelprogrammering. </span>

<span class="c34 c42 c9">För att förenkla renderingen finns ett bibliotek tillgängligt som underlättar. Detta bibliotek är speciellt framtaget för att passa kursen.</span>

<span class="c34 c42 c9"></span>

# <span class="c37">1 Grafikbiblioteket med GameScreen</span>

## <span class="c41">1.1 Skapa ett projekt med grafikbiblioteket</span>

1.  Gå till <span class="c38 c47"><a href="https://www.google.com/url?q=https://data.egyweb.se/graphics/&amp;sa=D&amp;source=editors&amp;ust=1796718844516821&amp;usg=AOvVaw0YXRYYbZU5Y2g2BmXMW-CS" class="c29">https://data.egyweb.se/graphics/</a></span> och ladda ner <span class="c9 c17">se.egy.graphics.v6.\*.jar</span> och bilden <span class="c9 c17">playerImg.png</span><span class="c12">. Där \* skall vara den senaste versionen (högsta talet).</span>
2.  Flytta <span class="c9 c17">se.egy.graphics.v6.\*.jar</span> så att du med säkerhet inte av misstag raderar biblioteket. Katalogen "Download/Hämtade Filer" är ett <span class="c9 c17">dåligt</span><span class="c12"> ställe.</span>
3.  <span class="c12">Skapa ett nytt projekt i Eclipse.</span>
4.  Högerklicka på projektet och välj “New/Source Folder…”. Döp katalogen till resources. Kopiera <span class="c9 c17">playerImg.png </span>och klistra in den i katalogen <span class="c9 c17">resources</span><span class="c12">.</span>
5.  Högerklicka på projektet och välj “Build Path/Add External Archives…”\
    <span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 371.50px; height: 96.27px;">![](../../.img/02-spelprogrammering-del-1/NEWTeoriSpelprogrammering1-1.png)</span>
6.  Välj filen <span class="c9 c17">se.egy.graphics.v7.\*.jar</span><span class="c12"> som du laddade ner.</span>

## <span class="c41">1.2 Test av biblioteket i projektet</span>

<span class="c12">Avsikten här är inte att förstå allt i koden utan att testa att det vi gjort fungerar. Om det inte fungerar ber du om hjälp av din kamrat eller lärare.</span>

Skapa en ny javaklass som heter <span class="c9 c17">GameTest.java</span><span class="c12"> och kör programmet.</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c32"><p><span class="c4">import</span><span class="c5"> se.egy.graphics.*; </span><span class="c5 c45">// Spelbiblioteket importeras</span></p>
<p><span class="c3"> </span></p>
<p><span class="c4">public</span><span class="c5"> </span><span class="c4">class</span><span class="c3"> GameTest {</span></p>
<p><span class="c3"> </span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">static</span><span class="c5"> </span><span class="c4">void</span><span class="c5"> main(String[] </span><span class="c5 c19">args</span><span class="c3">) {</span></p>
<p><span class="c5">            </span><span class="c34 c5 c45">// Skapar ett spelfönster</span></p>
<p><span class="c5">            GameScreen </span><span class="c5 c19">gameScreen</span><span class="c5"> = </span><span class="c4">new</span><span class="c5"> GameScreen(</span><span class="c5 c10">"Test"</span><span class="c5">, 800, 600, </span><span class="c4">false</span><span class="c3">);</span></p>
<p><span class="c3"> </span></p>
<p><span class="c5">            </span><span class="c34 c5 c45">// Skapar och laddar in en bild med en x,y-koordinat.</span></p>
<p><span class="c5">            ImgContainer </span><span class="c5 c19">ic</span><span class="c5"> = </span><span class="c4">new</span><span class="c5"> ImgContainer(200, 100, </span><span class="c5 c10">"playerImg.png"</span><span class="c3">);</span></p>
<p><span class="c3"> </span></p>
<p><span class="c5">            </span><span class="c4">for</span><span class="c5">(</span><span class="c4">int</span><span class="c5"> </span><span class="c5 c19">i</span><span class="c5"> = 0; </span><span class="c5 c19">i</span><span class="c5"> &lt; 100; </span><span class="c5 c19">i</span><span class="c3">++) {</span></p>
<p><span class="c5">                </span><span class="c5 c19">gameScreen</span><span class="c5">.render(</span><span class="c5 c19">ic</span><span class="c5">); </span><span class="c34 c5 c45">// renderar bilden</span></p>
<p><span class="c3"> </span></p>
<p><span class="c5">                </span><span class="c4">try</span><span class="c5">{ Thread.</span><span class="c5 c17">sleep</span><span class="c5">(20);}</span><span class="c4">catch</span><span class="c5">(Exception </span><span class="c5 c19">e</span><span class="c5">){}; </span><span class="c34 c5 c45">// pausar i 20 ms</span></p>
<p><span class="c3"> </span></p>
<p><span class="c5">                </span><span class="c34 c5 c45">// Förflyttar bilden genom att öka x,y - koordinaterna med 5</span></p>
<p><span class="c5">                </span><span class="c4">int</span><span class="c5"> </span><span class="c5 c19">newX</span><span class="c5"> = </span><span class="c5 c19">ic</span><span class="c3">.getX() + 4;</span></p>
<p><span class="c5">                </span><span class="c4">int</span><span class="c5"> </span><span class="c5 c19">newY</span><span class="c5"> = </span><span class="c5 c19">ic</span><span class="c3">.getY() + 4;</span></p>
<p><span class="c3"> </span></p>
<p><span class="c5">                </span><span class="c5 c19">ic</span><span class="c5">.setX(</span><span class="c5 c19">newX</span><span class="c3">);</span></p>
<p><span class="c5">                </span><span class="c5 c19">ic</span><span class="c5">.setY(</span><span class="c5 c19">newY</span><span class="c3">);</span></p>
<p><span class="c3">            }  </span></p>
<p><span class="c5">            System.</span><span class="c5 c17">exit</span><span class="c3">(0);</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c5">}</span></p></td>
</tr>
</tbody>
</table>

<span class="c12"></span>

<span class="c34 c42 c9">Lite om koden</span>

<span class="c4">import</span><span class="c5"> se.egy.graphics.\*;</span>

<span class="c12">För att använda klasserna i spelbiblioteket måste detta importeras.</span>

<span class="c5">ImgContainer </span><span class="c5 c19">ic</span><span class="c5"> = </span><span class="c4">new</span><span class="c5"> ImgContainer(200, 100, </span><span class="c5 c10">"playerImg.png"</span><span class="c5">);</span>

<span class="c12">Detta är en klass som kapslar in bilder. ImgContainer lagrar även koordinaterna för var bilderna skall ligga på skärmen vid rendering. Klassen ingår i det importerade biblioteket.</span>

<span class="c5">GameScreen </span><span class="c5 c19">gameScreen</span><span class="c5"> = </span><span class="c4">new</span><span class="c5"> GameScreen(</span><span class="c5 c10">"Test"</span><span class="c5">, 800, 600, </span><span class="c4">false</span><span class="c3">);</span>

Här skapas bibliotekets spelfönster. Prova att byta <span class="c9 c17">false</span> till <span class="c9 c17">true</span><span class="c12">.</span>

<span class="c5 c19">gameScreen</span><span class="c5">.render(</span><span class="c5 c19">ic</span><span class="c5">);</span>\
Här renderas bilden som ligger i ImageContainer’n <span class="c9 c17">ic</span><span class="c12">. </span>

# 2<span class="c37"> Grundstrukturen</span>

<span class="c12">Grundstrukturen för ett spelprogram</span>

- <span class="c9">Spelloop</span><span class="c12">\
  Själva hjärtat, en loop (ofta while) som “snurrar runt” och lyssnar på händelser, uppdaterar och renderar.</span>
- <span class="c9">Uppdatering</span><span class="c12">\
  Skrivs som en separat metod och uppdaterar lägen och status på spelfigurer.</span>
- <span class="c9">Rendering</span><span class="c12">\
  Separat metod som ritar ut bakgrund och spelfigurer på spelets rityta, ofta en Canvas men i vårt fall blir det GameScreen. GameScreen innehåller färdiga metoder för rendering.</span>
- <span class="c9">händelselyssnare</span>\
  Lyssnar på händelser som tangentnedtryckningar. I java kommer vi använda oss av ett s.k. gränssnitt som heter <span class="c17">KeyListener</span><span class="c12">.</span>

## <span class="c41">2.1 Grundstrukturen som en Javaklass</span><span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 21.00px; height: 20.00px;">![](../../.img/02-spelprogrammering-del-1/NEWTeoriSpelprogrammering1-2.png)</span>

<span class="c9">Skapa en ny klass med namnet </span><span class="c9 c17">Game</span><span class="c9"> i samma projekt. Fortsatt kodande sker i denna klass. Om du vill kan du nu ta bort klassen GameTest.</span>

Detta är ett skelett till ett spelprogram i java.

<span class="c34 c9 c42">Game.java</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c32"><p><span class="c4">public</span><span class="c5"> </span><span class="c4">class</span><span class="c5"> Game </span><span class="c4">implements</span><span class="c3"> KeyListener{</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">private</span><span class="c5"> </span><span class="c4">boolean</span><span class="c5"> gameRunning = </span><span class="c4">true</span><span class="c3">;</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">private</span><span class="c5"> GameScreen gameScreen = </span><span class="c4">new</span><span class="c5"> GameScreen(</span><span class="c5 c10">"Game"</span><span class="c5">, 800, 600, </span><span class="c4">false</span><span class="c5">); </span><span class="c5 c33">// false vid testkörning</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c3"> Game(){</span></p>
<p><span class="c5">                gameScreen.setKeyListener(</span><span class="c4">this</span><span class="c3">);</span></p>
<p><span class="c3">                loadImages();</span></p>
<p><span class="c3">                gameLoop();</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> loadImages(){</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> update(){</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> render(){</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> gameLoop(){</span></p>
<p><span class="c5">                </span><span class="c4">while</span><span class="c3">(gameRunning){</span></p>
<p><span class="c3">                        update();</span></p>
<p><span class="c3">                        render();</span></p>
<p><span class="c5">                        </span><span class="c5 c33">// Fördröjning</span></p>
<p><span class="c5">                        </span><span class="c4">try</span><span class="c3"> {</span></p>
<p><span class="c5">                                </span><span class="c4">Thread</span><span class="c3">.sleep(10);</span></p>
<p><span class="c5">                        } </span><span class="c4">catch</span><span class="c5"> (</span><span class="c4">InterruptedException</span><span class="c3"> e) {}</span></p>
<p><span class="c3">                }</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c5 c54">/** Spelets tangentbordslyssnare */</span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> keyTyped(KeyEvent e) {</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> keyPressed(KeyEvent e) {</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> keyReleased(KeyEvent e) {</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c3"></span></p>
<p><span class="c5">        </span><span class="c4">public</span><span class="c5"> </span><span class="c4">static</span><span class="c5"> </span><span class="c4">void</span><span class="c5"> main(</span><span class="c4">String</span><span class="c3">[] args) {</span></p>
<p><span class="c5">                </span><span class="c4">new</span><span class="c3"> Game();</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c5">}</span></p></td>
</tr>
</tbody>
</table>

<span class="c12"></span>

### <span class="c25">2.1.1 Genomgång av kod-skelettet</span>

|  |
|----|
| <span class="c4">public</span><span class="c5"> </span><span class="c4">class</span><span class="c5"> Game </span><span class="c4">implements</span><span class="c5"> KeyListener</span> |

\
Första raden implementerar <span class="c17">KeyListener</span> som är ett s.k. gränssnitt. Detta är nytt och vi kommer fördjupa oss mer i detta senare i kursen. Konkret innebär detta att vi <span class="c9 c17">måste</span> skapa de 3 sista metoderna. Dessa metoder kommer anropas av JVM varje gång en tangent trycks n<span class="c3">}</span>

<span class="c12">er eller släpps upp.\
</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> keyTyped(KeyEvent e) {</span></p>
<p><span class="c3">}</span></p>
<p><span class="c3"></span></p>
<p><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> keyPressed(KeyEvent e) {</span></p>
<p><span class="c3">}</span></p>
<p><span class="c3"></span></p>
<p><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> keyReleased(KeyEvent e) {</span></p>
<p><span class="c5">}</span></p></td>
</tr>
</tbody>
</table>

\
Metoderna har en inparameter av klassen <span class="c17">KeyEvent</span>. Med <span class="c17">KeyEvent-objektet</span> <span class="c9">e</span> kan man få ut information om vilken tangent som tryckts ner eller släppts upp. Vårt spel kommer styras av pil-tangenterna.\

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c4">public</span><span class="c3"> Game(){</span></p>
<p><span class="c5">        gameScreen.setKeyListener(</span><span class="c4">this</span><span class="c3">);</span></p>
<p><span class="c3">        loadImages();</span></p>
<p><span class="c3">        gameLoop();</span></p>
<p><span class="c5">}</span></p></td>
</tr>
</tbody>
</table>

\
I <span class="c9 c17">konstruktorn</span> måste vi tala om att vi skall lyssna på tangentbordshändelser som alstras när <span class="c17">gameScreen</span> är i fokus. I metoden <span class="c17">loadImages</span> laddas alla spelfigurer som tillhör spelet. Sist i konstruktorn anropas metoden <span class="c17">gameLoop</span>. Det är nu spelet börjar.\

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c4">public</span><span class="c5"> </span><span class="c4">void</span><span class="c3"> gameLoop(){</span></p>
<p><span class="c5">        </span><span class="c4">while</span><span class="c3">(gameRunning){</span></p>
<p><span class="c3">                update();</span></p>
<p><span class="c3">                render();</span></p>
<p><span class="c5">                </span><span class="c5 c33">// Fördröjning</span></p>
<p><span class="c5">                </span><span class="c4">try</span><span class="c3"> {</span></p>
<p><span class="c5">                        </span><span class="c4">Thread</span><span class="c3">.sleep(10);</span></p>
<p><span class="c5">                } </span><span class="c4">catch</span><span class="c5"> (</span><span class="c4">InterruptedException</span><span class="c3"> e) {}</span></p>
<p><span class="c3">        }</span></p>
<p><span class="c5">}</span></p></td>
</tr>
</tbody>
</table>

\
Metoden <span class="c17">gameLoop</span> är själva hjärtat i spelet. I loppen har vi en <span class="c17">while-sats</span> som repeteras tills spelet är slut, <span class="c17">gameRunning = false</span><span class="c12">.</span>

I while-slingan kommer metoderna <span class="c17">update</span> och <span class="c17">render</span><span class="c12"> att hela tiden anropas. I update kommer vår spelfigurs läge att uppdateras och i render kommer allt i spelet ritas ut.\
</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c21 c9">public</span><span class="c5"> </span><span class="c21 c9">static</span><span class="c5"> void main(String[] args) </span><span class="c5 c46">{</span></p>
<p><span class="c5">    </span><span class="c9 c21">new</span><span class="c5"> Game</span><span class="c5 c49">()</span><span class="c5 c46">;</span></p>
<p><span class="c5 c46">}</span></p></td>
</tr>
</tbody>
</table>

\
I main-metoden skapar vi en instantansen av denna klass. Vi tilldelar ingen referens till instansen, vilket inte behövs i detta fall. Nu kommer konstruktorn att köras.

# 3 Ett <span class="c17">mycket</span><span class="c37"> enkelt spel</span>

<span class="c12">Vi utgår från grundstrukturen i java från avsnittet ovan. Spelet kommer endast bestå av en figur som kan röra sig i fyra olika riktningar.</span>

## 3.1 Metoden <span class="c17">loadImages </span><span class="c41">och spelfiguren</span>

Vi har redan sparat en bild på spelfiguren i vårt projekt, <span class="c17">playerImg.png</span>. Eftersom spelfiguren behöver vara tillgänglig i flera metoder kommer vi deklarera den längst upp i klassen, före konstruktorn. Vi lagrar spelfiguren i en instans av klassen <span class="c9 c17">ImgContainer</span><span class="c12">.</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c21 c9">public</span><span class="c9 c24"> </span><span class="c21 c9">class</span><span class="c9 c24"> Game </span><span class="c21 c9">implements</span><span class="c9 c24"> KeyListener</span><span class="c9 c46 c24">{</span></p>
<p><span class="c23 c9"></span></p>
<p><span class="c9 c24">    </span><span class="c21 c9">private</span><span class="c9 c24"> </span><span class="c9 c16">boolean</span><span class="c9 c24"> gameRunning </span><span class="c9 c24 c49">=</span><span class="c9 c24"> </span><span class="c21 c9">true</span><span class="c9 c46 c24">;</span></p>
<p><span class="c15 c9 c24">    </span><span class="c21 c15 c9">private</span><span class="c15 c9 c24"> ImgContainer player</span><span class="c34 c15 c9 c46 c24">;</span></p>
<p><span class="c21 c9">    ...</span></p></td>
</tr>
</tbody>
</table>

<span class="c12"></span>

I metoden <span class="c9 c17">loadImages</span> kommer vi “läsa in bilden” och skapa en referens till <span class="c9 c17">player</span><span class="c12">.</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c4">public</span><span class="c23 c9"> void loadImages(){</span></p>
<p><span class="c9 c24">    </span><span class="c15 c9 c24">player = </span><span class="c4 c15">new</span><span class="c15 c9 c24"> ImgContainer(384, 284, </span><span class="c15 c10 c9 c24">"/playerImg.png"</span><span class="c15 c9 c23">);</span></p>
<p><span class="c9 c24">}</span></p></td>
</tr>
</tbody>
</table>

<span class="c12"></span>

Detta kunde man naturligtvis gjort redan när man skapade <span class="c9 c17">player</span><span class="c12">. Men när spelet innehåller många spelfigurer så ger detta en bättre struktur.</span>

## 3.2 Metoden <span class="c42 c17 c44">render</span>

Denna metod blir enkel då vi endast behöver anrop metoden <span class="c17">render</span> i <span class="c17">GameScreen</span><span class="c12"> med player som parameter. Bilden som player lagras kommer nu renderas på den position vi angett. </span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c4">public</span><span class="c23 c9"> void render(){</span></p>
<p><span class="c9 c24">    </span><span class="c23 c15 c9">gameScreen.render(player);</span></p>
<p><span class="c9 c24">}</span></p></td>
</tr>
</tbody>
</table>

<span class="c12"></span>

<span class="c12">Tänk på att koordinatsystem ser annorlunda ut på en datorskärm. Origo ligger i det övre vänstra hörnet och den positiva y-axeln går nedåt. </span>

<span class="c12">När bilden placeras ut så är det bildens övre vänstra hörn som är den punkt som renderingen utgår ifrån.</span>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 601.70px; height: 162.60px;">![](../../.img/02-spelprogrammering-del-1/NEWTeoriSpelprogrammering1-3.png)</span>

## <span class="c41">3.3 Händelsehantering</span>

För att lagra vilka tangenter som tryckte ner kommer jag använda en <span class="c17">HashMap</span> med nyckeln som en <span class="c17">Sträng</span> och värdet en <span class="c17">boolean</span>. Nycklarna som jag skapar är <span class="c9">“left”</span> och <span class="c9">“right”</span><span class="c12"> där bägge får värdet false som default. </span>

När exempelvis vänster pil-tangent trycks ner så ändras värdet med nyckeln “left” till <span class="c17">true</span>. När samma tangent släpps upp sätts värdet till <span class="c17">false</span><span class="c12">;</span>

### <span class="c25">3.3.1 Deklaration av HashMap</span>

<span class="c12">HashMap:en deklareras längst upp i klassen.</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c5 c27">public</span><span class="c5 c11"> </span><span class="c5 c27">class</span><span class="c5 c11"> </span><span class="c0">Game</span><span class="c5 c11"> </span><span class="c5 c27">implements</span><span class="c34 c5 c11"> KeyListener{</span></p>
<p><span class="c5 c27">    </span><span class="c5 c15 c27">private</span><span class="c5 c15 c11"> </span><span class="c5 c15 c27">HashMap&lt;String, Boolean&gt;</span><span class="c5 c15 c11"> keyDown </span><span class="c5 c15 c31">=</span><span class="c5 c11 c15"> </span><span class="c5 c15 c31">new</span><span class="c5 c15 c11"> </span><span class="c5 c15 c27">HashMap&lt;&gt;</span><span class="c5 c8">();</span></p></td>
</tr>
</tbody>
</table>

<span class="c12"></span>

<span class="c12">I konstruktorn tilldelar vi nycklarna “left och “right” värdet false.</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c5 c27">public</span><span class="c5 c11"> </span><span class="c0">Game</span><span class="c5 c11">(){  <br />
   </span><span class="c5">gameScreen.setKeyListener(</span><span class="c4">this</span><span class="c5">);</span><span class="c5 c11"><br />
<br />
   </span><span class="c5 c15 c11">keyDown</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">put(</span><span class="c5 c15 c43">"left"</span><span class="c5 c15 c11">, </span><span class="c5 c15 c22">false</span><span class="c5 c15 c11">);<br />
</span><span class="c5 c11">    </span><span class="c5 c15 c11">keyDown</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">put(</span><span class="c5 c15 c43">"right"</span><span class="c5 c15 c11">, </span><span class="c5 c15 c22">false</span><span class="c5 c15 c11">);</span><span class="c5 c11"><br />
<br />
   loadImages();<br />
   gameLoop();<br />
}</span></p></td>
</tr>
</tbody>
</table>

## <span class="c41">3.3.2 Metoderna till KeyListener</span>

Eftersom vi i klassdeklarationen implementerade <span class="c17">KeyListener</span><span class="c12"> var vi tvungna att skapa 3 metoder. Dessa anropas av JVM vid tangentbordshändelser. Vi kommer endast använda två av dessa metoder.</span>

- <span class="c9">keyPressed</span>\
  Här sätter vi nyckeln för “left” och “right” till <span class="c17">true</span><span class="c12"> om tillhörande tangenter trycks ned.</span>
- <span class="c9">KeyReleased</span>\
  På samma sätt som ovan, fast här tilldelar vi värdet <span class="c17">false</span><span class="c12"> för att markera att tangenten inte längre är nedtryckt.</span>
- <span class="c9">KeyEvent e</span>\
  Objektet <span class="c9">e</span> av klassen <span class="c17">KeyEvent</span><span class="c12">, som kommer som parameter till metoderna, innehåller information om vilken tangent som utlöste händelsen.</span>

<span class="c12"></span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c5 c27">public</span><span class="c5 c11"> </span><span class="c5 c27">void</span><span class="c5 c11"> </span><span class="c0">keyPressed</span><span class="c5 c11">(</span><span class="c5 c27">KeyEvent</span><span class="c5 c11"> </span><span class="c2">e</span><span class="c5 c11">) {<br />
</span><span class="c5 c15 c11">     </span><span class="c5 c15 c27">int</span><span class="c5 c15 c11"> key </span><span class="c5 c15 c31">=</span><span class="c5 c15 c11"> e</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">getKeyCode();<br />
<br />
    </span><span class="c5 c15 c31">if</span><span class="c5 c15 c11">(key </span><span class="c5 c15 c31">==</span><span class="c5 c15 c11"> </span><span class="c5 c15 c27">KeyEvent</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">VK_LEFT)<br />
       keyDown</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">put(</span><span class="c5 c15 c43">"left"</span><span class="c5 c15 c11">, </span><span class="c5 c15 c22">true</span><span class="c5 c15 c11">);<br />
    </span><span class="c5 c15 c31">else</span><span class="c5 c15 c11"> </span><span class="c5 c15 c31">if</span><span class="c5 c15 c11">(key </span><span class="c5 c15 c31">==</span><span class="c5 c15 c11"> </span><span class="c5 c15 c27">KeyEvent</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">VK_RIGHT)<br />
       keyDown</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">put(</span><span class="c5 c15 c43">"right"</span><span class="c5 c15 c11">, </span><span class="c5 c15 c22">true</span><span class="c5 c15 c11">);</span><span class="c5 c11"><br />
}<br />
   <br />
</span><span class="c5 c27">public</span><span class="c5 c11"> </span><span class="c5 c27">void</span><span class="c5 c11"> </span><span class="c0">keyReleased</span><span class="c5 c11">(</span><span class="c5 c27">KeyEvent</span><span class="c5 c11"> </span><span class="c2">e</span><span class="c5 c11">) {<br />
</span><span class="c5 c15 c11">     </span><span class="c5 c15 c27">int</span><span class="c5 c15 c11"> key </span><span class="c5 c15 c31">=</span><span class="c5 c15 c11"> e</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">getKeyCode();<br />
<br />
    </span><span class="c5 c15 c31">if</span><span class="c5 c15 c11">(key </span><span class="c5 c15 c31">==</span><span class="c5 c15 c11"> </span><span class="c5 c15 c27">KeyEvent</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">VK_LEFT)<br />
       keyDown</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">put(</span><span class="c5 c15 c43">"left"</span><span class="c5 c15 c11">, </span><span class="c5 c15 c22">false</span><span class="c5 c15 c11">);<br />
    </span><span class="c5 c15 c31">else</span><span class="c5 c15 c11"> </span><span class="c5 c15 c31">if</span><span class="c5 c15 c11">(key </span><span class="c5 c15 c31">==</span><span class="c5 c15 c11"> </span><span class="c5 c15 c27">KeyEvent</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">VK_RIGHT)<br />
       keyDown</span><span class="c5 c15 c31">.</span><span class="c5 c15 c11">put(</span><span class="c5 c15 c43">"right"</span><span class="c5 c15 c11">, </span><span class="c5 c15 c22">false</span><span class="c5 c15 c11">);</span><span class="c5 c11"><br />
}</span></p></td>
</tr>
</tbody>
</table>

# 3.4 Metoden <span class="c42 c17 c52">update</span>

Denna del är den enklaste :-). Om vår <span class="c17">HasMap</span> har nyckeln “right” satt till <span class="c17">true</span> skall x-koordinaten öka med 5 px. På samma sätt skall x minska med 5 px om nyckeln “left” har värdet <span class="c17">true</span><span class="c12">.</span>

<table class="c18">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="c30">
<td class="c36"><p><span class="c4">public</span><span class="c3"> void update(){</span></p>
<p><span class="c5 c15">    </span><span class="c4 c15">if</span><span class="c5 c15">(keyDown.get(</span><span class="c5 c15 c10">"right"</span><span class="c3 c15">))</span></p>
<p><span class="c3 c15">        player.setX(player.getX() + 5);</span></p>
<p><span class="c5 c15">    </span><span class="c4 c15">if</span><span class="c5 c15">(keyDown.get(</span><span class="c5 c15 c10">"left"</span><span class="c3 c15">))</span></p>
<p><span class="c3 c15">        player.setX(player.getX() - 5);</span></p>
<p><span class="c5">}</span></p></td>
</tr>
</tbody>
</table>

<span style="overflow: hidden; display: inline-block; margin: 0.00px 0.00px; border: 0.00px solid #000000; transform: rotate(0.00rad) translateZ(0px); -webkit-transform: rotate(0.00rad) translateZ(0px); width: 21.00px; height: 20.00px;">![](../../.img/02-spelprogrammering-del-1/NEWTeoriSpelprogrammering1-2.png)</span>

<span class="c12">Programmet skall nu vara körklart. Du kan flytta bilden åt två olika håll med pil-tangenterna. I uppgifterna får ni möjlighet att utveckla spelet.</span>

<span class="c12"></span>

<span class="c12"></span>

<span class="c12"></span>

<span class="c12"></span>

<span class="c12"></span>

<div>

<span class="c12"></span>

</div>
