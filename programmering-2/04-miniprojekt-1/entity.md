---
titel: Entity – en klass för spelfigurer
kurs: programmering-2
moment: 04-miniprojekt-1
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, objektorientering, gränssnitt]
---

# Entity – en klass för spelfigurer

_Programmering 2 · Moment 4 · Miniprojekt 1 · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bygg vidare på spelet från [Spelprogrammering del 1](../02-spelprogrammering-del-1/README.md) och använd det du lärde dig om gränssnitt i [moment 3](../03-objektorienterad-programmering-del-1/README.md). Du ska ersätta spelbibliotekets `ImgContainer` med en egen klass och behålla spelets beteende.

## Förbered projektet

Kopiera spelprojektet från moment 2 och ge kopian ett nytt namn. Behåll spelbiblioteket och bildresurserna. Kör kopian innan du börjar så att du kan jämföra beteendet efter ändringen.

## Skapa klassen Entity

Låt `Entity` implementera `se.egy.graphics.Drawable` och lagra följande i privata instansfält.

| Typ | Fält | Innehåll |
| --- | --- | --- |
| `Image` | `img` | Bilden som ska visas. |
| `double` | `x` | Figurens x-position. |
| `double` | `y` | Figurens y-position. |

Skriv en konstruktor som tar emot `Image img, int x, int y` och sparar värdena i fälten. Skriv också `getX`, `setX`, `getY` och `setY`. Använd `double` i åtkomstmetoderna så att positionerna kan innehålla bråkdelar av en pixel.

Implementera `draw(Graphics2D g)` och märk metoden med `@Override`. Anropa `g.drawImage(img, (int) x, (int) y, null)` för att rita figuren. Omvandlingen till `int` sker vid ritningen, så de lagrade koordinaterna kan fortfarande innehålla decimaler.

## Använd Entity i spelet

Byt typen på fältet `player` i `Game.java` till `Entity`. Lägg projektets `playerImg.png` i undermappen `miniprojekt` i resursmappen. Då skiljer sig sökvägen från den bild med samma namn som redan finns i spelbiblioteket. Ersätt inläsningen av spelarens bild i `loadImages` med följande kod. Behåll metodens övriga kod, till exempel bakgrundsbilden från [uppgift 3](../02-spelprogrammering-del-1/uppgifter.md#uppgift-3) i moment 2. Lägg till importerna bland klassens andra importer.[^bild]

```java
import java.awt.Image;
import java.io.IOException;
import java.net.URL;

import javax.imageio.ImageIO;
```

```java
public void loadImages() {
    URL resource = Game.class.getResource("/miniprojekt/playerImg.png");
    if (resource == null) {
        throw new IllegalStateException("Bildresursen miniprojekt/playerImg.png saknas.");
    }

    try {
        Image image = ImageIO.read(resource);
        if (image == null) {
            throw new IllegalStateException("Bildformatet för playerImg.png kunde inte läsas.");
        }
        player = new Entity(image, 384, 284);
    } catch (IOException e) {
        throw new IllegalStateException("Kunde inte läsa playerImg.png.", e);
    }

    // Behåll övrig kod från moment 2 här, till exempel anropet av setBackground.
}
```

Behåll renderingen via `GameScreen`. Anpassa de anrop som använder funktioner från `ImgContainer`. Om spelet använder bildens bredd och höjd för att stoppa figuren vid fönstrets kanter behöver `Entity` också ge tillgång till måtten. Kör spelet och kontrollera att bilden visas, att tangentstyrningen fungerar och att figuren beter sig som före bytet.

## Muntlig redovisning

Visa var i din kod du använder instansfält, konstruktor, `this` och åtkomstmetoder. Förklara skillnaden mellan klassen `Entity` och objektet som `player` refererar till. Beskriv hur `Drawable` gör att `GameScreen` kan rita både en `Entity` och andra objekt som implementerar samma gränssnitt. Följ ett exempel från tangenttryckning till uppdaterad position och ny rendering.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Class.getResource](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Class.html#getResource(java.lang.String)) beskriver hur Java hittar en resurs och vad ett inledande snedstreck betyder.
- 📖 [ImageIO.read](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/javax/imageio/ImageIO.html#read(java.net.URL)) beskriver hur du läser in en bild och hanterar läsfel.

[^bild]: Originalet läste in bilden med `ImageIcon`. Exemplet använder `ImageIO` för att kunna ge ett tydligt felmeddelande om bildfilen saknas, har okänt format eller inte kan läsas.
