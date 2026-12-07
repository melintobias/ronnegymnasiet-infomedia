---
titel: API-anrop med JavaScript
kurs: webbutveckling-2
moment: 03-javascript
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [api, javascript, fetch]
---

# API-anrop med JavaScript

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Ett API är ett gränssnitt som program använder för att kommunicera. Ett HTTP-API har adresser för olika funktioner, så kallade endpoints. Metoden anger vad anropet ska göra. I kursens kund-API överensstämmer funktionerna med CRUD, alltså att skapa, läsa, uppdatera och ta bort poster.

| Metod    | Endpoint             | Funktion                     |
| -------- | -------------------- | ---------------------------- |
| `GET`    | `readCustomer.php`   | Läser en eller flera kunder. |
| `POST`   | `createCustomer.php` | Skapar en ny kund.           |
| `PUT`    | `updateCustomer.php` | Uppdaterar en kund.          |
| `DELETE` | `deleteCustomer.php` | Tar bort en kund.            |

## Läs data med fetch

Öppna en publik `GET`-endpoint direkt i webbläsaren om du vill titta på JSON-svaret. Ett program kan göra samma anrop med `fetch()`. Vänta först på HTTP-svaret, kontrollera `response.ok` och vänta sedan på `response.json()` för att få datan.

```js
async function showCustomers() {
  const url = "https://data.egyweb.se/api/company/readCustomer.php";
  const response = await fetch(url);
  if (!response.ok)
    throw new Error(`Kund-API:et svarade med HTTP ${response.status}`);
  const customers = await response.json();
  for (const customer of customers) {
    console.log(customer.name);
  }
}

showCustomers().catch(console.error);
```

## Skicka data

För `POST`, `PUT` och `DELETE` följer du formatet och autentiseringen som respektive endpoint kräver. Om API:et väntar sig JSON använder du `JSON.stringify()` och `Content-Type: application/json`. Om det väntar sig `FormData` låter du webbläsaren sätta innehållstypen, inklusive avgränsningen mellan fälten. Kund-API:ets skrivoperationer kräver en nyckel. Använd en lokal server för att hantera riktiga nycklar, eftersom nycklar i webbläsarkoden är åtkomliga för den som använder sidan.[^fetch]

## Läs mer

### Filmer

- [Dokumentobjekt med JavaScript](https://youtu.be/ucU108qjASI): Hur du hämtar, ändrar och skapar dokumentobjekt med JavaScript.
- [Anonyma- och arrowfunktioner](https://youtu.be/SH6tnJ3QTWg): Hur du skriver anonyma funktioner och arrow-funktioner.
- [For-of, Map och forEach](https://www.youtube.com/watch?v=ztEEKq9Ut-g): Hur du loopar igenom arrayer med `for...of`, `map` och `forEach`.
- [async-await](https://youtu.be/PRpX2Knmu_w): Hur du väntar på asynkrona anrop med `async` och `await`.
- [import och export](https://youtu.be/uqo9-xX9rnc): Hur du delar upp JavaScript-kod i moduler med `import` och `export`.
- [JSON – Ett utbytesformat](https://youtu.be/n_tHmCSW2FA): Vad JSON är och hur formatet används för att utbyta data.
- [API och JavaScript (teori)](https://youtu.be/5oGJNbdprVc): Vad ett API är och hur JavaScript hämtar data från det.
- [API och JavaScript (praktiskt)](https://youtu.be/zGtKbI0pFS0): Ett praktiskt exempel där JavaScript hämtar och visar data från ett API.

### Dokument

- [JavaScript och API](js-api.md). Teorin visar hur kund-API:ets endpoints används i praktiken.
- [JSON som utbytesformat](json.md). Genomgången visar hur du läser och tolkar objekt och listor i JSON.
- [Uppgifter i DOM, API och JavaScript](uppgifter.md). Uppgifterna använder kund-API:et och flera externa API:er.

### Externa resurser

- [Kund-API:ets dokumentation](https://data.egyweb.se/api/company/doc.html). Dokumentationen listar metoder, parametrar och format för kund-API:et.

[^fetch]: Se [MDN:s Fetch-guide](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) för HTTP-fel och de olika typerna av anropsdata.
