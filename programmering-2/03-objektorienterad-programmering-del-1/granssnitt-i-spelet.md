---
titel: Gränssnitt i spelet
kurs: programmering-2
moment: 03-objektorienterad-programmering-del-1
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, gränssnitt, polymorfism]
licens: CC-BY-NC-SA-4.0
---

# Gränssnitt i spelet

_Programmering 2 · Moment 3 · Objektorienterad programmering del 1 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Från objekt till bild

Spelbibliotekets `GameScreen` öppnar ett fönster med en rityta. Gränssnittet `Drawable` anger att ett objekt kan rita sig med metoden `draw(Graphics2D g)`. När du skickar objektet till `render` ger biblioteket objektet tillgång till ritytans grafikkontext. För en `ImgContainer` ritar `draw` ut den lagrade bilden på objektets koordinater.

Använd samma projekt och bildresurs som i [moment 2](../02-spelprogrammering-del-1/spelprogrammering.md). Spara programmet i `DrawableExample.java`.

```java
import se.egy.graphics.Drawable;
import se.egy.graphics.GameScreen;
import se.egy.graphics.ImgContainer;

public class DrawableExample {
    public static void main(String[] args) {
        GameScreen screen = new GameScreen("Spelfigur", 800, 600, false);
        Drawable player = new ImgContainer(20, 30, "playerImg.png");
        screen.render(player);
    }
}
```

Variabeln `player` har typen `Drawable`. Vid körning använder objektet sin egen implementation av `draw`. En rektangel som också implementerar `Drawable` kan skickas till samma metod och ritas på sitt eget sätt. Det är ett exempel på polymorfism.

## Överlagring av render

`GameScreen` har flera metoder med namnet `render`. Kompilatorn väljer överlagring utifrån vilka argument du anger.[^overlagring]

| Anrop | Vad ritas? |
| --- | --- |
| `render(Drawable)` | Ett objekt som kan rita sig. |
| `render(Drawable[])` | Objekten i en array. |
| `render(Collection<? extends Drawable>)` | Objekten i en samling, exempelvis i en `ArrayList<ImgContainer>`. |
| `render(Image, int, int)` | En bild på de angivna x- och y-koordinaterna. |

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [Exemplet med rektanglar](objektorienterad-programmering.md#praktiskt-exempel-med-gränssnitt) visar hur en egen klass implementerar `Drawable` och hur flera objekt kan ritas tillsammans.

[^overlagring]: Reglerna för överlagring finns i 📖 [Java Language Specification, §8.4.9](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.9).
