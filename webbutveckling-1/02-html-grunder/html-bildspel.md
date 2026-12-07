---
titel: HTML från grundstomme till sidstruktur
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
taggar: [html, semantik, dokumentstruktur]
---

# HTML från grundstomme till sidstruktur

_Webbutveckling 1 · Moment 2 · HTML-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Så är HTML uppbyggt

Skriv `<!doctype html>` först i filen så att webbläsaren använder standardläget. Lägg dokumentets titel och teckenkodning i `head`, sidans innehåll i `body` och ange språk med exempelvis `<html lang="sv">`. [HTML-standarden](https://html.spec.whatwg.org/multipage/syntax.html).

Starttaggen i `<p>Ett stycke text.</p>` öppnar elementet och sluttaggen avslutar det. `img`, `br` och `hr` är exempel på element som saknar sluttagg. `img` bäddar in en bild, `br` skapar en radbrytning inom ett textblock och `hr` anger ett tematiskt avbrott.

Attribut står i starttaggen och beskriver exempelvis vart en länk går. I `<a href="https://www.dn.se/">Dagens Nyheter</a>` är `href` länkens adress. En bild får sin sökväg från `src` och sin alternativa text från `alt`. Ange bildens bredd och höjd med `width` och `height` när proportionerna är kända. [HTML-standarden om bilder](https://html.spec.whatwg.org/multipage/embedded-content.html#the-img-element).

## Välj element efter innehåll

Använd `h1` för huvudrubriken och `h2` till `h6` för underrubriker efter nivå. Lägg centrala navigeringslänkar i `nav`, huvudinnehållet i `main` och sidfoten i `footer`. `div` kan gruppera innehåll när ett mer specifikt element saknas. [HTML-standarden om avsnitt](https://html.spec.whatwg.org/multipage/sections.html).

![Sidan har sidhuvud, navigering, huvudinnehåll och sidfot. Huvudinnehållet består av två artiklar och den första artikeln har en faktaruta.](../.img/02-html-grunder/html-grunder-artiklar.png)

Använd CSS för placering, mellanrum, färg och typografi.[^aldre] Döp filer och mappar efter innehållet, till exempel `sidor/om-klubben.html` och `bilder/klubblogotyp.png`. Använd indrag för att visa vilka element som ligger inuti andra.

## Läs mer

### Dokument

- [Grunderna i HTML](html-grunder.md) visar fler element och hur du kontrollerar ett dokument.
- [Teckenkodning på webben](teckenkodning.md) visar varför sidans kodning spelar roll.

### Kod och filer

- [Webbklubbens exempelsida](kod/semantisk-webbsida/index.html) visar dokumentets grundstomme, navigering och huvudinnehåll.

### Externa resurser

- [WHATWG:s elementindex](https://html.spec.whatwg.org/multipage/indices.html#elements-3) listar aktuella HTML-element och länkar till deras definitioner.

[^aldre]: Äldre HTML använde exempelvis `center` och `font` för formgivning. De är föråldrade. Använd en stilmall för motsvarande presentation.
