---
titel: Skapa och uppdatera en kund med JavaScript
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
taggar: [javascript, api, formulär, fetch]
licens: CC-BY-NC-SA-4.0
---

# Skapa och uppdatera en kund med JavaScript

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Exemplen har två formulär med gemensam JavaScript och CSS. Servera mappen `kod/kund-api/` med en lokal webbserver och använd en testnyckel du fått för kursens kund-API. Skriv nyckeln i formuläret när du kör exemplet. Testa bara med egna testposter.

- 💻 [Skapa kund](kod/kund-api/index.html) skickar namn, adress och telefon till `createCustomer.php` med `POST`. `FormData` samlar fälten och webbläsaren sätter innehållstypen.
- 💻 [Uppdatera kund](kod/kund-api/uppdatera.html) skickar kundens numeriska ID och de ifyllda ändringarna till `updateCustomer.php` med `PUT` och `Content-Type: application/json`. Tomma fält utelämnas för att deras värden ska bevaras.

Om du kör exemplen från en annan origin måste kund-API:et godkänna webbläsarens CORS-förkontroll. Det gäller bland annat metoden `PUT` och anropshuvudena `Authorization` och `Content-Type: application/json`. 📖 [Fetch-standarden om CORS-förkontroll](https://fetch.spec.whatwg.org/#cors-preflight-fetch).

💻 [JavaScript-filen](kod/kund-api/customer.js) kontrollerar `response.ok`, visar API:ets felmeddelande som text och återaktiverar formuläret efter anropet. Testnyckeln skickas i `Authorization` och ingår inte i formulärdatan. En nyckel som används från webbläsaren är synlig där, så i en riktig applikation med en hemlig API-nyckel ska anropet göras från servern.[^api]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [Kundformulärens JavaScript](kod/kund-api/customer.js). Filen hanterar båda formulärens anrop och visar svaren.

[^api]: Se 📖 [MDN:s Fetch-guide](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) för innehållstyp, formulärdata och felstatus.
