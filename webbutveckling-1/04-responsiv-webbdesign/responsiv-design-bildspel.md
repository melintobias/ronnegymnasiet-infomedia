---
titel: Responsiv design med rutnät och media queries
kurs: webbutveckling-1
moment: 04-responsiv-webbdesign
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [css, responsiv-design, css-grid, media-queries, mobile-first]
---

# Responsiv design med rutnät och media queries

_Webbutveckling 1 · Moment 4 · Responsiv webbdesign · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Responsiv webbdesign innebär att en webbplats visas tydligt oavsett vilken skärm eller webbläsare besökaren använder. Sidan ska fungera på mobil, surfplatta och dator utan att funktionen eller användbarheten försämras nämnvärt. [MDN om responsiv design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design).

## Exempel på responsiv design

Samma sida får olika layout på mobil, surfplatta och dator. Exemplet byggs steg för steg i [genomgången](responsiv-webbdesign.md#responsiv-design-genom-ett-exempel).

![Mobilvyn. Sidhuvudet har en menyknapp och alla sektioner ligger under varandra.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-mobil.png)

![Surfplattevyn. Menyn ligger vågrätt under rubriken och sektionerna ligger två och två.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-surfplatta.png)

![Datorvyn. Sektionerna har olika bredd och den grå sektionen sträcker sig över två rader.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-dator.png)

## Flytande rutnät

Ett flytande rutnät (*fluid grid*) delar in sidan i lika breda kolumner, ofta 12. Sidans delar tar upp olika många kolumner beroende på skärmens bredd.

| Skärmbredd | Typ av skärm | Sektion 1 | Sektion 2 |
| --- | --- | --- | --- |
| under 768 px | mobil (grundläge) | 12 kolumner | 12 kolumner, under sektion 1 |
| minst 768 px | surfplatta eller större | 4 kolumner | 8 kolumner |
| minst 980 px | dator | 3 kolumner | 9 kolumner |

## Designa med kolumner

Skissa sidan på ett rutnät innan du kodar. Bestäm hur många kolumner varje del ska ta upp på varje skärmtyp.

![Handritad skiss på ett rutnät med tolv kolumner. Överst finns ett brett textfält med en bild och en mindre ruta. Därunder ligger sex lika stora bildrutor bredvid varandra. Längst ned finns en stor bild, ett textfält och två mindre rutor med text och bild.](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-skiss.jpg)

## Mobile first och desktop first

Med **mobile first** gör du först webbplatsens disposition och design för mobilen. En liten skärm tvingar dig att bestämma vad som är viktigast. Resultatet blir ofta en renare och mer användbar design. Det är lättare att bygga ut en mobil design till en större skärm än att krympa en design för datorn till en mobil.

Med **desktop first** utgår du från stora skärmar. Alla anser inte att mobile first alltid är bäst. Desktop first kan till exempel passa när du vill pröva en mer kreativ design för stora skärmar.

## Första steget: viewport

Utan särskild instruktion visar många mobiler sidan i ett virtuellt fönster som är bredare än skärmen och förminskar sedan resultatet. Texten blir mycket liten och media queries för smala skärmar slår aldrig till. Lägg därför till taggen nedan i `head`. [MDN om viewport](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport).

```html
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1" />
</head>
```

## Kolumner med CSS Grid

`main` blir ett rutnät med 6 lika breda kolumner. På mobilen tar varje sektion upp hela bredden om inget annat anges.

```css
main {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  grid-auto-rows: minmax(10rem, auto);
  gap: 1rem;
}

main section {
  grid-column: span 6; /* Grundläge för mobilen: hela bredden */
  padding: 0.5rem;
}

/* Mobil */
.col-1 { grid-column: span 1; }
.col-2 { grid-column: span 2; }
.col-3 { grid-column: span 3; }
.col-4 { grid-column: span 4; }
.col-5 { grid-column: span 5; }
.col-6 { grid-column: span 6; }

/* Radspann för alla skärmbredder */
.row-2 { grid-row: span 2; }
.row-3 { grid-row: span 3; }
.row-4 { grid-row: span 4; }
.row-5 { grid-row: span 5; }
```

En rad på mobilen kan till exempel bestå av `col-4` och `col-2`, medan en sektion utan klass tar upp alla 6 kolumner.

## Media queries

Med `@media` skriver du regler som bara gäller för vissa skärmar. Reglerna nedan läses bara in när fönstret är minst 768 respektive 980 pixlar brett.[^1280] [MDN om media queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using).

```css
@media (min-width: 768px) {
  /* Regler för surfplattor och större skärmar */
}

@media (min-width: 980px) {
  /* Regler för datorer */
}
```

Klasserna för surfplattan har `t` för *tablet* i namnet och klasserna för datorn `d` för *desktop*:

```css
@media (min-width: 768px) {
  [class*="col-t-"] {
    grid-row: span 1; /* Nollställ radspannet från mindre skärmar */
  }

  .col-t-1 { grid-column: span 1; }
  .col-t-2 { grid-column: span 2; }
  .col-t-3 { grid-column: span 3; }
  .col-t-4 { grid-column: span 4; }
  .col-t-5 { grid-column: span 5; }
  .col-t-6 { grid-column: span 6; }

  .row-t-2 { grid-row: span 2; }
  .row-t-3 { grid-row: span 3; }
  .row-t-4 { grid-row: span 4; }
  .row-t-5 { grid-row: span 5; }
}

@media (min-width: 980px) {
  [class*="col-d-"] {
    grid-row: span 1; /* Nollställ radspannet från mindre skärmar */
  }

  .col-d-1 { grid-column: span 1; }
  .col-d-2 { grid-column: span 2; }
  .col-d-3 { grid-column: span 3; }
  .col-d-4 { grid-column: span 4; }
  .col-d-5 { grid-column: span 5; }
  .col-d-6 { grid-column: span 6; }

  .row-d-2 { grid-row: span 2; }
  .row-d-3 { grid-row: span 3; }
  .row-d-4 { grid-row: span 4; }
  .row-d-5 { grid-row: span 5; }
}
```

## Varför flera regler som gör samma sak?

```html
<section class="col-6 col-t-4 col-d-3">
```

- **Under 768 pixlar** gäller bara `col-6`. Sektionen tar upp alla 6 kolumner.
- **Från 768 pixlar** läses regeln för `col-t-4` in. Sektionen tar upp 4 kolumner. Regeln för `col-d-3` läses inte in så länge skärmen är smalare än 980 pixlar.
- **Från 980 pixlar** läses även `col-d-3` in. Regeln står efter `col-t-4` i CSS-filen och har samma specificitet, så den skriver över antalet kolumner. Sektionen tar upp 3 kolumner.

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

[^1280]: Bildspelet använde 1280 pixlar som brytpunkt för datorn. Den är ändrad till 980 pixlar så att den stämmer med genomgången och exempelkoden.
