# API World

Exempelprojekt till moment 5 i Webbutveckling 2. Startsidan använder `{#await}` för länder i Europa. Sidan `/africa` väntar in samma API i en `load`-funktion på servern.

Kräver Node.js 22.17 eller senare och internetåtkomst till kursens World-API.

```sh
npm ci
npm run dev
```

Öppna adressen som Vite skriver ut. Använd `npm run build` för att bygga projektet och `node build/index.js` för att köra bygget.

API:et använder undervisningsdata från databasen World. Folkmängderna beskriver underlagets tidsperiod.

## Flaggor

Hämta 💻 [kursens flaggarkiv](https://data.egyweb.se/graphics/flaggor/flaggor.tar.gz) om du vill visa flaggor. Packa upp arkivet och lägg WebP-filerna i `src/lib/flags` innan du startar eller bygger projektet.
