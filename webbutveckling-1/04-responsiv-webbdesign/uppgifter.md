---
titel: Uppgifter om responsiv webbdesign
kurs: webbutveckling-1
moment: 04-responsiv-webbdesign
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [css, responsiv-design, css-grid, media-queries]
---

# Uppgifter om responsiv webbdesign

_Webbutveckling 1 · Moment 4 · Responsiv webbdesign · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teori

Använd [genomgången](responsiv-webbdesign.md) och svara med egna ord.

1. Förklara begreppen
   - responsiv webbdesign
   - flytande rutnät (*fluid grid*)
   - mobile first
   - desktop first.
2. Ta reda på vad marginalkollaps (*margin collapse*) innebär och beskriv det. 📖 [MDN om marginalkollaps](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Margin_collapsing).
3. Välj två av fallen nedan. Jämför för varje fall minst två [metoder för att skapa webbplatsen](responsiv-webbdesign.md#andra-sätt-att-skapa-webbsidor) och motivera vilken du skulle välja.
   - En frisörsalong vill visa priser, öppettider och kontaktuppgifter.
   - En elevkår vill att flera personer ska kunna publicera nyheter.
   - Ett museum vill ha en ovanlig, interaktiv sida om en utställning.

## Praktisk uppgift

### Uppgift 1

Gör klart [exemplet i genomgången](responsiv-webbdesign.md#responsiv-design-genom-ett-exempel) så att sidan fungerar. Utgå från 💻 [startkoden](kod/responsiv-exempel/startkod/index.html).

- Visa att utseendet ändras med skärmens bredd.
- Lägg också till regler för skärmar som är minst 1280 pixlar breda.

### Uppgift 2

**C-nivå.** Skapa en CSS-fil med ett flytande rutnät med 12 kolumner. Visa att reglerna fungerar med en HTML-sida som använder CSS-filen och har många olika rutor.

### Uppgift 3

Lägg till en kort video med textning på en webbsida. Använd [avsnittet om bilder och media](tillganglighet.md#bilder-och-media).

1. Spela in en egen film på 10–20 sekunder där någon säger något, eller använd en film som du har rätt att publicera. Be om lov av den som syns eller hörs.
2. Välj videoformat och exportera filmen i en lämplig storlek. Motivera valet med en eller två meningar om webbläsarstöd och filstorlek.
3. Visa filmen med `video`, `controls` och `track`. Skriv textningen i en WebVTT-fil och ta med både tal och viktiga ljud.
4. Spela upp filmen med ljudet avstängt i minst två webbläsare via en lokal webbserver. Kontrollera att textningen syns i rätt tid och att kontrollerna går att använda med tangentbordet.

Lämna in sidan, filerna och motiveringen enligt lärarens instruktioner.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
