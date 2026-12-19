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
licens: CC-BY-NC-SA-4.0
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

Öppna en publik `GET`-endpoint direkt i webbläsaren om du vill titta på JSON-svaret. Ett program kan göra samma anrop med `fetch()`. Vänta först på HTTP-svaret och kontrollera `response.ok`. Vänta sedan på `response.json()` för att få datan.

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

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^fetch]: Se 📖 [MDN:s Fetch-guide](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) för HTTP-fel och de olika typerna av anropsdata.
