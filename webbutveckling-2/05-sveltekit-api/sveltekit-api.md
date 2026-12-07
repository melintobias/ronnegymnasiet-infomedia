---
titel: SvelteKit och API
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
taggar: [sveltekit, svelte, api, fetch, docker]
---

# SvelteKit och API

_Webbutveckling 2 · Moment 5 · SvelteKit och API · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Kapitel 3 bygger vidare på [SvelteKit, kapitel 1–2](../02-sveltekit/sveltekit.md). Här hämtar vi data med SvelteKit 3 och visar resultatet med Svelte 5. Du kan köra [exempelprojektet API World](kod/api-world/README.md) medan du läser.

## 3.1 Logikblock i Svelte

| Block                                 | Användning                                                                                                                                                                       |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `{#if villkor}`                       | Visar innehåll när villkoret är uppfyllt. Lägg till `{:else if}` eller `{:else}` om sidan behöver fler alternativ.                                                               |
| `{#each lista as objekt (objekt.id)}` | Upprepar innehållet för varje objekt. Nyckeln i parentesen ska vara unik och hjälper Svelte att känna igen samma objekt när listan ändras. Lägg till `{:else}` för en tom lista. |
| `{#await promise}`                    | Visar ett vänteläge tills ett promise blir klart. `{:then resultat}` visar resultatet och `{:catch fel}` visar vad som händer om operationen misslyckas.                         |

Stäng blocken med `{/if}`, `{/each}` respektive `{/await}`. Se [Sveltes dokumentation för if](https://svelte.dev/docs/svelte/if), [each](https://svelte.dev/docs/svelte/each) och [await](https://svelte.dev/docs/svelte/await).

## 3.2 API World

World-API:et svarar med uppgifter från exempeldatabasen World. Bland annat är folkmängderna historiska.

- [Länder i Europa](https://data.egyweb.se/api/world/getcountries.php). Utan parameter returnerar API:et en array med europeiska länder.
- [Länder i Asien](https://data.egyweb.se/api/world/getcountries.php?continent=asia). Parametern `continent` väljer världsdel. `africa` och `North%20america` är andra exempel.
- [Städer i Sverige](https://data.egyweb.se/api/world/getcities.php?code=SWE). Parametern `code` är en trebokstavskod. Svaret är ett objekt med landets namn i `country` och en array med städer i `cities`.

Landsposten har bland annat fälten `Name`, `LocalName`, `Population`, `SurfaceArea`, `Code` och `Code2`. `Code` används för att slå upp städer, medan `Code2` används för att matcha landets flagga med en WebP-fil. Exempelprojektets [CountryList.svelte](kod/api-world/src/lib/CountryList.svelte) använder landets `Code` som nyckel i en `each`-loop och visar en flagga när motsvarande bildfil finns. [Projektets instruktioner](kod/api-world/README.md#flaggor) visar var bilderna ska ligga.

![Ett landkort i originalversionen av API World med namn, flagga, landskod, folkmängd och yta.](../.img/05-sveltekit-api/sveltekit-api-landkort.png)

### Visa en lista med await-block

I [startsidan](kod/api-world/src/routes/+page.svelte) kommer `data.countries` från en [`load`-funktion på servern](kod/api-world/src/routes/+page.server.js). Funktionen returnerar ett objekt där `countries` fortfarande är ett promise. SvelteKit kan skicka den första delen av sidan medan listan hämtas. I `+page.svelte` finns tre grenar, en för vänteläget, en för länderna och en för fel.[^load]

```svelte
<script>
  import CountryList from "#lib/CountryList.svelte";
  let { data } = $props();
</script>

{#await data.countries}
  <p>Hämtar länder …</p>
{:then countries}
  <CountryList {countries} />
{:catch}
  <p>Det gick inte att hämta länderna.</p>
{/await}
```

Om en hämtning ska ske först när en användare klickar kan du spara det nya anropets promise i en `$state`-variabel och visa den med ett `await`-block. När en hämtning kräver en webbläsarfunktion kan du starta anropet i `onMount`, som körs i webbläsaren när komponenten har monterats.[^mount]

### Vänta på servern med load

På sidan [Afrika](kod/api-world/src/routes/africa/+page.svelte) väntar [`+page.server.js`](kod/api-world/src/routes/africa/+page.server.js) tills API-svaret är klart. Sidan får då en färdig lista i `data.countries` och kan rendera den direkt. `+page.server.js` körs på servern, även när användaren navigerar på klientsidan. En `+page.js` med universell `load` kan också köras i webbläsaren.[^load]

Båda sidorna använder [samma funktion för API-anropet](kod/api-world/src/lib/world.js). Den kontrollerar `response.ok` före `response.json()`, eftersom `fetch` också kan returnera ett svar med HTTP-felstatus.[^fetch]

## 3.3 Parametrar i sökvägen

En adress kan ange land i en frågeparameter (`/cities?code=SWE`) eller i sökvägen (`/cities/SWE`). För den andra varianten lägger du `+page.svelte` och `+page.server.js` i `src/routes/cities/[code]/`. SvelteKit gör då `SWE` tillgängligt som `params.code` i `load`.[^routing]

![Projektstruktur med +page.server.js och +page.svelte under routes/cities/[code].](../.img/05-sveltekit-api/sveltekit-api-stadsrutt.png)

En första fungerande version skickar koden till sidan. Bygg vidare genom att lägga koden i frågeparametern `code` i anropet till stadens endpoint och visa `cities` från svaret.

**`src/routes/cities/[code]/+page.server.js`**

```js
export function load({ params }) {
  return { code: params.code };
}
```

**`src/routes/cities/[code]/+page.svelte`**

```svelte
<script>
  let { data } = $props();
</script>

<h1>Städer i {data.code}</h1>
```

I en komponent kan du också läsa sökvägsparametern via `page.params.code` efter att ha importerat `page` från `$app/state`.[^routing]

## 3.4 Skicka formulärdata med fetch

`new FormData(form)` samlar formulärfält som har ett `name`. När du skickar objektet som `body` i ett `POST`-anrop sätter webbläsaren rätt innehållstyp med gränsen mellan fälten. I exemplet svarar en lokal endpoint med en hälsning.[^fetch]

**`src/routes/api/greeting/+server.js`**

```js
import { json } from "@sveltejs/kit";

export async function POST({ request }) {
  const data = await request.formData();
  const name = data.get("name");
  if (typeof name !== "string" || !name.trim()) {
    return json({ message: "Ange ditt namn." }, { status: 400 });
  }
  return json({ message: `Hej, ${name.trim()}!` });
}
```

**`src/routes/greeting/+page.svelte`**

```svelte
<script>
  import { resolve } from "$app/paths";
  let message = $state("");

  async function submit(event) {
    event.preventDefault();
    try {
      const response = await fetch(resolve("/api/greeting"), {
        method: "POST",
        body: new FormData(event.currentTarget),
      });
      const result = await response.json();
      message = response.ok ? result.message : "Kontrollera formuläret och försök igen.";
    } catch {
      message = "Kunde inte nå servern.";
    }
  }
</script>

<form method="post" onsubmit={submit}>
  <label for="name">Namn</label>
  <input id="name" name="name" required />
  <button>Skicka</button>
</form>
<p role="status">{message}</p>
```

Öppna `/greeting` med `npm run dev`. Om du kör det byggda projektet med Node-adaptern, sätt `ORIGIN` till den adress du använder i webbläsaren. Se [Node-adapterns dokumentation om ORIGIN](https://svelte.dev/docs/kit/adapter-node#Environment-variables-ORIGIN-PROTOCOL_HEADER-HOST_HEADER-and-PORT_HEADER).

`+server.js` passar när flera klienter ska kunna använda samma HTTP-endpoint. Om formuläret bara hör till en SvelteKit-sida kan en [form action](https://svelte.dev/docs/kit/form-actions) i `+page.server.js` ta emot formuläret, även när webbläsarens JavaScript är avstängt.[^routing]

## 3.5 Egna API:er med PHP och Docker

I [kursens Docker-mall](https://github.com/ByHe/docker-lemp-sveltekit) förmedlar Nginx anrop till SvelteKit och leder `/api/` till PHP. Lägg SvelteKit-projektet i `sveltekit/`, PHP-filerna i `www/public/api/` och importera databasen i MariaDB. Följ mallens README och kontrollera att Node-versionen uppfyller kraven för projektets SvelteKit-beroenden.[^docker]

Starta tjänsterna från mappen med Compose-filen. Använd loggen för tjänsten `node` om SvelteKit inte startar, och kör `docker compose down` när du vill stoppa tjänsterna.

```sh
docker compose up -d
docker compose logs -f node
```

Öppnar du sidan genom mallens Nginx kan en komponent hämta en PHP-endpoint med exempelvis `fetch("/api/getdata.php")`. För `load` i Node-containern kan du ge dess `fetch` den interna adressen `http://nginx/api/getdata.php`. `nginx` är tjänstens namn på Compose-nätverket. Kontrollera alltid svarets status innan du läser JSON.[^docker]

Om PHP-endpointen kräver en inloggningssession måste anropet få rätt sessionscookie. Webbläsaren skickar normalt cookies för samma ursprung. Mellan olika ursprung behöver ett webbläsaranrop med cookies både `credentials: "include"` och ett API som tillåter det med CORS. I ett uttryckligt server-till-server-anrop till ett annat värdnamn kan du behöva vidarebefordra den avsedda sessionscookien i din serverkod.[^fetch][^load]

## Läs mer

### Filmer

- [8. Logikblock i Svelte](https://youtu.be/e4v14s8loEs). Filmen går igenom villkor, listor och asynkrona block.
- [9. Projekt API World](https://youtu.be/f7RV8nBOGi0). Filmen introducerar projektstrukturen och World-API:et.
- [Genomgång av API World](https://youtu.be/75tENV0764I). Filmen visar hur projektets komponenter och sidor hänger ihop.
- [10. Route-parametrar i SvelteKit](https://youtu.be/8og3HZtC768). Filmen visar hur en landskod i sökvägen når nästa sida.
- [11. Formulär och fetch med POST](https://youtu.be/i8UChL5A-u0). Filmen visar hur formulärdata skickas till ett API.
- [12. Docker med SvelteKit och PHP](https://youtu.be/5LxAILvKqpw). Filmen visar kursens Docker-miljö för SvelteKit och en PHP-backend.

### Presentationer

- [Logikblock i Svelte](https://docs.google.com/presentation/d/13zIxYF9UFAzq3sPQwA3Y3jnBqKa_OWgldPpqgKbGeU0/edit?usp=sharing). Presentationen sammanfattar Sveltes logikblock med exempel.

### Dokument

- [Praktiska uppgifter i SvelteKit och API](uppgifter.md). Uppgifterna bygger vidare på API World, parametrar i sökvägen och egna API:er.

- [Snabbguide](../02-sveltekit/snabbguide.md). Snabbguiden samlar vanliga mönster och kommandon från SvelteKit-momentet.

### Kod och filer

- [API World](kod/api-world/README.md). Projektet visar länder med två sätt att läsa in data.
- [Docker-mall för SvelteKit och PHP](https://github.com/ByHe/docker-lemp-sveltekit). Mallen innehåller Compose-konfigurationen och tjänsterna som används i kapitel 3.5.
- [Flaggarkiv](https://data.egyweb.se/graphics/flaggor/flaggor.tar.gz). Arkivet innehåller WebP-bilder som kan visas bredvid landuppgifterna.

[^load]: Se [SvelteKits guide till load och strömning av promises](https://svelte.dev/docs/kit/load). Det äldre kursexemplet hämtade länder med `fetch` direkt från sidkomponenten och använde en separat variabel för laddningsläget.

[^mount]: Se [Sveltes dokumentation om onMount](https://svelte.dev/docs/svelte/lifecycle-hooks#onMount).

[^routing]: Se [SvelteKits guide till routing](https://svelte.dev/docs/kit/routing) och [referensen för $app/state](https://svelte.dev/docs/kit/$app-state).

[^fetch]: Se [MDN:s Fetch-guide](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) för HTTP-fel, formulärdata och cookies. Originalets formulär skickade användarnamn och lösenord till ett separat demonstrations-API.

[^docker]: Sökvägarna och tjänsten `nginx` kommer från [kursmallens Compose-fil](https://github.com/ByHe/docker-lemp-sveltekit/blob/main/docker-compose.yml). Se även [Docker Compose-nätverk](https://docs.docker.com/compose/how-tos/networking/).
