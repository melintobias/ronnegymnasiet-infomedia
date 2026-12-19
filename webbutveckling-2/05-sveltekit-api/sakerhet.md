---
titel: Säkerhet i dynamiska webbapplikationer
kurs: webbutveckling-2
moment: 05-sveltekit-api
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [säkerhet, xss, csrf, behörighet, csp, sveltekit]
licens: CC-BY-NC-SA-4.0
---

# Säkerhet i dynamiska webbapplikationer

_Webbutveckling 2 · Moment 5 · SvelteKit och API · Genomgång · [Tobias Melin](https://github.com/melintobias)_

En statisk sida visar samma innehåll för alla. En dynamisk lösning kan ta emot text, spara den och visa den för andra. Då kan också en angripare skicka in något. Här lär du dig vilka hot det medför på klientsidan och mellan klienten och API:et. I Webbserverprogrammering 1 går du igenom skydd mot SQL-injektion, lösenordshantering och sessioner. Läs genomgången för [PHP](../../webbserverprogrammering-1/php/04-sakerhet/sakerhet.md) eller [Node.js](../../webbserverprogrammering-1/nodejs/04-sakerhet/sakerhet.md).

Utgå från EGY Talk när du granskar hur klienten visar data och hur servern kontrollerar anrop.

## Lita aldrig på klienten

Kontrollera typ, längd och obligatoriska fält på servern. Hämta användarens identitet från sessionen. En längdgräns i formuläret ger snabb återkoppling till användaren.

Validering i klienten är till för användaren, som får ett snabbt svar. Validering på servern är till för säkerheten. Du behöver båda.

## XSS i klienten

Vid _cross-site scripting_ (XSS) får angriparen sin egen kod att köras i någon annans webbläsare. Koden kan då göra allt som användaren kan göra på sidan.

Visa användarnas kommentarer med vanlig textinterpolering, till exempel `{comment.text}`. Svelte behandlar då kommentaren som text. I vanlig JavaScript fyller `textContent` samma funktion. Granska användningen av `{@html}` och `innerHTML` vid kodgranskning. De tolkar innehållet som HTML och kräver särskild kontroll av innehållet.[^html]

### Koda vid utskrift, inte när du sparar

Spara texten som användaren skrev den och koda den där den visas. EGY Talk-mallen kodade tidigare texten redan i databasen. Då blev `Tom & Jerry` till `Tom &#38; Jerry` på sidan, eftersom Svelte kodar en gång till. Dessutom är det platsen där texten visas som avgör vilken kodning som behövs. HTML, en adress och JSON har olika regler.

## Behörighet

Kontrollera på servern vid varje ändring att den inloggade användaren har rätt att ändra det valda inlägget. Kontrollera till exempel både inläggets ägare och användaren i sessionen innan en kommentar tas bort.[^idor]

Skilj på två frågor. _Autentisering_ svarar på vem du är. _Behörighetskontroll_ (auktorisering) svarar på vad du får göra.

## CSRF när API:et ligger utanför SvelteKit

Webbläsaren skickar med sessionskakan när ett anrop går till din webbplats. Vid _cross-site request forgery_ (CSRF) utnyttjar en annan webbplats det: den får en inloggad användares webbläsare att skicka ett anrop som användaren inte har bett om.

Skyddet beror på var API:et finns:

| API | Skydd |
| --- | --- |
| Endpoints i SvelteKit | SvelteKit avvisar anrop från andra webbplatser om de ser ut som ett skickat formulär. Kontrollen är på som standard men gäller bara det byggda projektet, inte `npm run dev`.[^csrf-kit] |
| PHP-API i EGY Talk | SvelteKits kontroll gäller inte där. Skyddet måste finnas i PHP. |

Använd flera skydd tillsammans i PHP-API:et:

1. **`SameSite` på kakan.** Med `SameSite=Lax` skickar webbläsaren inte med kakan när en annan webbplats skickar ett `POST`-anrop.[^samesite] EGY Talk-mallen har inställningen i `php.ini`, tillsammans med `HttpOnly`, som hindrar JavaScript från att läsa kakan.
2. **Ändra aldrig något med `GET`.** `Lax` släpper igenom vanliga länkar. Använd POST vid utloggning och andra ändringar av tillstånd. Startmallen använder fortfarande GET för utloggning. Byt till POST i klienten och låt servern enbart godta POST när du bygger vidare på mallen.
3. **Kontrollera avsändaren.** Webbläsaren anger i `Origin` vilken webbplats ett `POST`-anrop kommer från. JavaScript på en annan webbplats kan inte ändra värdet.[^csrf]

```php
const APP_ORIGIN = 'http://localhost';

if (($_SERVER['HTTP_ORIGIN'] ?? '') !== APP_ORIGIN) {
    http_response_code(403);
    exit;
}
```

Lägg koden överst i de endpoints som ändrar data och byt `APP_ORIGIN` mot adressen där din lösning visas. I Webbserverprogrammering 1 skyddade du formulär med en _token_. Den metoden fungerar också här. Inget av skydden hjälper mot XSS, eftersom angriparens kod då körs på din egen webbplats.

## Hemligheter och beroenden

### API-nycklar

Allt som skickas till webbläsaren kan läsas. Använder du ett externt API med en nyckel ska anropet göras på servern. Lägg nyckeln i `.env.local`, som inte får sparas i Git:

```text
API_KEY=din-nyckel
```

Deklarera variabeln i `src/env.js`:

```js
import { defineEnvVars } from "@sveltejs/kit/env";

export const variables = defineEnvVars({
  API_KEY: {},
});
```

Sedan kan du importera den i `+page.server.js` eller `+server.js`:

```js
import { API_KEY } from "$app/env/private";
```

SvelteKit stoppar bygget om du råkar importera den i kod som körs i webbläsaren.[^env] Har en nyckel hamnat på GitHub räcker det inte att ta bort den, eftersom den finns kvar i historiken. Spärra den och skapa en ny.

### Paket från andra

Ett SvelteKit-projekt består mest av kod som andra har skrivit. Kontrollera om något paket har en känd sårbarhet:

```sh
npm audit
```

Kommandot visar paketet, hur allvarlig bristen är och om det finns en rättad version.[^audit] Läs vad som föreslås innan du uppdaterar. `npm audit fix --force` kan byta till en version som inte fungerar med din kod. Installera bara paket som du behöver, och kontrollera stavningen av namnet.

## CSP som extra skydd

⭐ **Fördjupning.** En _Content Security Policy_ (CSP) begränsar bland annat vilka skript som får köras i webbläsaren. Policyn fungerar som ett extra skydd vid sidan av säker hantering av innehåll.[^csp]

## Analysera hoten

Gå igenom lösningen på ett ordnat sätt innan du säger att den är säker. Ställ frågorna för varje sida och endpoint:

1. Vilka uppgifter är värda att skydda?
2. Var kommer data in, och vem kan skicka dem?
3. Vad är det värsta som kan hända, och hur troligt är det?
4. Vilket skydd finns, och hur har jag testat det?

Tabellen visar en tänkt lösning där visning av inlägg och ändring av inställningar är färdigbyggda. I startmallen kan du läsa modellkoden. Funktionstesta respektive flöde när det har byggts färdigt.

| Hot | Var | Konsekvens | Risk | Föreslaget skydd | Funktionstest efter ändring |
| --- | --- | --- | --- | --- | --- |
| XSS i inlägg | Startsidan | Angriparen agerar som andra användare. | Hög | Svelte kodar texten, ingen `{@html}`. | Testa att texten Tom & Jerry visas med ett vanligt och-tecken. |
| Någon ändrar andras inställningar | `updatesettings.php` | Kontot kan tas över. | Hög | Användar-ID hämtas från sessionen. | Kontrollera att testkontot bara kan ändra sina egna inställningar. |

Börja med det som är både allvarligt och troligt.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [OWASP Top 10](https://owasp.org/www-project-top-ten/): De vanligaste typerna av säkerhetsbrister i webbapplikationer.

[^html]: Svelte, 📖 [`{@html ...}`](https://svelte.dev/docs/svelte/@html).

[^idor]: OWASP, 🌐 [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html).

[^csrf-kit]: SvelteKit, 📖 [Configuration: csrf](https://svelte.dev/docs/kit/configuration#csrf). Frivillig fördjupning: 🌐⭐ [pnpm](https://pnpm.io/motivation) och 🌐⭐ [Yarn](https://yarnpkg.com/) är alternativ till pakethanteraren npm.

[^samesite]: MDN, 📖 [Set-Cookie: SameSite](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie#samesitesamesite-value). Skyddet skiljer på webbplatser (_site_), inte på ursprung (_origin_). En annan underdomän till samma domän räknas som samma webbplats.

[^csrf]: OWASP, 🌐 [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).

[^env]: SvelteKit, 📖 [Environment variables](https://svelte.dev/docs/kit/environment-variables). I SvelteKit 2 användes `$env/static/private`, som du kan se i äldre exempel.

[^audit]: npm, 📖 [npm-audit](https://docs.npmjs.com/cli/v11/commands/npm-audit). Frivillig fördjupning: pnpm och Yarn har motsvarande kommandon, `pnpm audit` och `yarn npm audit`.

[^csp]: MDN, 📖 [Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP).
