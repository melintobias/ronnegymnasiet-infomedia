# Teoriuppgifter

1.  Vad är skillnaden mellan **protected** och **private**?

2.  Förklara begreppen\
    a\) Arv\
    b\) Överskuggning\
    c\) Abstrakta klasser\
    d\) Polymorfism\
    e\) Dynamisk bindning

3.  Förklara följande nyckelord i Java\
    a\) this\
    b\) super\
    c\) extends\
    d\) implements

# Praktiska uppgifter

### Uppgift 1

**Utgå från klassen *Person* i teorin.**

Skapa en ny klass ***Student*** som ärver från klassen Person.

Student skall ha, förutom de egenskaper som finns i Person.

**education** String\
**grade** int

Skapa åtkomst-metoder till grade.

Överskugga printInfo så att även grade och education skrivs ut.

Skapa en testklass som testar de nya metoderna i Student.

### Uppgift 2

**Uppgiften utgår från programmet *ShapeTest*** **och klassen *Shape* i teorin.**

Du skall nu skapa/ förändra klasserna Rectangle, Square och Circle så att dessa fungerar i ShapeTest. Detta bör vara enkelt då alla klasser finns i teorin.

### Uppgift 3

**Uppgiften utgår från uppgift 2 ovan.**

- Börja med att göra alla instansvariabler *private*, i klassen *Shape*.

- För att göra det möjligt att i efterhand ändra färg och position på figurer skall nu get- och set-metoder implementeras i klassen Shape. Detta görs enklast i Eclipse genom att välja ***Source/Generate Getters and Setters…***.

- Eftersom instansvariablerna blivit privata i *Shape* är dessa inte längre synliga i *Rectangle* och *Circle*. Detta gör att klasserna alstrar felmeddelanden. Åtgärda dessa fel. Tips använd dina get- och setmetoder som nu även tillhör *Rektangle* och *Circle*.

### Uppgift 4

**Uppgiften utgår från uppgift 3.**

- Skapa en klass ***Ellipse*** som ärver från *Shape* på samma sätt som de övrig geometriska figurerna. En ellips har två diametrar, en i x-led och en i y-led, till skillnad från cirkeln som bara har en diameter.\
  En förenklad formel för Ellipsens omkrets\
  O = $`\pi \cdot`$

- Nu skall *Circle* ärva från *Ellipse* på samma sätt som Square ärver från *Rectangle*. Det innebär att du får skriva om koden för *Circle*.

- Testa med att lägga in en ellips i array’en i programmet *ShapeTest*.

- Förklara hur Polymorfism och Dynamisk bindning kommer in i denna uppgift.

### Uppgift 5

Du skall nu skapa en abstrakt klass ***Entity***. Du kan med fördel utgå från den klassen du gjorde i ***MiniProjekt 1***. Klassen kommer sedan att användas i uppgift 6 om du väljer att göra den uppgiften.

***Kopiera ditt miniprojekt; så du inte förstör detta, och klistra in som nytt projekt.***

Klassen skall implementera gränssnittet ***Drawable*** eftersom den skall kunna renderas med en instans av ***GameScreen***.

#### Instansvariabler

|         |                |                            |
|---------|----------------|----------------------------|
| **Typ** | **Namn**       | **Funktion**               |
| Image   | img            | Bild på spelfigur          |
| double  | x              | Spelfigurens x-position    |
| double  | y              | Spelfigurens y-position    |
| int     | speed          | hastighet                  |
| int     | dx = 0, dy = 0 | rörelseriktning (-1, 0, 1) |
| boolean | active = true  | lever/död                  |

Entity-klassen skall ha följande metoder

<table style="width:96%;">
<colgroup>
<col style="width: 18%" />
<col style="width: 25%" />
<col style="width: 51%" />
</colgroup>
<tbody>
<tr>
<td><strong>Typ</strong></td>
<td><strong>Namn</strong></td>
<td><strong>Funktion</strong></td>
</tr>
<tr>
<td>Konstruktor</td>
<td colspan="2">Entity (Image image, double xPos, double yPos, int speed)</td>
</tr>
<tr>
<td>void</td>
<td>draw(graphics2D g)</td>
<td>Rita ut figuren, bilden, på en yta</td>
</tr>
<tr>
<td>abstract void</td>
<td>move();</td>
<td>Förflyttar bilden, ändrar x-, y-koordinat</td>
</tr>
<tr>
<td>void</td>
<td>setDirectionX(int dx)</td>
<td>Ändra rörelseriktningen i x-led e.g dx</td>
</tr>
<tr>
<td>void</td>
<td>setDirectionY(int dy)</td>
<td>Ändra rörelseriktningen i y-led e.g dy</td>
</tr>
<tr>
<td colspan="2">Åtkomstmetoder</td>
<td>x, y och active</td>
</tr>
</tbody>
</table>

### ↑ Uppgift 6

**Uppgiften utgår från uppgift 5.**

Börja med att hämta bilden [<u>ship.png</u>](https://drive.google.com/file/d/1sWIyo-O9s5rXzrRkcw7naNRmKpQNUXeE/view?usp=sharing) och lägg in den i "resources".

Skapa en klass ***ShipEntity*** som ärver från ***Entity*** med följande konstruktor

public ShipEntity (Image image, double xPos, double yPos, int speed)

Du måste nu skapa metoden ***move*** med nedanstående kod. Skapa nödvändiga åtkomstmetoder i Entity-klassen för beräkningen av x i move-metoden.

|                 |
|-----------------|
| x += dx\*speed; |

Förändra ditt spel så att ***player*** är en instans av klassen **<u>ShipEntity</u>** i stället.

För att förändra rörelseriktningen i x-led skall du nu istället anropa ***setDirectionX()***. Du skickar värdet

1 för höger

0 stå stilla

-1 för vänster

Vid varje uppdatering (update) skall move-metoden anropas.
