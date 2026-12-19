---
titel: Kvalitetssäkring och test
kurs: webbutveckling-2
moment: 02-sveltekit
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [kvalitetssäkring, validering, test, interoperabilitet, optimering]
licens: CC-BY-NC-SA-4.0
---

# Kvalitetssäkring och test

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Tobias Melin](https://github.com/melintobias)_

En webbapplikation kan se klar ut på din egen dator och ändå vara trasig för andra. Här lär du dig att kontrollera koden, planera tester och prova lösningen i olika webbläsare. Metoderna använder du i [Miniprojekt 1](miniprojekt-1.md) och i slutprojektet.

## Validering och test är olika saker

_Validering_ visar om koden följer en standard. _Test_ visar om lösningen gör det den ska. Du behöver båda:

| Fråga | Hittas med |
| --- | --- |
| Är HTML-koden korrekt skriven? | Validering |
| Räknar miniräknaren rätt? | Test |
| Saknar en bild alternativtext? | Validering |
| Beskriver alternativtexten bilden? | Granskning av en människa |

En sida kan alltså vara helt giltig och ändå räkna fel.

## Validera koden

### HTML

En validator förstår inte Svelte-kod. Kontrollera i stället den HTML som användaren får:

1. Bygg projektet med `npm run build`[^pakethanterare] och starta det enligt [avsnitt 2.2](sveltekit.md#22-skapa-och-kör-ett-sveltekit-projekt).
2. Öppna sidan, högerklicka och välj att visa sidans källkod. Kopiera allt.
3. Klistra in koden i 🌐 [Nu Html Checker](https://validator.w3.org/nu/#textarea).

Rätta det som är markerat som fel (_error_). Svelte skriver till exempel `<img … />` med ett snedstreck. Det ger bara en upplysning (_info_) och behöver inte åtgärdas. Källkoden visar sidan som servern skickade den. Innehåll som tillkommer när du klickar syns inte, så prova även sådana lägen.

### CSS

Kontrollera stilmallarna med 🌐 [W3C:s CSS-validator](https://jigsaw.w3.org/css-validator/#validate_by_input). Den känner inte till all ny CSS. Får du fel på en egenskap som du tror är rätt, slå upp den på MDN.

### Svelte-kod

Svelte granskar koden varje gång du sparar. Varningarna syns i terminalen där `npm run dev` körs och i VS Code. Så här ser det ut när en bild saknar `alt`:

```text
src/routes/+page.svelte:5:6 `<img>` element should have an alt attribute
https://svelte.dev/e/a11y_missing_attribute
```

Varningar som börjar på `a11y` gäller tillgänglighet.[^varningar] Sikta på att projektet ska vara fritt från varningar.

## Från krav till testfall

Ett _krav_ beskriver vad lösningen ska göra. Ett _testfall_ talar om hur du kontrollerar det: vad du gör och vad som ska hända. Skriv ner det förväntade resultatet innan du testar. Annars är det lätt att godta det du råkar se.

Kravet ”Miniräknaren kan dividera” räcker inte för att testa. Fundera över tre sorters fall:

- **Normalfall:** det som användaren oftast gör, till exempel 8 ÷ 2.
- **Gränsfall:** det som ligger på gränsen, till exempel mycket långa tal eller ett tal som börjar med decimaltecken.
- **Felfall:** det som inte borde hända men händer, till exempel division med noll eller två räknesätt i rad.

### Testprotokoll

Samla testfallen i ett protokoll. Kolumnen för resultat fyller du i när du testar:

| Nr | Krav | Gör så här | Förväntat resultat | Resultat | Åtgärd |
| --- | --- | --- | --- | --- | --- |
| 1 | Addera | `2`, `+`, `3`, `=` | 5 | Godkänt |  |
| 2 | Decimaltal | `0,1`, `+`, `0,2`, `=` | 0,3 | Underkänt: 0,30000000000000004 | Avrundade till tio decimaler. Godkänt vid omtest. |
| 3 | Division med noll | `8`, `÷`, `0`, `=` | Ett tydligt felmeddelande | Underkänt: `Infinity` | Visar ”Kan inte dela med noll”. Godkänt vid omtest. |
| 4 | Mobil | Öppna i en mobil och räkna ut 12 × 3 | 36, alla knappar går att nå | Godkänt |  |

Ett underkänt test är inget misslyckande. Det visar att testet behövdes. Skriv vad du ändrade och testa om. Kör också om de tester som tidigare godkändes, eftersom en rättning kan skapa nya fel. Det kallas _regressionstest_.

## Testa på olika plattformar

_Interoperabilitet_ innebär att olika system fungerar tillsammans. På webben betyder det att samma sida fungerar oavsett webbläsare, operativsystem och enhet. Det är möjligt eftersom webbläsarna följer gemensamma standarder.

### Webbläsarmotorer

Varje webbläsare har en _renderingsmotor_ som tolkar HTML och CSS.[^motor] Många webbläsare delar motor, så att testa i både Chrome och Edge säger inte så mycket:

| Motor | Webbläsare |
| --- | --- |
| Blink | Chrome, Edge, Opera |
| Gecko | Firefox |
| WebKit | Safari |

Testa i webbläsare med minst två olika motorer och på en riktig mobil. Webbläsarens mobilläge visar rätt bredd, men använder fortfarande datorns motor. Saknar du en viss enhet kan du be en klasskamrat prova.

### Kontrollera stödet i förväg

MDN visar märkningen _Baseline_ överst på många sidor. Den talar om ifall funktionen fungerar i alla de stora webbläsarna och hur länge den har gjort det.[^baseline] Använder du något nyare kan du kontrollera stödet i CSS:

```css
.cards {
  display: flex;
  flex-wrap: wrap;

  @supports (display: grid) {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(15rem, 1fr));
  }
}
```

Webbläsaren använder de inre reglerna bara om den förstår dem.[^supports] Alla andra får en enklare layout som fungerar.

### Testmatris

Bestäm vilka plattformar som är viktiga för din målgrupp och vad du ska prova på varje:

| Kontroll | Chrome, dator | Firefox, dator | Safari, mobil |
| --- | --- | --- | --- |
| Navigera till alla sidor | ✓ | ✓ | ✓ |
| Layouten håller från 320 pixlars bredd | ✓ | ✓ | – |
| Formuläret går att skicka | ✓ | ✓ | Knappen doldes av tangentbordet |

## Mät och optimera

Optimera inte på känsla. Mät, ändra en sak och mät igen. I Chrome finns verktyget Lighthouse i utvecklarverktygen. Det ger poäng för bland annat prestanda och tillgänglighet och föreslår förbättringar.[^lighthouse] Kör det på den byggda versionen, eftersom utvecklingsversionen är långsammare.

Två av de mått som Google använder för användarupplevelse är:[^vitals]

- **LCP** (_Largest Contentful Paint_): hur lång tid det tar innan sidans största bild eller textblock syns. Högst 2,5 sekunder räknas som bra.
- **CLS** (_Cumulative Layout Shift_): hur mycket innehållet flyttas oväntat medan sidan används.[^cls] Högst 0,1 räknas som bra.

Bilder påverkar ofta båda måtten. Spara dem i den storlek de visas, i formatet WebP eller AVIF, och ange `width` och `height` så att webbläsaren reserverar plats. Resultatet varierar mellan körningar. Kör därför mätningen tre gånger och jämför medianen före och efter ändringen.

## Automatiska tester

⭐ **Fördjupning.** Beräkningar är lätta att testa automatiskt om de ligger i en egen fil. Installera testverktyget Vitest med `npm install --save-dev vitest`.[^vitest]

**`src/lib/calculate.js`**

```js
export function calculate(a, operator, b) {
  switch (operator) {
    case "+":
      return a + b;
    case "-":
      return a - b;
    case "*":
      return a * b;
    case "/":
      return b === 0 ? null : a / b;
  }
}
```

**`src/lib/calculate.test.js`**

```js
import { expect, test } from "vitest";
import { calculate } from "./calculate.js";

test("adderar två tal", () => {
  expect(calculate(2, "+", 3)).toBe(5);
});

test("ger inget resultat vid division med noll", () => {
  expect(calculate(8, "/", 0)).toBe(null);
});

test("adderar decimaltal", () => {
  expect(calculate(0.1, "+", 0.2)).toBeCloseTo(0.3);
});
```

Kör testerna med `npx vitest run`. Decimaltalen jämförs med `toBeCloseTo()`, eftersom 0,1 + 0,2 inte blir exakt 0,3 i JavaScript. Tre testfall är nu regressionstester som du kan köra om på någon sekund.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖⭐ [Testing](https://svelte.dev/docs/svelte/testing): Sveltes guide till tester av funktioner och komponenter.

[^pakethanterare]: Frivillig fördjupning: 🌐⭐ [pnpm](https://pnpm.io/motivation) och 🌐⭐ [Yarn](https://yarnpkg.com/) är alternativ till npm. De kör samma skript med `pnpm run build` och `yarn run build`. Kursen använder npm eftersom det följer med Node.js.

[^varningar]: Svelte, 📖 [Compiler warnings](https://svelte.dev/docs/svelte/compiler-warnings).

[^motor]: MDN, 📖 [Rendering engine](https://developer.mozilla.org/en-US/docs/Glossary/Engine/Rendering).

[^baseline]: MDN, 📖 [Baseline](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility).

[^supports]: MDN, 📖 [`@supports`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@supports).

[^lighthouse]: Chrome for Developers, 📖 [Introduction to Lighthouse](https://developer.chrome.com/docs/lighthouse/overview).

[^vitals]: Google, 📖 [Web Vitals](https://web.dev/articles/vitals). Gränsvärdena gäller när minst 75 procent av sidvisningarna klarar dem. Det tredje måttet, INP, mäter hur snabbt sidan svarar när användaren klickar eller skriver.

[^cls]: Google, 📖 [Cumulative Layout Shift (CLS)](https://web.dev/articles/cls).

[^vitest]: Vitest, 📖⭐ [Getting Started](https://vitest.dev/guide/). Frivillig fördjupning: 🌐⭐ [Jest](https://jestjs.io/) och Node.js inbyggda 📖⭐ [testkörare](https://nodejs.org/api/test.html) är vanliga alternativ. Vitest passar SvelteKit eftersom båda bygger på Vite.
