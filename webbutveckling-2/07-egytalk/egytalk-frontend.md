---
titel: Frontend i EGY Talk
kurs: webbutveckling-2
moment: 07-egytalk
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [egytalk, sveltekit, komponenter]
---

# Frontend i EGY Talk

_Webbutveckling 2 · Moment 7 · SvelteKit och EGY Talk · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

SvelteKit gör en sida tillgänglig genom `+page.svelte` i rätt ruttmapp. Mindre delar av sidan finns i `src/lib/components/`. Återanvänd samma komponenter för startsidans flöde och för flödet för en enskild användare.

| Sökväg                | Svelte-fil                                                 | Komponenter                                                                                      |
| --------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `/login`              | `routes/login/+page.svelte`                                | `Auth.svelte` visar inloggningsformuläret.                                                       |
| `/createaccount`      | `routes/createaccount/+page.svelte`                        | `Signup.svelte` visar registreringen.                                                            |
| `/` och `/flow/[uid]` | `routes/+page.svelte` och `routes/flow/[uid]/+page.svelte` | `PostForm`, `Post`, `CommentForm` och `Comment` bygger flödet. `Nav` tillhandahåller navigering. |
| `/settings`           | `routes/settings/+page.svelte`                             | `Contact` och `Password` visar kontots inställningar.                                            |

I `+layout.svelte` kan `Header.svelte` och `Footer.svelte` återanvändas mellan sidorna. När eleven fyller i startkoden hämtar sidkomponenterna och formulären de svar som backend har definierat. Visa ett begripligt fel när ett anrop misslyckas och uppdatera vyn när en ändring har sparats. Se [SvelteKit om routing](https://svelte.dev/docs/kit/routing) och [kursens teori om formulär](../05-sveltekit-api/sveltekit-api.md#34-skicka-formulärdata-med-fetch).

## Läs mer

### Filmer

- [1. Genomgång av funktionaliteten](https://youtu.be/8PC4DSDRENg). Filmen visar vad användarna kan göra i EGY Talk.
- [2. Backend](https://youtu.be/CzCmH6P_W3c). Filmen handlar om serverkoden och databasåtkomsten.
- [3. Frontend](https://youtu.be/UeGCkI-OxB0). Filmen handlar om SvelteKit-klienten och hur den använder API:et.

### Dokument

- [Projektbeskrivning](projektbeskrivning.md). Dokumentet beskriver vad webbplatsen ska göra och vad som bedöms.
- [Backend i EGY Talk](egytalk-backend.md). Översikten visar de endpoints som klienten använder.

### Kod och filer

- [EGY Talk-mallen](kod/egytalk-mall/README.md). Mallen innehåller sidor, komponenter och delad layout.
