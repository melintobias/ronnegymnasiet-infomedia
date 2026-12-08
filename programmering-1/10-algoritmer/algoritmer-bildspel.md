---
titel: Algoritmer i korthet
kurs: programmering-1
moment: 10-algoritmer
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [algoritmer, pseudokod, linjär sökning, binär sökning]
---

# Algoritmer i korthet

_Programmering 1 · Moment 10 · Algoritmer · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

En algoritm är en följd av tydliga steg som löser en uppgift, ungefär som ett recept. Du kan beskriva stegen med pseudokod eller rita dem som ett flödesschema.

## Medelvärde

För en array med minst ett tal börjar du med summan 0. Lägg till ett tal i taget och dividera sedan summan med antalet tal. Med arrayen `[2, 4, 9]` blir summan 15 och medelvärdet 5. I [exemplet med medelvärde](algoritmer.md#exempel-medelvärde) visas samma steg som pseudokod, flödesschema och Java.

## Linjär sökning

Börja på index 0 och jämför ett tal i taget med det sökta värdet. Returnera index för den första träffen, eller −1 om värdet saknas. Arrayerna kan vara osorterade. Se [linjär sökning i genomgången](algoritmer.md#linjär-sökning).

~~~text
linearSearch(value, array)
    for i = 0 till array.length - 1
        if array[i] == value
            return i
    return -1
~~~

## Binär sökning

Talen måste vara sorterade i stigande ordning. Jämför det sökta värdet med talet i mitten av det aktuella intervallet. Vid träff returnerar du mittindex. Om värdet är större än mittentalet söker du vidare till höger. Om värdet är mindre söker du vidare till vänster.

I originalets exempel söker vi efter 12 bland nio sorterade tal.

| Indexintervall | Mittindex | Tal på mittindex | Nästa steg |
| --- | ---: | ---: | --- |
| 0–8 | 4 | 19 | Sök på index 0–3. |
| 0–3 | 1 | 7 | Sök på index 2–3. |
| 2–3 | 2 | 10 | Sök på index 3. |
| 3–3 | 3 | 12 | Returnera 3. |

Om det vänstra indexet blir större än det högra är intervallet tomt. Returnera då −1.[^stopp] Kontrollera intervallet före jämförelsen så att algoritmen också fungerar för en tom array. Se [binär sökning steg för steg](algoritmer.md#binär-sökning-steg-för-steg).

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Externa resurser

- [Algoritm i IT-ord](https://it-ord.computersweden.se/ord/algoritm/) förklarar begreppet med exempel.
- [Javas dokumentation för Arrays.binarySearch](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html#binarySearch(int%5B%5D,int)) beskriver bibliotekets binära sökning. Metoden använder ett negativt returvärde som kodar insättningspunkten när värdet saknas.

[^stopp]: Originalbildspelet kontrollerade om intervallet bestod av en enda position först efter jämförelsen. Genom att kontrollera om intervallet är tomt före jämförelsen undviker du att läsa från en tom array.
