---
titel: Spelkartor med TileMap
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
taggar: [java, spelprogrammering, kollisioner]
licens: CC-BY-NC-SA-4.0
---

# Spelkartor med TileMap

_Programmering 2 · Moment 8 · Spelprogrammering del 3 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Med `TileMap` delar du upp spelplanen i ett rutnät. Om varje ruta är 32 × 32 pixlar blir en spelplan med 20 kolumner och 12 rader 640 × 384 pixlar. Varje ruta har ett värde som styr vad som ritas där och som du kan använda för att avgöra om en figur får gå in i rutan.

## Kartfilen

Första raden anger antalet kolumner och andra raden antalet rader. Därefter följer en textrad per rad i kartan, med ett hexadecimalt värde per ruta. Skilj värdena åt med mellanslag. Den här kartan har fyra kolumner och tre rader.

```text
4
3
6 6 6 6
6 5 A 6
6 6 6 6
```

Det första värdet på varje rad hör till vänster kolumn. `A` betyder 10 i det decimala talsystemet.

## Färger och bilder

Rutans värde anger ett index i en array med färger eller bilder. Arrayens första plats har index 0. I standardpaletten är 0 svart, 5 grön, 6 blå, `A` rosa och `B` cyan. Hela paletten har 16 platser. Platserna `D` till `F` är genomskinliga.

Med en array med bilder väljer rutvärdet i stället vilken bild som ska ritas. Du kan läsa in en fil per bild som i `TestMap_2` eller samla rutorna i en enda bild. `ImageTools.slice` delar upp bilden och returnerar en array med en bild per ruta. I `TestMap_3` skickar du in den sammansatta bilden, antalet kolumner, antalet rader och storleken på mellanrummet mellan bilderna.

Med fler än 16 bilder behöver värden från index 16 och uppåt minst två hexadecimala siffror. Om arrayen till exempel har 20 bilder motsvarar index 16 värdet `10` i kartfilen, och den sista bilden har värdet `13`. Två hexadecimala siffror räcker för index 0–255 (`00`–`FF`).

## Kollisioner med kartan

Beräkna först figurens tänkta position. Kontrollera sedan vilka rutor figuren skulle täcka. I följande pseudokod betyder värdet 5 gångbar mark.

```text
beräkna figurens nya position
om positionen ligger inom kartan:
    hämta rutorna som figuren skulle täcka
    om alla rutorna har värdet 5:
        flytta figuren till den nya positionen
```

För en kvadratisk figur kan du hämta rutorna vid hörnen med `getTilesFromSquare(x, y, sida)`. Metoden returnerar fyra `Tile`-objekt, med början i övre vänstra hörnet och sedan medurs. Läs rutvärdet i fältet `VALUE`. Du kan också fråga efter värdet vid en viss pixel med `getTileFromPx(x, y)`.

Det räcker att kontrollera hörnen på en figur som är högst en ruta bred och en ruta hög. Om figuren är större behöver du även testa rutorna mellan hörnen. Håll rörelsen per uppdatering tillräckligt liten för att figuren inte ska kunna hoppa över en blockerande ruta.

## Ändra kartan

Med `setTile(kolumn, rad, värde)` ändrar du en ruta utifrån dess position i rutnätet. Med `setTileFromPx(x, y, värde)` ändrar du den ruta som innehåller pixelpositionen. Du kan till exempel byta värdet på en stängd dörr till värdet för gångbar mark när spelaren öppnar dörren.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- 💻 [TileMap](../02-spelprogrammering-del-1/kod/graphics/doc/se/egy/graphics/TileMap.html) dokumenterar kartans metoder.
- 💻 [ImageTools](../02-spelprogrammering-del-1/kod/graphics/doc/se/egy/graphics/ImageTools.html) dokumenterar hur en sammansatt bild delas upp.

### Kod och filer

- 💻 [TileMap-exemplen](../02-spelprogrammering-del-1/kod/graphics/examples/tilemap/) visar kartor med standardfärger, egna färger och bilder.
