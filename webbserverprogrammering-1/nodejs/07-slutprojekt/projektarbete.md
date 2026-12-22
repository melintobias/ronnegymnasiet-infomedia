---
titel: Projektarbete med Node.js
kurs: webbserverprogrammering-1
moment: 07-slutprojekt
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, docker, projekt, planering, dokumentation, testning, driftsättning]
licens: CC-BY-NC-SA-4.0
---

# Projektarbete med Node.js

Genomgången visar hur du planerar, dokumenterar, testar och driftsätter en webbplats. Den gäller alla, oavsett vilket betyg du siktar på:

- **När du arbetar med [moment 3](../03-mallar-och-sessioner/README.md), [5](../05-databashantering/README.md) och [6](../06-nodejs-och-mariadb/README.md), och inför redovisningen av dem:** Läs [Planera projektet](#planera-projektet), [Dokumentera och utvärdera](#dokumentera-och-utvärdera), [Testa webbplatsen](#testa-webbplatsen) och [Utveckling och produktion](#utveckling-och-produktion). Använd dem för att berätta hur du har arbetat.
- **I [slutprojektet](slutprojekt.md):** Följ hela genomgången medan du arbetar. Planera innan du börjar koda, testa under hela arbetet och driftsätt när webbplatsen fungerar på din dator.

Exemplen handlar om EGY Talk, men arbetssättet är detsamma i andra projekt. Exempel som du bör testa själv är markerade med 🛠️.

## Planera projektet

### Från idé till färdig webbplats

Ett webbprojekt går igenom flera faser, som ofta överlappar varandra. Hittar du ett fel när du testar går du tillbaka till koden, och ibland behöver du ändra planen.

```mermaid
flowchart LR
    A[Mål och krav] --> B[Struktur och design] --> C[Kodning] --> D[Testning] --> E[Driftsättning] --> F[Utvärdering]
    D -->|fel| C
    C -->|ändrad plan| A
```

### Mål, krav och begränsningar

**Målet** beskriver vad webbplatsen är till för och vem som ska använda den: ”EGY Talk låter elever på skolan skriva korta inlägg och kommentera varandras.”

**Kraven** beskriver vad webbplatsen ska klara. Dela upp dem i två grupper:

- **Ska-krav** måste vara uppfyllda för att projektet ska vara klart.
- **Bör-krav** uppfyller du om tiden räcker.

Formulera kraven så att de går att testa. Då vet du när de är uppfyllda.

| Otydligt krav | Krav som går att testa |
| --- | --- |
| Inloggningen ska fungera bra. | En användare med rätt lösenord loggas in och kommer till startsidan. Med fel lösenord visas ett felmeddelande. |
| Webbplatsen ska vara säker. | Den som inte är inloggad kan inte läsa flödet, inte ens genom att skriva in adressen. |
| Det ska gå att kommentera. | En inloggad användare kan kommentera ett inlägg. En tom kommentar sparas inte. |

**Begränsningarna** styr vad du hinner och får göra, till exempel:

- tiden, alltså antalet lektioner fram till redovisningen
- tekniken, till exempel Node.js, Express, EJS, MariaDB och kursens Docker-miljö
- regler, till exempel att du bara använder påhittade personuppgifter.[^gdpr]

### Struktur och design

Bestäm webbplatsens delar innan du kodar. Lista webbplatsens routes och vyer, skissa de viktigaste sidorna på papper och rita databasens tabeller.

| Route | Vy | Innehåll | Kräver inloggning |
| --- | --- | --- | --- |
| `GET /` | `index.ejs` | Registrering, eller användarens egna inlägg | Nej |
| `GET /login` | `login.ejs` | Inloggning | Nej |
| `GET /flow` | `flow.ejs` | Allas inlägg med kommentarer | Ja |
| `POST /comment` | – | Sparar en kommentar och visar flödet igen | Ja |

Ett ER-diagram visar tabellerna och hur de hör ihop. I EGY Talk kan en användare skriva flera inlägg och kommentarer, och ett inlägg kan ha flera kommentarer:

```mermaid
erDiagram
    user ||--o{ post : skriver
    user ||--o{ comment : skriver
    post ||--o{ comment : har
    user {
        char uid PK
        varchar firstname
        varchar surname
        varchar username
        varchar password
    }
    post {
        int pid PK
        char uid FK
        text post_txt
        datetime date
    }
    comment {
        int cid PK
        int pid FK
        char uid FK
        text comment_txt
        datetime date
    }
```

### Tidsplan och uppföljning

Dela upp arbetet i små delar och börja med ska-kraven. I slutet av varje vecka jämför du planen med utfallet och antecknar vad du ändrar. Det kallas _uppföljning_.

| Vecka | Planerat | Utfall | Ändring |
| --- | --- | --- | --- |
| 1 | Projektplan, databas och inloggning | Inloggningen är inte klar. Databasanslutningen tog längre tid än planerat. | Inloggningen flyttas till vecka 2. Sökningen blir ett bör-krav. |
| 2 | Flöde, nya inlägg och kommentarer | | |
| 3 | Testning och rättning | | |
| 4 | Driftsättning, dokumentation och redovisning | | |

### Mall för projektplan

Skapa mappen `docs` i projektets rotmapp, alltså bredvid `www`, och spara planen som `docs/projektplan.md`. Utgå från mallen:

```markdown
# Projektplan

## Mål

Vad ska webbplatsen användas till, och av vem?

## Krav

### Ska

- …

### Bör

- …

## Begränsningar

Tid, teknik och regler som påverkar projektet.

## Struktur och design

Routes och vyer, skisser och databasens tabeller.

## Tidsplan och uppföljning

| Vecka | Planerat | Utfall | Ändring |
| --- | --- | --- | --- |
| 1 | | | |
```

## Dokumentera och utvärdera

### Dokumentera produkten

Dokumentationen av den färdiga webbplatsen gör att någon annan kan förstå, starta och vidareutveckla den. Skriv den i `README.md` i projektets rotmapp. GitHub visar filen på repots startsida.[^readme]

```markdown
# EGY Talk

En webbplats där inloggade användare skriver inlägg och kommenterar varandras.

## Starta

1. Kopiera `.env.example` till `.env` och fyll i värdena.
2. Kör `docker compose up -d`.
3. Importera `sql/egytalk.sql` i phpMyAdmin.
4. Om databaskontot saknas skapar du det i phpMyAdmin med användarnamnet i `DB_USER`, lösenordet i `DB_PASSWORD` och värden `%`. Ge kontot rättigheterna `SELECT`, `INSERT`, `UPDATE` och `DELETE` bara i databasen `egytalk`.
5. Öppna http://localhost.

## Uppbyggnad

- `www/routes` och `www/controllers`: tar emot anrop
- `www/models`: databaskoden
- `www/views`: EJS-mallarna

## Kända brister

- Det går inte att ändra ett inlägg.
```

Skriv även dokumentationskommentarer till funktionerna, som i [moment 6](../06-nodejs-och-mariadb/nodejs-och-mariadb.md#lägg-databaskoden-i-en-egen-fil-️).

### Dokumentera arbetet

Arbetet dokumenterar du i projektplanen, med uppföljningen för varje vecka, och i Git-historiken. Gör en commit för varje avslutad del och beskriv vad den ändrar:

| Otydlig commit | Tydlig commit |
| --- | --- |
| `fix` | `Visa felmeddelande vid fel lösenord` |
| `massa ändringar` | `Lägg till formulär för kommentarer` |

Läs mer i [Git med GitHub](../../../extra/git/git-med-github.md#commitmeddelanden).

### Utvärdera

I utvärderingen jämför du resultatet med målet och kraven. Svara på frågorna:

1. Vilka krav är uppfyllda, och vilka är det inte?
2. Hur stämde tidsplanen, och vad ändrade du under arbetet?
3. Vad fungerar bra på webbplatsen och i koden?
4. Vad skulle du förbättra eller göra annorlunda, och varför?

Motivera svaren med exempel från projektet. Jämför ”Koden blev bra” med ”Alla SQL-frågor ligger i `egytalkModel.js`. När jag ändrade sorteringen behövde jag därför bara ändra på ett ställe.”

Spara utvärderingen av slutprojektet som `docs/utvardering.md`.

## Testa webbplatsen

_Kvalitetssäkring_ innebär att du systematiskt kontrollerar att webbplatsen håller måttet. Du kontrollerar tre saker: funktionerna, säkerheten och koden.

### Testa funktionerna

Ett _testfall_ beskriver vad du gör och vad som ska hända. Skriv det förväntade resultatet innan du testar. Testa både det vanliga fallet och det som kan gå fel, till exempel tomma fält, mycket lång text och Å, Ä och Ö.

Samla testfallen i ett testprotokoll, i slutprojektet `docs/testprotokoll.md`:

| Nr | Testfall | Förväntat resultat | Faktiskt resultat | Godkänt |
| --- | --- | --- | --- | --- |
| 1 | Logga in med rätt användarnamn och lösenord | Användaren är inloggad och startsidan visas | Som förväntat | Ja |
| 2 | Logga in med fel lösenord | Ett felmeddelande visas | Formuläret visas igen utan felmeddelande | Nej |
| 3 | Skriv inlägget ”Åka båt på sjön i kväll” | Inlägget visas med rätt å, ä och ö | Som förväntat | Ja |
| 4 | Skicka en kommentar med bara mellanslag | Kommentaren sparas inte | Som förväntat | Ja |
| 5 | Logga ut | Den publika startsidan visas | Som förväntat | Ja |

När ett test misslyckas rättar du felet och testar igen. Behåll det första resultatet och lägg till en rad med det nya, så att protokollet visar vad du har åtgärdat:

| Nr | Testfall | Förväntat resultat | Faktiskt resultat | Godkänt |
| --- | --- | --- | --- | --- |
| 2b | Logga in med fel lösenord, efter rättning | Ett felmeddelande visas | Som förväntat | Ja |

### Testa säkerheten

Säkerhetstesten prövar skydden från [moment 4](../04-sakerhet/sakerhet.md) och [moment 6](../06-nodejs-och-mariadb/nodejs-och-mariadb.md#söka-i-databasen). Testa bara din egen webbplats.

| Nr | Testfall | Förväntat resultat |
| --- | --- | --- |
| 6 | Skriv `Jag fick < 10 poäng & vill prova igen` i ett inlägg och granska HTML-svaret | Texten visas som skriven. I HTML-svaret är tecknen kodade som `&lt;` och `&amp;` |
| 7 | Granska databasfrågan som hämtar användaren vid inloggning | Frågan har en platshållare för användarnamnet, och värdet skickas i en array till `pool.execute()` |
| 8 | Skriv in adressen till flödet som utloggad | Flödet visas inte |

Kontrollera även i övriga delar av koden att användardata kodas när den skrivs ut som HTML och att alla databasfrågor använder platshållare.

### Granska koden 🛠️

Läs igenom koden innan projektet är klart, eller byt kod med en klasskamrat. Använd checklistan:

- Har variabler, funktioner och filer namn som beskriver vad de innehåller eller gör?
- Är indragen konsekventa?
- Finns samma kod på flera ställen? Samla den i en funktion.
- Ligger SQL-frågorna i modellen och HTML-koden i EJS-vyerna?
- Förklarar kommentarerna det som inte framgår av koden?
- Finns det kod som inte används?

Node.js kan kontrollera en fils syntax utan att köra koden. Då upptäcks till exempel glömda parenteser:[^check]

```sh
docker compose exec node-server node --check server.js
```

### Automatiska tester (fördjupning)

Ett automatiskt test är kod som testar annan kod. Testerna går snabbt att köra om efter varje ändring. Enklast är att testa funktioner som bara tar emot och returnerar värden, utan databas och HTML.

Exemplet kontrollerar texten i ett inlägg. Använder du funktionen även i webbplatsen lägger du till `"utils"` under `watch` i `www/nodemon.json` och kör `docker compose restart node-server`. Då startar Nodemon om servern när du ändrar i mappen.

**www/utils/validering.js**

```js
/**
 * Kontrollerar texten i ett inlägg.
 * @param {string} text Texten från formuläret
 * @returns {string} Ett felmeddelande, eller en tom sträng om texten är giltig
 */
export function kontrolleraInlagg(text) {
  const rensadText = typeof text === 'string' ? text.trim() : '';

  if (rensadText === '') {
    return 'Skriv något i inlägget.';
  }
  // [...rensadText] delar upp texten i tecken. length räknar annars de flesta emojier som två.
  if ([...rensadText].length > 500) {
    return 'Inlägget får ha högst 500 tecken.';
  }

  return '';
}
```

Testet anropar funktionen med olika värden och jämför resultatet med det förväntade. Node.js har en inbyggd testmodul, `node:test`.

**www/tests/validering.test.js**

```js
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { kontrolleraInlagg } from '../utils/validering.js';

test('giltig text', () => {
  assert.equal(kontrolleraInlagg('Hej!'), '');
});

test('bara mellanslag', () => {
  assert.equal(kontrolleraInlagg('   '), 'Skriv något i inlägget.');
});

test('500 tecken', () => {
  assert.equal(kontrolleraInlagg('Å'.repeat(500)), '');
});

test('500 emojier', () => {
  assert.equal(kontrolleraInlagg('😀'.repeat(500)), '');
});

test('501 tecken', () => {
  assert.equal(kontrolleraInlagg('Å'.repeat(501)), 'Inlägget får ha högst 500 tecken.');
});
```

Kör testerna i terminalen:

```sh
docker compose exec node-server node --test
```

Ändra gränsen i funktionen till 400 och kör testerna igen, så ser du hur ett fel upptäcks. Läs mer i 📖⭐ [Node.js dokumentation om testmodulen](https://nodejs.org/api/test.html).

## Driftsätt webbplatsen

_Driftsättning_ innebär att webbplatsen installeras och startas i den miljö där den ska användas.

### Utveckling och produktion

På din dator är miljön anpassad för utveckling. I _produktionsmiljön_ använder andra webbplatsen, och då gäller andra krav:

| | Utveckling | Produktion |
| --- | --- | --- |
| Fel i koden | Visas på sidan, så att du hittar dem | Skrivs bara i loggen, eftersom de kan avslöja hur webbplatsen är byggd |
| Lösenord och nycklar | Enkla, till exempel `12345` | Långa och slumpade, och aldrig i Git |
| phpMyAdmin | Används för att administrera databasen | Är avstängt |
| Start | `npm run dev`[^pakethanterare] startar om servern när du sparar en fil | `npm start` kör servern utan Nodemon |
| Data | Testdata som du kan ta bort | Användarnas data, som inte får försvinna |

### Förbered projektet

Projektet ska ligga i ett Git-repo på GitHub, som i [uppgift 4 i introduktionen](../00-introduktion/uppgifter.md#uppgift-4-git-github-och-produktionsflöde-te). Gör ändringarna i projektet på din dator.

1. **Läs hemliga värden från miljön.** Projektmallen till EGY Talk läser redan databaslösenordet och sessionsnyckeln från `.env`. I ett eget projekt använder du `process.env` på samma sätt i modulen som skapar anslutningspoolen, till exempel `db.js` eller `egytalkDb.js`:

   ```js
   user: process.env.DB_USER || 'egytalk',
   password: process.env.DB_PASSWORD || '12345',
   database: process.env.DB_NAME || 'egytalk',
   ```

   Saknas en variabel används värdet efter `||`. Byt ut `egytalk` mot namnen i ditt projekt.

   Bygger ditt projekt på docker-node-mysql-basic ändrar du också `DB_NAME`, `DB_USER` och `DB_PASSWORD` i `.env` till projektets databas och databaskonto. I mallen står annars `webbserver_db` och `root`. Om `SESSION_SECRET` saknas i `.env` lägger du till variabeln och ger den en egen slumpmässig nyckel som värde. Ta också bort `env_file` under `node-server` i `docker-compose.yml`, om du inte gjorde det i [introduktionen](../00-introduktion/uppgifter.md#uppgift-4-git-github-och-produktionsflöde-te), och lägg till de värden som Node.js behöver under `environment`:

   ```yaml
   environment:
     - TZ=Europe/Stockholm
     - DB_NAME=${DB_NAME}
     - DB_USER=${DB_USER}
     - DB_PASSWORD=${DB_PASSWORD}
     - SESSION_SECRET=${SESSION_SECRET}
   ```

   Kör sedan `docker compose up -d`, så att ändringarna börjar gälla. Grundmallen docker-node-mysql-basic skapar inte något separat databaskonto. När du har importerat databasen skapar du därför kontot i phpMyAdmin om det saknas. Följ avsnittet om användare och rättigheter i [moment 5](../05-databashantering/databashantering.md). Använd värdena i `DB_USER` och `DB_PASSWORD` och ge kontot bara de rättigheter som behövs i databasen som anges i `DB_NAME`. Beskriv steget i projektets `README.md` så att den som klonar projektet kan starta det.

2. **Sluta spåra `.env`.** Filen innehåller lösenorden och ska inte finnas i Git. Mallen skickar med den för att vara lätt att starta. Skapa exempelfilen `.env.example` i rotmappen, så att den visar vilka värden som behövs. Skriv inga riktiga lösenord där:

   ```dotenv
   # Portar för webbservern och phpMyAdmin
   PORT=127.0.0.1:80
   PMA_PORT=127.0.0.1:8080

   # Databasanslutning
   DB_NAME=egytalk
   DB_USER=egytalk
   DB_PASSWORD=byt-mig
   DB_ROOT_PASSWORD=byt-mig

   # Nyckel som signerar sessionscookien
   SESSION_SECRET=byt-mig
   ```

   Lägg till raden `.env` i `.gitignore` om den saknas. Kör följande kommando så att Git slutar spåra filen. Filen ligger kvar på din dator. Om Git redan har slutat spåra filen gör kommandot ingenting.

   ```sh
   git rm --cached --ignore-unmatch .env
   ```

   De gamla värdena finns kvar i Git-historiken. Använd därför nya värden i produktion.

3. **Skapa en Compose-fil för produktion.** Filen innehåller bara det som skiljer sig från `docker-compose.yml`. Spara den som `compose.production.yaml` i rotmappen:

   ```yaml
   services:
     node-server:
       restart: unless-stopped
       command: sh -c "npm ci --omit=dev && exec npm start"
       env_file: !reset null
       environment:
         NODE_ENV: production
         DB_HOST: mariadb
         DB_NAME: ${DB_NAME:?Ange DB_NAME i .env}
         DB_USER: ${DB_USER:?Ange DB_USER i .env}
         DB_PASSWORD: ${DB_PASSWORD:?Ange DB_PASSWORD i .env}
         SESSION_SECRET: ${SESSION_SECRET:?Ange SESSION_SECRET i .env}

     mariadb:
       restart: unless-stopped
       environment:
         MYSQL_ROOT_PASSWORD: ${DB_ROOT_PASSWORD:?Ange DB_ROOT_PASSWORD i .env}
         MYSQL_DATABASE: ${DB_NAME:?Ange DB_NAME i .env}
         MYSQL_USER: ${DB_USER:?Ange DB_USER i .env}
         MYSQL_PASSWORD: ${DB_PASSWORD:?Ange DB_PASSWORD i .env}

     phpmyadmin:
       profiles: [verktyg]
   ```

   - `npm ci` installerar exakt de versioner som står i `package-lock.json`. `--omit=dev` utelämnar utvecklingsverktyg som Nodemon.[^npmci]
   - `env_file: !reset null` gör att Node.js inte får hela `.env`. Annars skulle webbapplikationen även få databasens root-lösenord. Under `environment` står i stället bara de värden som den behöver.[^reset] Använder din kod fler variabler lägger du till dem där.
   - `NODE_ENV: production` gör bland annat att Express inte visar felens detaljer för besökaren.[^nodeenv]
   - `restart: unless-stopped` startar om containern om den kraschar eller om servern startas om.
   - `profiles` gör att phpMyAdmin inte startar.[^profiles]

   MariaDB skapar databasen och användaren i `.env` när databasen startas första gången.[^mariadb] Heter din databas något annat än `egytalk` ändrar du `DB_NAME` och `DB_USER` i `.env` och namnen i kommandot som importerar databasen. `DB_USER` får inte vara `root`.

4. **Exportera databasen.** Databasfilerna i mappen `db` sparas inte i Git. Exportera därför `egytalk` i phpMyAdmin och spara filen som `sql/egytalk.sql`. Ta bara med påhittade användare.

5. **Spara i Git.** Kontrollera att `git ls-files .env` inte skriver ut något. Om du nyss slutade spåra filen visar `git status` den som borttagen. Kontrollera också att `www/package-lock.json` finns i repot. Gör sedan en commit och pusha.

### Alternativ 1: egen server

Läser du TE3INF driftsätter du i första hand på din egen server. Anslut till servern och installera Docker om du inte redan har gjort det; se [Konfigurera din webbserver](../../php/00-introduktion/webbserver-konfiguration.md).

1. Klona projektet till servern och gå till mappen. Byt ut adressen mot ditt repos:

   ```sh
   git clone git@github.com:anvandarnamn/slutprojekt.git
   cd slutprojekt
   ```

   Servern behöver en egen SSH-nyckel; se [GitHub med SSH-nycklar](../../../extra/git/github-med-ssh-nycklar.md).

2. Skapa `.env` från exempelfilen och öppna den:

   ```sh
   cp .env.example .env
   nano .env
   ```

   Ange `PORT=80` om projektet är det enda på servern. Kör du flera projekt behöver vart och ett en egen port; se [Flera webbapplikationer på en server](../../php/00-introduktion/webbserver-konfiguration.md#flera-webbapplikationer-på-en-server). Ersätt varje `byt-mig` med ett eget slumpat värde. Kommandot `openssl rand -hex 32` skapar ett.

3. Kör servern redan ett projekt från samma mall, till exempel från [moment 0](../00-introduktion/README.md)? Gå till det projektets mapp, stoppa det med `docker compose down` och gå sedan tillbaka till slutprojektets mapp. Mallen ger containrarna fasta namn, så projekten kan inte köras samtidigt. Vill du köra båda tar du bort raderna med `container_name` i `docker-compose.yml`.

   Starta webbplatsen med båda Compose-filerna:

   ```sh
   docker compose -f docker-compose.yml -f compose.production.yaml up -d
   ```

4. Första gången skapar MariaDB databasen. Det tar en stund, i Windows ofta ett par minuter. Följ loggen med `docker compose logs -f mariadb`, vänta tills raden `MariaDB init process done` följs av `ready for connections` och avsluta med <kbd>Ctrl</kbd>+<kbd>C</kbd>. Importera sedan tabellerna och innehållet:[^import]

   ```sh
   docker compose exec -T mariadb sh -c 'mariadb -u egytalk -p"$MYSQL_PASSWORD" egytalk' < sql/egytalk.sql
   ```

5. Öppna webbplatsen från din egen dator med serverns adress. Den svarar först när `npm ci` är klart. Följ loggen med `docker compose logs -f node-server`.

Servern använder HTTP, så logga bara in med påhittade uppgifter. Riktiga inloggningsuppgifter kräver [HTTPS](../04-sakerhet/sakerhet.md#krypterad-kommunikation-med-tls-och-https).

### Alternativ 2: produktionslik miljö på datorn

Har du ingen egen server driftsätter du i en ny mapp på din dator. Då visar du att webbplatsen går att installera från GitHub och att den fungerar med produktionens inställningar. Använder du Windows kör du kommandona i Git Bash eller WSL. Filen `.env` kan du redigera i VS Code i stället för med `nano`.

1. Stoppa utvecklingsmiljön med `docker compose down` i projektets mapp. Mallen ger containrarna fasta namn, så bara ett projekt kan köras åt gången.
2. Klona projektet till en ny mapp, utanför utvecklingsmappen:

   ```sh
   cd ..
   git clone git@github.com:anvandarnamn/slutprojekt.git slutprojekt-produktion
   cd slutprojekt-produktion
   ```

3. Följ steg 2–4 i alternativ 1, men behåll `PORT=127.0.0.1:80`.
4. Öppna `http://localhost`.

Kopiera inga filer från utvecklingsmappen. Saknas något i repot är det ett fel som du ska upptäcka nu. Rätta det i utvecklingsmappen, pusha och hämta ändringen med `git pull`.

### Kontrollera och uppdatera

Gå igenom checklistan när webbplatsen är igång. Spara den ifylld som `docs/driftsattning.md` i utvecklingsmappen:

```markdown
# Driftsättning

- Miljö: egen server / produktionslik miljö på datorn
- Datum:
- Version (från `git log --oneline -1`):

## Kontroller

- [ ] Startsidan visas, och det går att logga in.
- [ ] Ett nytt inlägg finns kvar efter `docker compose restart`.
- [ ] phpMyAdmin går inte att öppna på port 8080.
- [ ] `docker compose exec node-server printenv NODE_ENV` visar `production`.
- [ ] `.env` finns inte bland repots filer på GitHub.
- [ ] Alla hemliga värden i `.env` är utbytta.

## Uppdatering

Vad ändrades, och fungerade det efteråt?
```

Prova sedan att uppdatera webbplatsen. Gör en liten ändring i utvecklingsmappen, till exempel i sidfoten. Testa den, gör en commit och pusha.

Kör du alternativ 2 kan bara en av miljöerna vara igång åt gången. Byt miljö så här:

1. Stoppa produktionsmiljön med `docker compose down` i dess mapp. Databasen finns kvar i mappen `db`.
2. Starta utvecklingsmiljön med `docker compose up -d` i utvecklingsmappen och testa ändringen.
3. Stoppa utvecklingsmiljön med `docker compose down`.

Hämta sedan ändringen i produktionsmiljöns mapp och starta webbplatsen med båda Compose-filerna:

```sh
git pull
docker compose -f docker-compose.yml -f compose.production.yaml up -d
docker compose restart node-server
```

Kontrollera att ändringen syns. Utan Nodemon måste du starta om `node-server` för att den nya koden ska användas. Alla loggas då ut, eftersom sessionerna ligger i serverns minne.[^memorystore] Har du ändrat tabellerna måste du göra samma ändring i produktionens databas.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Use Compose in production](https://docs.docker.com/compose/how-tos/production/) beskriver hur du anpassar Docker Compose för produktion.
- 📖 [Security Best Practices for Express](https://expressjs.com/en/advanced/best-practice-security.html) beskriver hur du skyddar Express-applikationer i produktion.

[^gdpr]: Dataskyddsförordningen (GDPR) gäller när personuppgifter behandlas. 🌐 [Integritetsskyddsmyndigheten](https://www.imy.se/) har vägledning.

[^readme]: Se 📖 [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) i GitHubs dokumentation.

[^import]: `-T` gör att kommandot kan läsa från en fil i stället för från terminalen. Kör det i Bash. PowerShell saknar stöd för `<`, så använd Git Bash eller WSL i Windows. Se 📖 [docker compose exec](https://docs.docker.com/reference/cli/docker/compose/exec/).

[^check]: Se 📖 [node --check](https://nodejs.org/api/cli.html#-c---check) i Node.js dokumentation.

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Kursen använder npm eftersom det följer med Node.js.

[^npmci]: Se 📖 [npm ci](https://docs.npmjs.com/cli/commands/npm-ci).

[^reset]: `!reset` tar bort en inställning från den första Compose-filen. Se 📖 [Merge Compose files](https://docs.docker.com/reference/compose-file/merge/#reset-value).

[^nodeenv]: Se 📖 [Error Handling](https://expressjs.com/en/guide/error-handling.html) i Express dokumentation.

[^profiles]: Se 📖 [Using profiles with Compose](https://docs.docker.com/compose/how-tos/profiles/).

[^mariadb]: Värdena används bara när mappen `db` är tom. Se 💻 [MariaDB:s avbildning](https://hub.docker.com/_/mariadb).

[^memorystore]: express-session skriver därför en varning om `MemoryStore` i loggen när `NODE_ENV` är `production`. Större webbplatser sparar sessionerna i till exempel en databas. Se 💻 [express-session](https://github.com/expressjs/session#compatible-session-stores).
