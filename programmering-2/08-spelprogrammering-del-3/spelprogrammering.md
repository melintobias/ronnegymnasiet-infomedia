---
titel: Grunderna i spelprogrammering del 3
kurs: programmering-2
moment: 08-spelprogrammering-del-3
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, kollisioner, rendering]
---

# Grunderna i spelprogrammering del 3

_Programmering 2 · Moment 8 · Spelprogrammering del 3 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Utgå från spelet och spelloopen i [moment 6](../06-spelprogrammering-del-2/README.md). Du lägger till en projektil, provar rektangelbaserad kollisionskontroll och ritar text ovanpå figurerna.

Exempel som du bör testa själv är markerade med 🛠️.

## Förbered Entity

Lägg till ett privat fält `active` som börjar på `true`, med metoderna `isActive()` och `setActive(boolean active)`. Behåll de befintliga metoderna för position. Lägg också till `getWidth()` och `getHeight()` om du saknar dem. De returnerar `image.getWidth(null)` respektive `image.getHeight(null)`.

## Lägg till en projektil

Lägg bildresursen 💻 [missile.png](../02-spelprogrammering-del-1/kod/graphics/missile.png) i samma resursmapp som skeppets bild. Läs in den en gång vid starten, på samma sätt som skeppets bild. Lägg till klassen nedan. Med `dy = -1` rör sig projektilen uppåt, eftersom y-koordinaten växer nedåt på skärmen.

```java
import java.awt.Image;

public class MissileEntity extends Entity {
    public MissileEntity(Image image, double xPos, double yPos, int speed) {
        super(image, xPos, yPos, speed);
        dy = -1;
    }

    @Override
    public void move(long deltaTime) {
        double seconds = deltaTime / 1_000_000_000.0;
        yPos += dy * speed * seconds;
    }
}
```

Lägg till ett privat fält `missile` av typen `MissileEntity` i `ShipEntity`. Låt `getMissile()` returnera referensen. Lägg sedan till den här metoden i klassen. Importera `java.awt.Image` om importen saknas. Metoden skapar bara en ny projektil när den föregående har försvunnit.

```java
public boolean tryToFire(Image missileImage) {
    if (missile != null && missile.isActive()) {
        return false;
    }

    double missileX = getX() + (getWidth() - missileImage.getWidth(null)) / 2.0;
    double missileY = getY() - missileImage.getHeight(null);
    missile = new MissileEntity(missileImage, missileX, missileY, 90);
    return true;
}
```

I skeppets `move` anropar du även projektilens `move` när den finns och är aktiv. Åsidosätt `draw` i `ShipEntity`. Rita projektilen under samma villkor och anropa `super.draw(g)` för att rita skeppet. Då följer projektilen med när hela listan med figurer ritas.

Lägg till en `volatile`-flagga för mellanslag på samma sätt som för piltangenterna. Vid varje uppdatering kan du anropa `tryToFire` om flaggan är satt. Om `missile.getY() + missile.getHeight() <= 0` ligger projektilen helt ovanför bilden och kan markeras som inaktiv.

## Upptäck kollisioner 🛠️

En omslutande rektangel har samma position och storlek som figurens bild. Två figurer räknas som träffade när deras rektanglar överlappar. Om de bara nuddar varandra längs en kant finns ingen gemensam yta. Metoden kontrollerar hela bildrektangeln, inklusive genomskinliga hörn.[^rektangel]

Lägg till metoderna i `Entity` och importera `java.awt.Rectangle`. Rektangeln beräknas från figurens aktuella läge, så du behöver inte hålla en separat position uppdaterad.[^position]

```java
public Rectangle getRectangle() {
    return new Rectangle((int) getX(), (int) getY(), getWidth(), getHeight());
}

public boolean collision(Entity other) {
    return getRectangle().intersects(other.getRectangle());
}
```

Gör kollisionskontrollen efter att figurerna förflyttats. Här är ordningen för en lista med skeppet och de fallande figurerna.

1. Hämta projektilen från skeppet. Kör kontrollen bara om projektilen finns och är aktiv.
2. Jämför projektilen med varje aktiv `AlienEntity`. Hoppa över skeppet.
3. Vid första träffen markerar du både projektilen och figuren som inaktiva och avbryter genomgången av listan.
4. Ta bort inaktiva figurer ur listan efter genomgången. Projektilen hanteras via skeppet.

Prova att flytta två figurer så att deras rektanglar först är åtskilda, sedan delar en kant och slutligen överlappar. Det sista fallet ska ge en träff.

### Förbättringar av spelet

Filmen 🎞️ [Objektorienterad spelprogrammering, del 8](https://youtu.be/AoYw5kXX7qY) visar två förbättringar av spelet:

- en `ArrayList` i stället för en vanlig array för spelfigurerna
- kollisionshanteringen flyttas till klassen för spelfigurer.

Båda förbättringarna finns redan i spelet. Listan `spriteList` från moment 6 är en `ArrayList`, och metoden `collision` ligger i `Entity`.[^entity]

## Rita text på spelplanen

Ladda 💻 [Atkinson Hyperlegible Regular](https://github.com/google/fonts/blob/main/ofl/atkinsonhyperlegible/AtkinsonHyperlegible-Regular.ttf) och lägg filen i resursmappen under `/spel3/AtkinsonHyperlegible-Regular.ttf`. Läs typsnittet en gång när spelet startar.[^typsnitt]

Lägg till metoden nedan i `GameMain`. Den behöver `java.awt.Font`, `java.awt.FontFormatException`, `java.io.IOException` och `java.io.InputStream`. Låt anroparen hantera eller vidarebefordra undantagen.

```java
private static Font loadFont() throws IOException, FontFormatException {
    try (InputStream input = GameMain.class.getResourceAsStream(
            "/spel3/AtkinsonHyperlegible-Regular.ttf")) {
        if (input == null) {
            throw new IOException("Typsnittet Atkinson Hyperlegible saknas.");
        }
        return Font.createFont(Font.TRUETYPE_FONT, input).deriveFont(32f);
    }
}
```

Skapa ett `TxtContainer`-objekt, till exempel med texten `"Rymdpatrull"`, positionen `(10, 32)`, typsnittet och `Color.GREEN`. Vid rendering kan du använda en lista av typen `Drawable` för både text och spelfigurer. Ett annat sätt är att rita dem i två pass med spelbibliotekets bakre buffert. Spara textobjektet i fältet `message` och använd samma `spriteList` som i uppgifterna för moment 6.

```java
private void render() {
    gameScreen.beginRender();
    gameScreen.openRender(spriteList);
    gameScreen.openRender(message);
    gameScreen.show();
}
```

`beginRender` förbereder nästa bild. Anropen till `openRender` ritar figurerna och sedan texten till samma buffert. `show` presenterar den färdiga bilden. Om du vill animera texten kan du ändra objektets koordinater i `update`.

## Utveckla ett spel

Nu har du verktygen för att göra enklare spel. Fortsättningen arbetar du med själv. Allt beror på hur du vill att ditt spel ska fungera.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Rectangle.intersects](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/Rectangle.html#intersects(java.awt.Rectangle)) beskriver när två rektanglar har en gemensam yta.
- 📖 [Font.createFont](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/Font.html#createFont(int,java.io.InputStream)) beskriver hur Java läser in en typsnittsfil från en ström.

[^rektangel]: En snabb figur kan passera en annan mellan två uppdateringar utan att rektanglarna överlappar vid de tidpunkter du testar. Prova små förflyttningar när du först testar kollisionslogiken.
[^position]: Originalet lagrade rektangeln i ett fält och flyttade den inför varje kontroll. Det här exemplet beräknar rektangeln när den behövs.
[^typsnitt]: Atkinson Hyperlegible ersätter originalets Droid Lover. Ersättaren har en dokumenterad 💻 [SIL Open Font License](https://github.com/google/fonts/blob/main/ofl/atkinsonhyperlegible/OFL.txt). Inläsning via ström fungerar även när typsnittet ligger i en JAR-fil.
[^entity]: Filmen kommer från en äldre version av materialet där spelfigurerna hette `Sprite` och låg i en vanlig array. Där var `collision` först en metod i `GameMain` som jämförde två figurer och flyttades sedan till `Sprite`. I Programmering 2 heter klassen `Entity`, och metoden jämför den egna figuren med en annan.
