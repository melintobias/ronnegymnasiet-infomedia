---
titel: Gestaltning av gränssnitt
kurs: webbutveckling-2
moment: 01-modern-css
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [gestaltning, gestaltprinciper, typografi, färglära, responsiv-design, css]
licens: CC-BY-NC-SA-4.0
---

# Gestaltning av gränssnitt

_Webbutveckling 2 · Moment 1 · Modern CSS · Genomgång · [Tobias Melin](https://github.com/melintobias)_

I [genomgången av modern CSS](modern-css.md) lärde du dig att skriva strukturerade stilmallar. Här lär du dig att välja typsnitt, färger och layout och att motivera valen med teorierna bakom dem. Exemplen finns i 💻 [kodexemplet om gestaltning](kod/gestaltning/index.html). Öppna sidan i webbläsaren och läs 💻 [stilmallen](kod/gestaltning/style.css) medan du följer genomgången.

## Börja med syfte och användare

Om en design är bra beror på vem som ska använda den och till vad. Svara på tre frågor innan du väljer färger och typsnitt:

1. Vad ska besökaren kunna göra på sidan?
2. Vilka är besökarna, och i vilken situation använder de sidan?
3. Vad är viktigast på sidan, och vad är mindre viktigt?

En tidtabell läses ofta på en mobil, utomhus och i all hast. Då behövs stor text, hög kontrast och få val. En portfolio kan i stället låta bilderna ta plats. Skriv ner svaren. De är grunden när du motiverar dina val.

## Gestaltprinciper

_Gestaltprinciperna_ beskriver hur människor uppfattar enskilda delar som helheter. De flesta togs fram av gestaltpsykologer under första halvan av 1900-talet. Principen om gemensamt område har lagts till senare. I dag används de för att förklara varför en layout är lätt eller svår att överblicka.[^gestalt]

| Princip | Innebörd | Exempel i ett gränssnitt |
| --- | --- | --- |
| Närhet | Det som står nära varandra uppfattas som en grupp. | Etiketten står närmare sitt eget fält än fältet ovanför. |
| Likhet | Det som ser likadant ut uppfattas som samma slags sak. | Alla länkar har samma färg och understrykning. |
| Gemensamt område | Det som ligger inom samma yta uppfattas som en grupp. | Bild, rubrik och text ligger på samma kort. |
| Slutenhet | Ögat fyller i det som saknas i en form. | En halv bild vid skärmkanten visar att det går att bläddra vidare. |
| Figur och grund | Ögat skiljer ett föremål från bakgrunden. | En dialogruta ligger över en nedtonad sida. |

Bilden visar samma formulär två gånger. Till vänster är alla avstånd lika stora, så du måste läsa texten för att se vad som hör ihop. Till höger står varje etikett nära sitt fält, fälten är grupperade på egna ytor och huvudknappen skiljer sig från den andra knappen.

![Två formulär med fälten namn, e-post, gata och ort. Till vänster är avstånden jämna. Till höger ligger fälten i grupperna Kontakt och Adress, och knappen Spara är blå.](../.img/01-modern-css/gestaltning-formular.png)

I HTML-koden är grupperna `fieldset` med varsin `legend`. Gruppen syns alltså på skärmen och kan också läsas upp av en skärmläsare.[^fieldset]

## Visuell hierarki och rutnät

_Visuell hierarki_ är den ordning som ögat lägger märke till delarna i. Du styr den med storlek, kontrast, färg och avstånd.[^hierarki] Det viktigaste ska synas först. Om allt är stort och färgstarkt framträder ingenting.

Ett rutnät ger gemensamma linjer att ställa upp innehållet efter. Det hjälper ögat att jämföra och hitta. Skapa det med CSS Grid, och bestäm avstånden i förväg med en skala:

```css
:root {
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 1rem;
  --space-4: 2rem;
}
```

Litet avstånd inom en grupp och stort avstånd mellan grupper visar strukturen utan linjer och ramar. Det är närhetsprincipen i praktiken.

## Typografi

_Typografi_ handlar om hur text formges för att bli läsbar och förmedla rätt känsla.

- **Få typsnitt.** Ett typsnitt för brödtext och högst ett till för rubriker räcker långt. Typsnitt med seriffer, till exempel Georgia, har små klackar i bokstävernas ändar. Typsnitt utan seriffer, till exempel Verdana, saknar dem.
- **Tydlig skala.** Bestäm textstorlekarna i förväg. I exemplet ökar de tre första textstorlekarna med ungefär 25 procent per steg.
- **Lagom radlängd.** Ungefär 45–75 tecken per rad brukar vara bekvämt att läsa.[^radlangd] Skriv `max-width: 65ch`. Enheten `ch` är bredden på siffran 0 i det valda typsnittet, så måttet är ungefärligt.
- **Luftiga rader.** Ge brödtext `line-height: 1.5`. Rubriker kan ha tätare rader.
- **Vänsterställd text.** Marginaljusterad text får ojämna mellanrum mellan orden, som gör den svårare att läsa för en del.

De tre sista punkterna har stöd i tillgänglighetsriktlinjerna WCAG. Högst 80 tecken per rad, minst 1,5 i radavstånd och text utan marginaljustering är delar av ett kriterium på den högsta nivån, AAA.[^aaa]

## Färger

### Färgscheman

I en _färgcirkel_ ligger färgtonerna i en ring. Färgläran beskriver vilka toner som brukar fungera ihop utifrån deras plats i ringen.[^farg]

| Färgschema | Så väljs tonerna | Verkan |
| --- | --- | --- |
| Monokromt | En färgton i olika ljusa och mättade varianter. | Lugnt och sammanhållet. |
| Analogt | Toner intill varandra, till exempel blått och grönt. | Harmoniskt, med lite mer variation. |
| Komplementärt | Toner mitt emot varandra, till exempel blått och orange. | Stark kontrast mellan tonerna. |

I CSS kan du ange färger med `oklch()`. De tre värdena är ljushet, färgstyrka (kroma) och färgton i grader.[^oklch] Det gör det lätt att behålla tonen och bara ändra ljusheten:

```css
:root {
  --color-text: oklch(0.25 0.03 250);
  --color-surface: oklch(0.97 0.01 250);
  --color-primary: oklch(0.45 0.13 250);
  --color-accent: oklch(0.75 0.15 60);
}
```

Tre av färgerna har tonen 250, som är blå. Accentfärgen har tonen 60, som är orange och ligger nästan mitt emot. Spara accentfärgen till det som ska dra blicken till sig.

### Färger har ingen fast betydelse

Färger väcker associationer, men de varierar mellan kulturer och sammanhang.[^farg] Rött kan betyda fel i ett formulär men rea i en butik. Utgå därför från din målgrupp och testa på några personer. Låt aldrig färgen ensam bära informationen. Komplettera med text eller en symbol, till exempel ”Fel: ange en e-postadress”.[^enbart-farg]

### Kontrast

Vanlig text behöver ett kontrastförhållande på minst 4,5:1 mot bakgrunden. För stor text räcker 3:1. Det gäller även för kanter på formulärfält och andra delar som behövs för att förstå gränssnittet.[^kontrast]

| Färger i kodexemplet | Kontrast | Duger för vanlig text |
| --- | --- | --- |
| Text på yta | 14,7:1 | Ja |
| Vit text på grundfärgen | 7,4:1 | Ja |
| Vit text på accentfärgen | 2,3:1 | Nej |
| Mörk text på accentfärgen | 6,9:1 | Ja |

Även en genomarbetad design kan ha brister. I startmallen 💻 [css-egytalk](kod/css-egytalk/README.md) blir knappen grå när muspekaren hålls över den. Den vita texten får då bara kontrasten 3,9:1. Mät i webbläsarens utvecklarverktyg: markera elementet och klicka på färgrutan bredvid egenskapen `color`.

## Responsiv gestaltning

I Webbutveckling 1 bytte du layout med mediefrågor. De utgår från hela fönstrets bredd. Nu lägger du till två tekniker som gör att delarna själva anpassar sig.

### Storlekar som växer med fönstret

Funktionen `clamp()` tar ett minsta värde, ett önskat värde och ett största värde:[^clamp]

```css
h1 {
  font-size: clamp(1.953rem, 1.5rem + 2vw, 3.052rem);
}
```

Rubriken växer med fönstret men blir aldrig mindre än 1,953rem eller större än 3,052rem. Blanda alltid in `rem` i det mittersta värdet. Med enbart `vw` växer texten inte när användaren zoomar, och den ska gå att förstora till 200 procent.[^zoom]

### Komponenter som följer sin behållare

Ett kort kan ligga i en bred huvudspalt på en sida och i en smal sidospalt på en annan. Fönstret är lika brett i båda fallen, så en mediefråga hjälper inte. Med en _container query_ frågar du i stället hur bred behållaren är:[^container]

```css
.card-area {
  container-type: inline-size;
}

.card {
  display: grid;
  gap: var(--space-3);

  @container (min-width: 30rem) {
    grid-template-columns: 12rem 1fr;
  }
}
```

![Samma kort i två bredder. I den breda spalten ligger bilden till vänster om texten. I den smala spalten ligger bilden ovanför texten.](../.img/01-modern-css/gestaltning-kort.png)

Tänk igenom vad som ska hända med innehållet vid varje bredd: vad som flyttas, vad som blir större och vad som fortfarande är viktigast. Tryckytor ska vara minst 24 × 24 CSS-pixlar eller ha tillräckligt avstånd till varandra.[^tryckyta] Gör dem gärna större på pekskärmar.

## Motivera dina val

En motivering knyter ihop valet, teorin och användaren:

> Fälten för adress ligger på en egen yta. Enligt principen om gemensamt område uppfattas de då som en grupp. Det hjälper kunden, som ofta fyller i formuläret på mobilen, att se hur mycket som är kvar.

Jämför med ”Jag tycker att det är snyggt med en grå ruta”. Den meningen säger ingenting om hur formuläret fungerar för användaren.

Visa gärna två förslag för någon i målgruppen. Be personen lösa en uppgift och se var det tar stopp. En designidé är ett antagande tills någon har provat den.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Typography](https://web.dev/learn/design/typography): Ett avsnitt i Googles kurs om responsiv design, med exempel på radlängd och flytande textstorlekar.
- 🌐 [Using Color to Enhance Your Design](https://www.nngroup.com/articles/color-enhance-design/): En artikel om färgscheman och hur färger används i gränssnitt.

[^gestalt]: Nielsen Norman Group beskriver principerna med exempel från gränssnitt: 🌐 [närhet](https://www.nngroup.com/articles/gestalt-proximity/), 🌐 [likhet](https://www.nngroup.com/articles/gestalt-similarity/), 🌐 [gemensamt område](https://www.nngroup.com/articles/common-region/) och 🌐 [slutenhet](https://www.nngroup.com/articles/principle-closure/). Principen om figur och grund beskrivs av Interaction Design Foundation i 🌐 [Gestalt Principles](https://www.interaction-design.org/literature/topics/gestalt-principles).

[^fieldset]: MDN, 📖 [`<fieldset>`: The Field Set element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset).

[^hierarki]: Nielsen Norman Group, 🌐 [Visual Hierarchy in UX: Definition](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/).

[^radlangd]: Se 📖 [Typography](https://web.dev/learn/design/typography) på web.dev, som anger 45–75 tecken och 66 tecken som idealt.

[^aaa]: W3C, 📖 [WCAG 2.2, kriterium 1.4.8 Visual Presentation](https://www.w3.org/TR/WCAG22/#visual-presentation). Nivån AA, som brukar krävas enligt lag, ställer inte de kraven.

[^farg]: Nielsen Norman Group, 🌐 [Using Color to Enhance Your Design](https://www.nngroup.com/articles/color-enhance-design/).

[^oklch]: MDN, 📖 [`oklch()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/oklch).

[^enbart-farg]: W3C, 📖 [WCAG 2.2, kriterium 1.4.1 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color).

[^kontrast]: W3C, 📖 [WCAG 2.2, kriterium 1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum) och 📖 [kriterium 1.4.11 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast). Stor text är minst 18 punkter (24 CSS-pixlar), eller minst 14 punkter (cirka 18,7 CSS-pixlar) om den är fet.

[^clamp]: MDN, 📖 [`clamp()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/clamp).

[^zoom]: W3C, 📖 [WCAG 2.2, kriterium 1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text).

[^container]: MDN, 📖 [CSS container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries).

[^tryckyta]: W3C, 📖 [WCAG 2.2, kriterium 2.5.8 Target Size (Minimum)](https://www.w3.org/TR/WCAG22/#target-size-minimum). Kriteriet har några undantag, till exempel länkar i löpande text.
