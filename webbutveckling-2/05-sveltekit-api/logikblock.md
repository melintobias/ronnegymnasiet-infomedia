---
titel: Logikblock i Svelte
kurs: webbutveckling-2
moment: 05-sveltekit-api
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [svelte, logikblock, await]
---

# Logikblock i Svelte

_Webbutveckling 2 · Moment 5 · SvelteKit och API · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

| Block                             | Använd när du vill                                                                          |
| --------------------------------- | ------------------------------------------------------------------------------------------- |
| `{#if villkor}`                   | Växla mellan delar av gränssnittet utifrån ett villkor. `{:else}` hanterar det andra läget. |
| `{#each lista as item (item.id)}` | Visa en lista och låta Svelte känna igen varje post med en stabil nyckel.                   |
| `{#await promise}`                | Visa vänteläge, resultat eller fel från en asynkron operation.                              |
| `{#key värde}`                    | Återställa innehållet genom att skapa det igen när värdet ändras.                           |

## Visa och uppdatera en lista

Koden kan läggas i en `+page.svelte`. När du klickar på knappen tilldelas `students` ett nytt promise och `await`-blocket visar resultatet från det aktuella anropet. Exemplet använder testdata och har samma struktur som ett anrop till ett API.

```svelte
<script>
  async function getStudents(includeNew = false) {
    const names = ["Eva", "Karl", "Lisa", "Johan"];
    return includeNew ? [...names, "Karin"] : names;
  }

  let showList = $state(true);
  let students = $state(getStudents());
</script>

<button onclick={() => (showList = !showList)}>Visa eller dölj listan</button>
<button onclick={() => (students = getStudents(true))}>Uppdatera listan</button>

{#if showList}
  {#await students}
    <p>Laddar …</p>
  {:then names}
    <ul>
      {#each names as name (name)}
        <li>{name}</li>
      {/each}
    </ul>
  {:catch}
    <p>Det gick inte att läsa in listan.</p>
  {/await}
{/if}
```

I exemplet är namnen unika och fungerar som nycklar. För objekt från ett API använder du vanligtvis postens ID. Ett `key`-block kan till exempel omsluta ett formulär med ett valt objekts ID för att ge formuläret ett nytt lokalt tillstånd när användaren byter objekt.

## Läs mer

### Filmer

- [8. Logikblock i Svelte](https://youtu.be/e4v14s8loEs). Filmen går igenom villkor, listor och asynkrona block.
- [9. Projekt API World](https://youtu.be/f7RV8nBOGi0). Filmen introducerar projektstrukturen och World-API:et.
- [Genomgång av API World](https://youtu.be/75tENV0764I). Filmen visar hur projektets komponenter och sidor hänger ihop.
- [10. Route-parametrar i SvelteKit](https://youtu.be/8og3HZtC768). Filmen visar hur en landskod i sökvägen når nästa sida.
- [11. Formulär och fetch med POST](https://youtu.be/i8UChL5A-u0). Filmen visar hur formulärdata skickas till ett API.
- [12. Docker med SvelteKit och PHP](https://youtu.be/5LxAILvKqpw). Filmen visar kursens Docker-miljö för SvelteKit och en PHP-backend.

### Dokument

- [SvelteKit och API](sveltekit-api.md). Kapitel 3 använder logikblock med data från ett externt API.
- [Snabbguide](../02-sveltekit/snabbguide.md). Snabbguiden visar vanliga mönster i SvelteKit.

### Externa resurser

- [Sveltes dokumentation för if](https://svelte.dev/docs/svelte/if). Referensen visar villkorliga grenar.
- [Sveltes dokumentation för each](https://svelte.dev/docs/svelte/each). Referensen visar listor med och utan explicita nycklar.
- [Sveltes dokumentation för await](https://svelte.dev/docs/svelte/await). Referensen visar hur ett löfte kopplas till tre tillstånd i gränssnittet.
- [Sveltes dokumentation för key](https://svelte.dev/docs/svelte/key). Referensen visar hur ett block byggs upp på nytt när dess nyckel ändras.
