---
titel: Frontend i EGY Talk
kurs: webbutveckling-2
moment: 06-egytalk
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [egytalk, sveltekit, komponenter]
licens: CC-BY-NC-SA-4.0
---

# Frontend i EGY Talk

_Webbutveckling 2 · Moment 6 · Slutprojekt (SvelteKit och EGY Talk) · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

SvelteKit gör en sida tillgänglig genom `+page.svelte` i rätt ruttmapp. Mindre delar av sidan finns i `src/lib/components/`. Återanvänd samma komponenter för startsidans flöde och för flödet för en enskild användare.

| Sökväg                | Svelte-fil                                                 | Komponenter                                                                                      |
| --------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `/login`              | `routes/login/+page.svelte`                                | `Auth.svelte` visar inloggningsformuläret.                                                       |
| `/createaccount`      | `routes/createaccount/+page.svelte`                        | `Signup.svelte` visar registreringen.                                                            |
| `/` och `/flow/[uid]` | `routes/+page.svelte` och `routes/flow/[uid]/+page.svelte` | `PostForm`, `Post`, `CommentForm` och `Comment` bygger flödet. `Nav` tillhandahåller navigering. |
| `/settings`           | `routes/settings/+page.svelte`                             | `Contact` och `Password` visar kontots inställningar.                                            |
| `/friends`            | `routes/friends/+page.svelte`                              | `Load` visar en laddningssymbol. Sidan listar användarna med länkar till deras flöden.           |

I `+layout.svelte` kan `Header.svelte` och `Footer.svelte` återanvändas mellan sidorna. När eleven fyller i startkoden hämtar sidkomponenterna och formulären de svar som backend har definierat. Visa ett begripligt fel när ett anrop misslyckas och uppdatera vyn när en ändring har sparats. Se 📖 [SvelteKit om routing](https://svelte.dev/docs/kit/routing) och [kursens teori om formulär](../05-sveltekit-api/sveltekit-api.md#34-skicka-formulärdata-med-fetch).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
