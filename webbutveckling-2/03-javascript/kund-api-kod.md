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
---

# Skapa och uppdatera en kund med JavaScript

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Exemplen har två formulär med gemensam JavaScript och CSS. Servera mappen `kod/kund-api/` med en lokal webbserver och använd en testnyckel du fått för kursens kund-API. Skriv nyckeln i formuläret när du kör exemplet. Testa bara med egna testposter.

- [Skapa kund](kod/kund-api/index.html) skickar namn, adress och telefon till `createCustomer.php` med `POST`. `FormData` samlar fälten och webbläsaren sätter innehållstypen.
- [Uppdatera kund](kod/kund-api/uppdatera.html) skickar kundens numeriska ID och de ifyllda ändringarna till `updateCustomer.php` med `PUT` och `Content-Type: application/json`. Tomma fält utelämnas för att deras värden ska bevaras.

Om du kör exemplen från en annan origin måste kund-API:et godkänna webbläsarens CORS-förkontroll. Det gäller bland annat metoden `PUT` och anropshuvudena `Authorization` och `Content-Type: application/json`. [Fetch-standarden om CORS-förkontroll](https://fetch.spec.whatwg.org/#cors-preflight-fetch).

[JavaScript-filen](kod/kund-api/customer.js) kontrollerar `response.ok`, visar API:ets felmeddelande som text och återaktiverar formuläret efter anropet. Testnyckeln skickas i `Authorization` och ingår inte i formulärdatan. En nyckel som används från webbläsaren är synlig där, så i en riktig applikation med en hemlig API-nyckel ska anropet göras från servern.[^api]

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

- [JavaScript och API](js-api.md). Teorin visar hur kund-API:ets läs- och skrivoperationer fungerar.

### Kod och filer

- [Kundformulärens JavaScript](kod/kund-api/customer.js). Filen hanterar båda formulärens anrop och visar svaren.

### Externa resurser

- [Kund-API:ets dokumentation](https://data.egyweb.se/api/company/doc.html). Dokumentationen listar vilka fält, format och anrop som stöds.

[^api]: Se [MDN:s Fetch-guide](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) för innehållstyp, formulärdata och felstatus.
