---
titel: GUI med Java i korthet
kurs: programmering-1
moment: 08-grafiskt-anvandargranssnitt
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, gui, swing, windowbuilder]
---

# GUI med Java i korthet

_Programmering 1 · Moment 8 · Grafiskt användargränssnitt · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](grafiskt-anvandargranssnitt.md).

## GUI med Swing

GUI står för graphical user interface, grafiskt användargränssnitt. Swing är ett bibliotek med grafiska komponenter och behållare, och varje komponent och behållare är en klass. Se [GUI med Swing](grafiskt-anvandargranssnitt.md#gui-med-swing).

```java
JFrame myFrame = new JFrame("Mitt fönster");
```

| Komponent | Klass | Funktion |
| --- | --- | --- |
| Knapp | `JButton` | Startar en händelse. |
| Etikett | `JLabel` | Visar text. |
| Textfält | `JTextField` | Läser in text från användaren. |

## WindowBuilder

I WindowBuilder bygger du gränssnittet genom att dra komponenter till fönstret. Se [Layout med WindowBuilder](grafiskt-anvandargranssnitt.md#layout-med-windowbuilder).

![Designläget i WindowBuilder med komponentlistan, egenskaperna, paletten och fönstrets layout.](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-arbetsytor.png)

## Miniräknaren

Miniräknaren har en `BorderLayout`. Displayen ligger i den övre ytan, `NORTH`, och knapparna i en `JPanel` med `GridBagLayout`, `ButtonPanel`, i mittenytan, `CENTER`. Se [exemplet med miniräknaren](grafiskt-anvandargranssnitt.md#exempel-miniräknare).

![En miniräknare med en display som visar 0 och knappar för siffrorna, de fyra räknesätten, decimaltecken, AC, +/− och likhetstecken.](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-kalkylator.png)

| Knapp | Namn (Variable) |
| --- | --- |
| 0–9 | `b_0`–`b_9` |
| + | `b_add` |
| − | `b_sub` |
| x | `b_mult` |
| / | `b_div` |
| = | `b_equal` |
| . | `b_dot` |
| +/− | `b_sign` |
| AC | `b_AC` |

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).
