# Teoriuppgifter

1.  Vad är en **klass**?

2.  Vad är ett **objekt**?

3.  Vad menas med att man skapar en **instans av en klass**?

4.  Vad kallas en variabel som tillhör en klass?

5.  Vad är skillnaden mellan **public** och **private**?

6.  Vad är och gör en **konstruktor**?

7.  Vad innebär det att man deklarerar något med **static**?

8.  Varför använder man **set-** och **getmetoder** (åtkomstmetoder)?

9.  Vad är ett gränssnitt?

10. Förklara följande nyckelord i Java\
    a\) this\
    b\) implements

11. **Försök** förklara polymorfism utifrån uppgift 5 nedan. Använd google för att hitta svaret. ***Ej obligatoriskt att svara på denna uppgift***.

# Praktiska uppgifter

### Uppgift 1

**Uppgiften utgår från klassen *Physics* i avsnitt 3 (sist)**

- Utvidga klassen med metoder för ohms-lag, 3 st.

- Skapa även kommentarer som följer javadoc-standarden[^1], på samma sätt som jag gjort.

- Skapa en dokumentation över klassen. I Eclipse väljer man ***Project/Generate Javadoc…***

- Skriv en testklass som testar de olika metoderna.

**Uppgifterna nedan utgår från programmen och klassen *Rectangle* i avsnitt 2 och 3.**

### Uppgift 2

Ändra så att Rectangles konstruktor får nedanstående utseende.

|  |
|----|
| **public** Rectangle(int width, int height, int xPos, int yPos, Color color) |

Nu kommer ett antal fel uppkomma som du ska fixa-till.

### Uppgift 3

Skapa 5 st olika rektanglar som sparas i en array. Dessa skall renderas med ***GameScreen***.

Klassen Rectangle måste m.a.o. implementera gränssnittet ***Drawable*** och då även metoden **draw**. Se teorin!

För att rendera **EN** rektangel fungerar nedanstående kod. Förutsatt att klassen ***Rectangel*** är korrekt skriven.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> RectangleTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(<strong>String</strong>[] args) {</p>
<p>GameScreen gs = <strong>new</strong> GameScreen("Rektanglar", 800, 600, <strong>false</strong>);</p>
<p>Rectangle rect = <strong>new</strong> Rectangle(100,300,50,70, Color.green);</p>
<p>gs.render(rect);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

OBS! Klassen ***GameScreen*** har även en metod ***render*** som tar emot en ***array*** eller ***ArrayList*** av ***Drawable***.

### Uppgift 4

Samma uppgift som ovan med skillnaden att du skall skapa en klass ***Circle***.

Du skall rendera 4 cirklar på GameScreens spelyta.

För att rendera en cirkel använder man

|                                  |
|:---------------------------------|
| g.fillOval(x, y, width, height); |

Tänk på att width och height är lika stora för en cirkel, radien.

### ↗Uppgift 5

Här skall du testa på en annan variant av ***polymorfism***. Vi skall lagra både cirklar och rektanglar i en och samma array med typen ***Drawable***. Detta är möjligt eftersom båda klasserna implementerat Drawable.

Arrayen

|                                                  |
|--------------------------------------------------|
| Drawable\[\] shapeArray = **new** Drawable\[4\]; |

Detta kommer få till följd att endast metoden draw kommer kunna anropas då vi hanterar objekten i arrayen. Detta beror på att gränssnittet ***Drawable*** endast har deklarerat denna metod, se teorin och hur interface:t ser ut.

Skapa två cirklar och två rektanglar i arrayen. Dessa skall nu renderas.

### ↗Uppgift 6

**Denna uppgift bygger vidare på uppgift 3.**

Skapa set- och get-metoder för rektangelns x- och y-position.

Lägg in en fördröjning på 2 sekunder efter renderingen av rektanglarna i RectangleTest.

Byt därefter positionen på en av rektanglarna och rendera på nytt.

En fördröjning på 2000 ms kan skapas med koden

|  |
|----|
| **try**{ Thread.*sleep*(2000);}**catch**(Exception e){}; // pausar i 2000 ms = 2 s |

[^1]: [<u>https://en.wikipedia.org/wiki/Javadoc</u>](https://en.wikipedia.org/wiki/Javadoc)
