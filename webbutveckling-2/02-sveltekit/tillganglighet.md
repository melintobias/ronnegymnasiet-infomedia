---
titel: Tillgänglighet i webbapplikationer
kurs: webbutveckling-2
moment: 02-sveltekit
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [tillgänglighet, wcag, tangentbord, skärmläsare, sveltekit]
licens: CC-BY-NC-SA-4.0
---

# Tillgänglighet i webbapplikationer

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Tobias Melin](https://github.com/melintobias)_

I en webbapplikation ändras innehållet utan att sidan laddas om. Det ställer nya krav på tillgängligheten. Här lär du dig att bygga komponenter som fungerar med tangentbord och skärmläsare och att granska din lösning på ett ordnat sätt.

## Riktlinjerna WCAG

_Web Content Accessibility Guidelines_ (WCAG) är W3C:s riktlinjer för tillgängligt webbinnehåll. De bygger på fyra principer. Innehållet ska vara möjligt att uppfatta, hanterbart, begripligt och robust.[^wcag]

Varje kriterium har en nivå: A, AA eller AAA. Nivån AA innebär att alla kriterier på både A och AA är uppfyllda. I kursen är målet WCAG 2.2 på nivå AA. För digital offentlig service i Sverige hänvisar Diggs föreskrifter till bilaga A i EN 301 549. Den innehåller krav som bygger på WCAG 2.1 AA samt ytterligare krav.[^digg] AAA är den högsta nivån. W3C rekommenderar inte AAA som krav för hela webbplatser, eftersom det inte går att uppnå för allt innehåll.

Tillgänglighet behövs även för den som bryter armen, sitter i starkt solljus eller har stängt av ljudet på bussen.

## Tangentbord och fokus

Allt som går att göra med musen ska gå att göra med tangentbordet, och det ska synas var tangentbordets fokus är.[^tangentbord] Elementet `button` klarar det utan extra kod. Det går att nå med Tab och att trycka på med Enter eller mellanslag.

EGY Talk-mallen hade tidigare följande kod i rutan som visas när ett konto har skapats:

```svelte
<button>
  <img
    src="images/close.png"
    alt="close"
    width="32"
    onclick={() => (result.success = false)}
    role="none"
  />
</button>
```

Klicket låg på bilden i stället för på knappen. Den som tryckte på Enter skickade klicket till knappen, där inget hände. `role="none"` tystade dessutom Sveltes varning i stället för att lösa problemet. Så här ser koden ut nu:

```svelte
<button type="button" onclick={() => (result.success = false)}>
  <img src="/images/close.png" alt="Stäng" width="32" />
</button>
```

Tre regler räcker långt:

1. Använd `button` för det som händer på sidan och `a` för att gå till en annan sida.
2. Ta aldrig bort fokusmarkeringen. Formge den med `:focus-visible` om den inte passar.
3. Låt ordningen i HTML-koden följa ordningen på skärmen.

## Namn, etiketter och språk

En skärmläsare läser upp namn och roll för varje del, till exempel ”Stäng, knapp”.[^namn] Namnet kommer från knappens text, bildens `alt` eller fältets `label`. En platshållare ersätter inte en etikett, eftersom den försvinner när användaren skriver.

```svelte
<label for="email">E-post</label>
<input id="email" type="email" name="email" autocomplete="email" />
```

Finns det inte plats för en synlig etikett, till exempel i ett sökfält med en ikon, kan du ange namnet med `aria-label`.

Sidans språk anges i `src/app.html`. Skapar du ett projekt med SvelteKit står det `lang="en"`. Ändra till `lang="sv"`. Annars kan skärmläsaren läsa svensk text med engelskt uttal.[^sprak]

Ge varje sida en egen titel:

```svelte
<svelte:head>
  <title>Vänner – EGY Talk</title>
</svelte:head>
```

Titeln är extra viktig i SvelteKit. När användaren byter sida laddas inte dokumentet om, så SvelteKit låter skärmläsaren läsa upp den nya titeln.[^sveltekit] Har alla sidor samma titel hörs det inte att sidan har bytts.

## Innehåll som ändras

Den som ser skärmen märker när ett meddelande dyker upp. Den som lyssnar gör det inte, om du inte talar om det. Lägg meddelandet i ett element med `role="status"`:

```svelte
<script>
  let message = $state("");

  function save() {
    message = "Ändringen är sparad.";
  }
</script>

<button type="button" onclick={save}>Spara</button>
<p role="status">{message}</p>
```

Elementet ska finnas på sidan från början och fyllas med text när något händer.[^status] Lägg det därför inte i ett `{#if}`-block. För fel som användaren måste åtgärda direkt finns `role="alert"`, som avbryter uppläsningen. Använd den sparsamt.

Ange också vilken information som är fel och hur den rättas: ”Lösenordet måste ha minst 12 tecken” hjälper mer än ”Fel”.

## Bilder, media och rörelse

- Beskriv bildens innehåll eller syfte i `alt`. Rent dekorativa bilder får `alt=""`.
- Video med tal ska ha undertexter. Ljud som startar av sig självt och låter längre än tre sekunder ska gå att stänga av.[^media] I moment 4 lägger du till ljud och undertexter själv.
- Använd inte färg som enda ledtråd, och kontrollera kontrasten. Se [genomgången av gestaltning](../01-modern-css/gestaltning.md#kontrast).
- Respektera att vissa mår dåligt av rörelse. Användaren ställer in det i operativsystemet, och du läser av det i CSS:[^rorelse]

```css
.card {
  transition: transform 0.3s;

  &:hover {
    transform: scale(1.05);
  }

  @media (prefers-reduced-motion: reduce) {
    transition: none;

    &:hover {
      transform: none;
    }
  }
}
```

## Granska i fyra steg

Automatiska verktyg hittar bara en del av problemen. De kan se att `alt` saknas, men inte avgöra om texten är begriplig.[^verktyg] Gör därför alla fyra stegen.

1. **Automatiskt.** Rätta Sveltes varningar om tillgänglighet. Kör Lighthouse och läs vad varje anmärkning betyder.
2. **Tangentbord.** Lägg undan musen. Gå igenom hela sidan med Tab, Skift + Tab, Enter och mellanslag. Ser du alltid var du är? Når du allt? Kan du stänga det du öppnar?
3. **Förstoring och kontrast.** Zooma till 200 procent och prova 320 pixlars bredd. Mät kontrasten för text, knappar och fältkanter.
4. **Uppläsning.** Slå på en skärmläsare, till exempel Skärmläsaren i Windows, VoiceOver i macOS och iOS, TalkBack i Android eller Orca i Linux. Blunda och försök utföra sidans viktigaste uppgift.

Skriv ner varje brist som ett ärende:

| Brist | Kriterium | Vem drabbas | Åtgärd | Omtest |
| --- | --- | --- | --- | --- |
| Stängknappen reagerar inte på Enter. | 2.1.1 Keyboard (A) | Den som använder tangentbord. | Flyttade `onclick` från bilden till knappen. | Godkänt |
| Vit text på grön knapp har kontrasten 2,6:1. | 1.4.3 Contrast (AA) | Den som har nedsatt syn. | Mörkare grön, 5,4:1. | Godkänt |

Båda exemplen är verkliga brister som har rättats i EGY Talk-mallen. Hinner du inte rätta allt börjar du med det som hindrar någon från att utföra sidans viktigaste uppgift.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [WCAG 2.2](https://www.w3.org/TR/WCAG22/): Alla kriterier med nivå och förklaringar.
- 📖 [Accessibility](https://svelte.dev/docs/kit/accessibility): SvelteKits guide till sidtitlar, fokus och språk.

[^wcag]: W3C, 📖 [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) och 📖 [Understanding Conformance](https://www.w3.org/WAI/WCAG22/Understanding/conformance).

[^tangentbord]: WCAG 2.2, 📖 [kriterium 2.1.1 Keyboard](https://www.w3.org/TR/WCAG22/#keyboard) och 📖 [kriterium 2.4.7 Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible).

[^namn]: WCAG 2.2, 📖 [kriterium 4.1.2 Name, Role, Value](https://www.w3.org/TR/WCAG22/#name-role-value) och 📖 [kriterium 3.3.2 Labels or Instructions](https://www.w3.org/TR/WCAG22/#labels-or-instructions).

[^sprak]: WCAG 2.2, 📖 [kriterium 3.1.1 Language of Page](https://www.w3.org/TR/WCAG22/#language-of-page).

[^sveltekit]: Svelte, 📖 [Accessibility](https://svelte.dev/docs/kit/accessibility). SvelteKit flyttar också fokus till sidans början vid varje sidbyte.

[^status]: WCAG 2.2, 📖 [kriterium 4.1.3 Status Messages](https://www.w3.org/TR/WCAG22/#status-messages), och W3C, 📖 [tekniken ARIA22](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA22).

[^media]: WCAG 2.2, 📖 [kriterium 1.2.2 Captions (Prerecorded)](https://www.w3.org/TR/WCAG22/#captions-prerecorded) och 📖 [kriterium 1.4.2 Audio Control](https://www.w3.org/TR/WCAG22/#audio-control).

[^rorelse]: MDN, 📖 [`prefers-reduced-motion`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion).

[^verktyg]: W3C, 📖 [Selecting Web Accessibility Evaluation Tools](https://www.w3.org/WAI/test-evaluate/tools/selecting/).

[^digg]: Digg, 🌐 [På Webbriktlinjer finns lagkrav och rekommendationer](https://www.digg.se/kunskap-och-stod/regler-och-rekommendationer/regler-och-rekommendationer/pa-webbriktlinjer-finns-lagkrav-och-rekommendationer).
