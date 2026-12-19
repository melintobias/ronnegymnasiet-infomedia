---
titel: Reaktivitet i Svelte
kurs: webbutveckling-2
moment: 02-sveltekit
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [svelte, reaktivitet, runor]
licens: CC-BY-NC-SA-4.0
---

# Reaktivitet i Svelte

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Uttryck och händelser

Skriv ett JavaScript-uttryck innanför `{` och `}` för att visa dess värde i en Svelte-komponent. En händelse kan anropa en funktion, till exempel `onclick={changeName}`, eller en pilfunktion direkt i mallen. I Svelte 5 anger runor hur komponenten ska reagera på ändringar.[^runor]

| Runa                 | Användning                                                                                                                                     |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `$state(startvärde)` | Skapar reaktivt tillstånd som gränssnittet uppdateras efter.                                                                                   |
| `$derived(uttryck)`  | Beräknar ett värde från annat reaktivt tillstånd. Använd `$derived.by(() => …)` när beräkningen behöver flera satser.                          |
| `$effect(fn)`        | Samordnar tillstånd med något utanför Sveltes rendering, till exempel ett ritbibliotek. `$effect.pre(fn)` kör effekten före DOM-uppdateringen. |
| `$props()`           | Ger komponenten tillgång till värden som föräldern skickar in.                                                                                 |

```svelte
<script>
  let count = $state(0);
  let name = $state("Eva");
  let square = $derived(count * count);
</script>

<label>Namn <input bind:value={name} /></label>
<button onclick={() => count--}>Minska</button>
<button onclick={() => count++}>Öka</button>
<p>{name}: kvadraten av {count} är {square}.</p>
```

## Delat tillstånd och DOM

- **Tvåvägsbindning.** `bind:value` uppdaterar både inmatningsfältet och variabeln när användaren skriver.
- **Delad räknare.** En `.svelte.js`-fil kan exportera ett objekt från `$state`. 💻 [Öka-knappen](kod/app-1/src/lib/components/IncBtn.svelte) och 💻 [Minska-knappen](kod/app-1/src/lib/components/DecBtn.svelte) importerar samma räknarobjekt. Tillstånd som tillhör en viss användare behöver en annan lösning vid serverrendering.[^server]
- **Elementreferens.** `bind:this={element}` ger en referens till ett DOM-element efter montering. Den kan användas för att till exempel flytta fokus.
- **Villkorlig stil.** `class:hide={hide}` sätter klassen `hide` när värdet är sant. Om innehållet ska tas bort ur DOM kan du använda ett `if`-block.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [Komponenten Reactive.svelte](kod/app-1/src/lib/components/Reactive.svelte). Öppna sidan `/course` i exempelprojektet för att prova komponenten.

[^runor]: Se Sveltes dokumentation för 📖 [runor](https://svelte.dev/docs/svelte/what-are-runes), 📖 [$derived](https://svelte.dev/docs/svelte/$derived) och 📖 [$effect](https://svelte.dev/docs/svelte/$effect). Kvadraten kan också räknas ut i en effekt, men ett härlett värde uttrycker beräkningen direkt.

[^server]: Se 📖 [tillståndshantering i SvelteKit](https://svelte.dev/docs/kit/state-management#Avoid-shared-state-on-the-server) och 📖 [Sveltes dokumentation om bind](https://svelte.dev/docs/svelte/bind).
