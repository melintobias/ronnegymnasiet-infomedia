---
titel: Teckenkodning på webben
kurs: webbutveckling-1
moment: 02-html-grunder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [teckenkodning, unicode, utf-8]
---

# Teckenkodning på webben

_Webbutveckling 1 · Moment 2 · HTML-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

En teckenkodning anger hur text representeras som byte. I UTF-8 kodas bokstaven **Z** som en byte. Samma byte kan skrivas `01011010` med binära siffror, `5A` hexadecimalt eller `90` decimalt.

## Fyra kodningar

| Kodning | Egenskaper |
| --- | --- |
| ASCII | 128 möjliga värden med sju bitar, bland annat engelska bokstäver, siffror och styrtecken. |
| ISO-8859-1 | En byte per kodposition. Innehåller västeuropeiska bokstäver som å, ä och ö. Eurotecknet saknas. |
| Windows-1252 | En byte per kodposition. Många värden motsvarar ISO-8859-1. Vissa byte står för andra tecken, exempelvis `85` hexadecimalt för ellipstecknet. |
| UTF-8 | En till fyra byte per Unicode-kodpunkt. Värdena för ASCII är desamma som i UTF-8. |

Använd UTF-8 i nya HTML-dokument. Spara filen i UTF-8 och skriv `<meta charset="utf-8">` tidigt i `head`. [WHATWG:s kodningsstandard](https://encoding.spec.whatwg.org/) och [HTML-standarden om kodning](https://html.spec.whatwg.org/multipage/semantics.html#charset).

## När fel kodning används

| Tecken | UTF-8 i hexadecimala byte | Samma byte lästa som Windows-1252 |
| --- | --- | --- |
| Z | `5A` | Z |
| Ä | `C3 84` | Ã„ |
| Å | `C3 85` | Ã… |
| € | `E2 82 AC` | â‚¬ |

Om en sida visar **Ã…** där du väntar dig **Å** kan programmet ha läst UTF-8 som Windows-1252. Kontrollera filens sparade kodning och vad servern och HTML-dokumentet anger. Webbläsare behandlar etiketten `iso-8859-1` som Windows-1252 av kompatibilitetsskäl. [Etiketter i WHATWG:s kodningsstandard](https://encoding.spec.whatwg.org/#names-and-labels).

## Läs mer

### Dokument

- [Grunderna i HTML](html-grunder.md) visar var du anger kodningen i ett fullständigt HTML-dokument.
