---
titel: Mer om display och positionering
kurs: webbutveckling-1
moment: 03-css-grunder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [css, display, position, layout]
---

# Mer om display och positionering

_Webbutveckling 1 · Moment 3 · CSS-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## display

Egenskapen `display` avgör om ett element bildar ett eget block eller följer textraden. [MDN om display](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display).

| | `block` | `inline` | `inline-block` |
| --- | --- | --- | --- |
| Placering | På egen rad. Inget annat hamnar bredvid. | Följer textraden och tar bara upp innehållets plats. | Följer textraden men kan ges storlek. |
| `width` och `height` | Fungerar. | Fungerar inte.[^ersatt] | Fungerar. |
| Egen rad | Ja. | Nej. | Nej. |
| `margin` | Fungerar. | Bara vänster och höger påverkar placeringen. | Fungerar. |

Marginaler över och under påverkar alltså inte placeringen av ett vanligt inlineelement. Ge elementet `display: inline-block` om det behöver både följa textraden och ha mått eller marginaler på alla sidor. [MDN om margin](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin).

## position

Egenskapen `position` anger hur ett element placeras. Med alla värden utom `static` flyttar du elementet med `top`, `right`, `bottom` och `left`. [MDN om position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position).

| Värde | Kort beskrivning | Placering |
| --- | --- | --- |
| `static` | Standardvärdet. | Elementet placeras i det vanliga flödet. `top`, `right`, `bottom`, `left` och `z-index` har ingen effekt. |
| `relative` | Relativ förskjutning. | Elementet följer flödet men flyttas i förhållande till sin vanliga plats. `top`, `right`, `bottom`, `left` och `z-index` fungerar. |
| `absolute` | Tas ur flödet. | Elementet placeras i förhållande till närmaste förfader som har ett annat `position`-värde än `static`, ofta `relative`. Saknas en sådan förfader placeras det i förhållande till sidan.[^containing] |
| `fixed` | Låst mot fönstret. | Elementet placeras i förhållande till webbläsarfönstret och står kvar på samma ställe när besökaren rullar sidan. |
| `sticky` | Kombinerad. | Elementet följer med när sidan rullas tills det når en angiven gräns, till exempel `top: 0`. Där stannar det så länge dess förälder syns. |

Ett vanligt mönster är att ge en behållare `position: relative` och ett element i den `position: absolute`. Elementet kan då placeras exakt i behållaren, till exempel i ett hörn.

```css
.kort {
  position: relative;
}

.kort .etikett {
  position: absolute;
  top: 0;
  right: 0;
}
```

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Externa resurser

- [MDN om innehållande block](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block) förklarar vilket element som avgör placeringen för olika `position`-värden.

[^ersatt]: Undantaget är ersatta element (*replaced elements*) som `img`. De följer textraden men kan ändå ges bredd och höjd.
[^containing]: Mer exakt placeras elementet i förhållande till sitt innehållande block (*containing block*). Även vissa andra egenskaper, till exempel `transform`, kan göra en förfader till innehållande block för element med `absolute` eller `fixed`.
