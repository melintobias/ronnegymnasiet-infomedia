---
titel: JavaScript och API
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
taggar: [javascript, api, json, fetch, rest]
---

# JavaScript och API

_Webbutveckling 2 · Moment 3 · JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Vi kommer att arbeta mycket med formatet JSON i momentet. Firefox visar JSON formaterat och sökbart direkt, och Chromium har en kryssruta för att formatera texten (_Pretty print_). Vill du ha fler funktioner kan du installera ett tillägg, till exempel [JSON Formatter](https://chromewebstore.google.com/detail/json-formatter/bcjindcccaagfpapjjmafapmmgkkhgoa) för Chromium.

Exempel som du bör testa själv är markerade med 🛠️.

## API

Ett **API** (_Application Programming Interface_) är ett gränssnitt som låter olika program eller system kommunicera med varandra. Det fungerar som en mellanhand som gör att data kan delas på ett strukturerat sätt, till exempel när en webbsida hämtar data från en server.

### REST och HTTP-API:er

**REST** är en arkitekturstil för distribuerade system. Ett REST-API identifierar resurser och överför representationer av dem med ett enhetligt gränssnitt. Exemplen i det här dokumentet använder HTTP-API:er.[^rest]

HTTP har metoder som `GET`, `POST`, `PUT`, `PATCH` och `DELETE`. `GET` är standard i `fetch()` och används normalt när du öppnar en adress i webbläsaren.

Många API:er går att testa direkt i webbläsaren, med metoden GET. Webbläsaren anropar API:et, som skickar tillbaka ett resultat. Testa med kursens egna test-API:er.

**Exempel 1**

Anropet <https://data.egyweb.se/api/getName.php> returnerar namnet ”Henrik Bygren”.

![Svaret från getName.php i webbläsaren: name Henrik Bygren](../.img/03-javascript/js-api-getname.png)

**Exempel 2: Skicka data till API:et**

Anropet <https://data.egyweb.se/api/celsiusToFahrenheit.php?temp=20> skickar med `temp=20` till API:et, som räknar om 20 grader Celsius till Fahrenheit (68).

![Svaret från celsiusToFahrenheit.php i webbläsaren: fahrenheit 68](../.img/03-javascript/js-api-celsius.png)

### Endpoints

De olika sökvägarna i ett API kallas API:ets _endpoints_. På <https://data.egyweb.se/api/world/> finns till exempel ett API med tre endpoints, en för varje fil.

![Katalogen /api/world/ med filerna country.php, getcities.php och getcountries.php](../.img/03-javascript/js-api-endpoints.png)

### Testa API:er med Postman eller EchoAPI

För att testa API:er med andra metoder än GET kan du installera tillägget **Postman** eller **EchoAPI** i VS Code. Postman är mest känt, men kräver ett konto. EchoAPI kräver ingen inloggning, och det är det jag rekommenderar i kursen.

### API:er med JavaScript

Vi använder JavaScript för att kommunicera med API:er. I kursen Webbserverprogrammering skapar vi egna API:er.

Arbetsgången är:

1. En webbsida anropar ett API (en endpoint) med JavaScript.
2. API:et svarar med data i formatet JSON.
3. JavaScript-koden uppdaterar sidan med datan från API:et.

## JSON (JavaScript Object Notation)

JSON är ett lättläst textformat för att skicka och ta emot data, till exempel i REST API:er. Det är i dag det vanligaste formatet för datautbyte på webben, och svaret från ett API är oftast JSON. Därför är det viktigt att kunna hantera JSON med JavaScript.

Syntaxen bygger på hur objekt skrivs i JavaScript, men JSON är text och kan användas i alla programmeringsspråk.[^json]

### Struktur och enkla JSON-objekt

Ett JSON-objekt skrivs mellan klammerparenteserna `{` och `}`. Datan består av par med en nyckel och ett värde. Nyckeln skrivs alltid inom dubbla citattecken.

```json
{ "nyckel": "värde" }
```

Ett objekt kan innehålla flera par. De separeras med kommatecken:

```json
{ "nyckel_1": "värde_1", "nyckel_2": "värde_2", "nyckel_3": "värde_3" }
```

Samma struktur med ett verkligt innehåll:

```json
{ "id": 1, "namn": "Henrik Bygren", "telefon": "234 23" }
```

En JSON-sträng omvandlas till ett JavaScript-objekt med `JSON.parse()`:

```js
const person = JSON.parse(
  '{"id": 1, "namn": "Henrik Bygren", "telefon": "234 23"}',
);
```

Värdena i objektet nås med punktnotation:

```js
person.id; // 1
person.namn; // "Henrik Bygren"
person.telefon; // "234 23"
```

#### Exempel 1 🛠️

Exemplet läser in ett JSON-objekt och skriver ut innehållet på sidan. Funktionen `print()` skapar ett `p`-element för varje rad. `JSON.parse()` omvandlar strängen till ett objekt. Egentligen hade det inte behövts här, eftersom objektet lika gärna kunde ha skrivits direkt i JavaScript.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>JSON</title>
  </head>
  <body>
    <script>
      function print(text) {
        const p = document.createElement("p");
        p.textContent = text;
        document.body.appendChild(p);
      }

      const person = JSON.parse(
        '{"id": 1, "namn": "Henrik Bygren", "telefon": "234 23"}',
      );
      print(person.id);
      print(person.namn);
      print(person.telefon);
    </script>
  </body>
</html>
```

### JSON-array

Ofta kommer JSON i form av en array med objekt:

```json
[
  { "id": 1, "namn": "Henrik Bygren", "telefon": "234 23" },
  { "id": 2, "namn": "Mia Larsson", "telefon": "233 22" },
  { "id": 3, "namn": "Karl Johansson", "telefon": "322 33" }
]
```

Arrayen skrivs mellan `[` och `]`, och objekten separeras med kommatecken.

Så här läser du in en JSON-array:

```js
const persons = JSON.parse(
  '[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},{"id":2,"namn":"Mia Larsson","telefon":"233 22"},{"id":3,"namn":"Karl Johansson","telefon":"322 33"}]',
);
```

Värdet för nyckeln `namn` i det tredje objektet nås med:

```js
persons[2].namn; // "Karl Johansson"
```

#### Exempel 2 🛠️

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>JSON-array</title>
  </head>
  <body>
    <script>
      function print(text) {
        const p = document.createElement("p");
        p.textContent = text;
        document.body.appendChild(p);
      }

      const persons = JSON.parse(
        '[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},{"id":2,"namn":"Mia Larsson","telefon":"233 22"},{"id":3,"namn":"Karl Johansson","telefon":"322 33"}]',
      );
      for (let i = 0; i < persons.length; i++) {
        print(persons[i].id);
        print(persons[i].namn);
        print(persons[i].telefon);
        document.body.appendChild(document.createElement("hr"));
      }
    </script>
  </body>
</html>
```

### Nästlade JSON-objekt

När man anropar ett API får man ofta tillbaka JSON som vid första anblick har en komplicerad struktur. Det beror på att objekt kan innehålla andra objekt och arrayer.

Här är ett exempel på en mer sammansatt struktur, med indrag för att den ska bli lättare att läsa:

```json
[
  {
    "pid": 2,
    "uid": "faffa3ed-da9d-4c31-a655-5dd1ee1e47e9",
    "post_txt": "Hej node",
    "date": "2022-10-21 06:23:20",
    "firstname": "Henrik",
    "surname": "Bygren",
    "comments": [
      {
        "comment_txt": "Funkar",
        "date": "2022-10-21 06:26:08",
        "uid": "caada3ed-da9d-4c31-a655-5dd1ee1e47e9",
        "firstname": "Lisa",
        "surname": "Johansson"
      },
      {
        "comment_txt": "Kul att det fungerar även för dig",
        "date": "2022-10-18 03:01:15",
        "uid": "faffa3ed-da9d-4c31-a655-5dd1ee1e47e9",
        "firstname": "Henrik",
        "surname": "Bygren"
      }
    ]
  },
  {
    "pid": 7,
    "uid": "faffa3ed-da9d-4c31-a655-5dd1ee1e47e9",
    "post_txt": "I kväll skall jag på fest!",
    "date": "2022-10-18 02:50:22",
    "firstname": "Henrik",
    "surname": "Bygren",
    "comments": [
      {
        "comment_txt": "Intressant!",
        "date": "2022-10-18 03:01:15",
        "uid": "caada3ed-da9d-4c31-a655-5dd1ee1e47e9",
        "firstname": "Lisa",
        "surname": "Johansson"
      }
    ]
  }
]
```

Exemplet är svaret från ett API-anrop mot EgyTalk, som vi arbetar med i kursen Webbserverprogrammering. Arrayen innehåller alla inlägg som användaren Henrik Bygren har skrivit, med tillhörande kommentarer.

Arrayen består av två inlägg, på index 0 och 1. Varje inlägg har i sin tur en array med kommentarer, `comments`.

#### Exempel 3 🛠️

Koden skriver ut alla inlägg med tillhörande kommentarer. Variabeln `posts` innehåller JSON-datan ovan, men utan radbrytningar och indrag.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Inlägg i JSON-format</title>
  </head>
  <body>
    <script>
      function print(text) {
        const p = document.createElement("p");
        p.textContent = text;
        document.body.appendChild(p);
      }

      const posts = JSON.parse(
        '[{"pid":2,"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","post_txt":"Hej node","date":"2022-10-21 06:23:20","firstname":"Henrik","surname":"Bygren","comments":[{"comment_txt":"Funkar","date":"2022-10-21 06:26:08","uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Lisa","surname":"Johansson"},{"comment_txt":"Kul att det fungerar även för dig","date":"2022-10-18 03:01:15","uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Henrik","surname":"Bygren"}]},{"pid":7,"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","post_txt":"I kväll skall jag på fest!","date":"2022-10-18 02:50:22","firstname":"Henrik","surname":"Bygren","comments":[{"comment_txt":"Intressant!","date":"2022-10-18 03:01:15","uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Lisa","surname":"Johansson"}]}]',
      );

      for (let i = 0; i < posts.length; i++) {
        print("Namn: " + posts[i].firstname + " " + posts[i].surname);
        print("Datum: " + posts[i].date);
        print("Inlägg: " + posts[i].post_txt);
        // Skriver ut kommentarerna
        if (posts[i].comments.length > 0) {
          print("-- KOMMENTARER --");
        }
        for (let j = 0; j < posts[i].comments.length; j++) {
          print("Kommentar: " + posts[i].comments[j].comment_txt);
          print(
            "Av: " +
              posts[i].comments[j].firstname +
              " " +
              posts[i].comments[j].surname,
          );
        }
        document.body.appendChild(document.createElement("hr"));
      }
    </script>
  </body>
</html>
```

Looparna kan skrivas kortare och tydligare med `for...of` eller `forEach`. Ersätt looparna i exemplet ovan med någon av varianterna nedan.

**Med for...of**

```js
for (const post of posts) {
  print("Namn: " + post.firstname + " " + post.surname);
  print("Datum: " + post.date);
  print("Inlägg: " + post.post_txt);
  // Skriver ut kommentarerna
  if (post.comments.length > 0) {
    print("-- KOMMENTARER --");
  }
  for (const comment of post.comments) {
    print("Kommentar: " + comment.comment_txt);
    print("Av: " + comment.firstname + " " + comment.surname);
  }
  document.body.appendChild(document.createElement("hr"));
}
```

**Med forEach**

```js
posts.forEach((post) => {
  print("Namn: " + post.firstname + " " + post.surname);
  print("Datum: " + post.date);
  print("Inlägg: " + post.post_txt);
  if (post.comments.length > 0) {
    print("-- KOMMENTARER --");
  }
  post.comments.forEach((comment) => {
    print("Kommentar: " + comment.comment_txt);
    print("Av: " + comment.firstname + " " + comment.surname);
  });
  document.body.appendChild(document.createElement("hr"));
});
```

## JavaScript och API:er

### Kund-API:et

Vi utgår från API:et <https://data.egyweb.se/api/company>, som har fyra endpoints:

| Endpoint             | Funktion                           | Metod  |
| -------------------- | ---------------------------------- | ------ |
| `createCustomer.php` | Skapar en ny kund                  | POST   |
| `readCustomer.php`   | Hämtar en specifik kund eller alla | GET    |
| `updateCustomer.php` | Uppdaterar en kunds uppgifter      | PUT    |
| `deleteCustomer.php` | Tar bort en kund                   | DELETE |

API:et erbjuder **CRUD** (_create, read, update, delete_). I `fetch()` anger du en metod när anropet ska använda något annat än `GET`.

API:et arbetar mot tabellen `customer`. Från början innehåller den följande kunder, men innehållet ändras när ni testar API:et:

| id  | name             | street         | zipcode | city      | phone       |
| :-: | ---------------- | -------------- | ------- | --------- | ----------- |
|  1  | Anna Andersson   | Storgatan 12   | 111 52  | Stockholm | 070-1234567 |
|  2  | Benny Berg       | Kaptensgatan 5 | 413 02  | Göteborg  | 073-9876543 |
|  3  | Clara Dahl       | Sveavägen 78   | 113 59  | Stockholm | 076-5551234 |
|  4  | David Eriksson   | Lundavägen 22  | 212 24  | Malmö     | 070-4445678 |
|  5  | Emma Fredriksson | Kungsgatan 15  | 753 32  | Uppsala   | 072-3219876 |

#### Dokumentation

Ett API måste ha en dokumentation som beskriver hur det används. Vid första anblicken kan den verka obegriplig, men ju mer du arbetar mot API:er desto lättare blir det att förstå hur anropen ska göras.

Dokumentationen för kundregistret: <https://data.egyweb.se/api/company/doc.html>

### fetch

I JavaScript anropar du ett API (en endpoint) med funktionen `fetch`. Anropet kan använda metoderna GET, POST, PUT, PATCH och DELETE. GET är standard, och det är den metoden webbläsaren har använt i de tidigare exemplen.

`fetch` är asynkron och returnerar ett promise. Med `await` väntar den aktuella funktionen på svaret innan den fortsätter. Använd `await` i en `async`-funktion eller på toppnivån i en JavaScript-modul. Se [Fördjupning i JavaScript](js-fordjupning.md#async-och-await).

```js
async function fetchCustomers() {
  const url = "https://data.egyweb.se/api/company/readCustomer.php";
  const response = await fetch(url);
}

fetchCustomers(); // Anropar API:et
```

Svaret från `fetch` innehåller en statuskod. Kontrollera `response.ok` före behandling av ett lyckat svar. Läs sedan JSON-innehållet med det asynkrona anropet `response.json()`. [Fetch-standarden](https://fetch.spec.whatwg.org/#fetch-method).

```js
async function fetchCustomers() {
  const url = "https://data.egyweb.se/api/company/readCustomer.php";
  const response = await fetch(url);
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const customers = await response.json();
  console.log(customers);
}

fetchCustomers().catch((error) => console.error("Kunde inte läsa kunderna.", error));
```

### readCustomer.php med fetch (READ – GET)

Exemplen använder endpointen <https://data.egyweb.se/api/company/readCustomer.php>.

#### Exempel 4 🛠️

All data från API:et skrivs ut i konsolen.

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>API i konsolen</title>
  </head>
  <body>
    <h1>Kunder</h1>
    <main>
      <p><i>Se resultatet i konsolen. Välj Inspektera i webbläsaren.</i></p>
    </main>
    <script>
      async function getCustomers() {
        const url = "https://data.egyweb.se/api/company/readCustomer.php";
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const customers = await response.json();
        for (const customer of customers) {
          console.log("Namn: " + customer.name);
          console.log(
            "Adress: " +
              customer.address.street +
              ", " +
              customer.address.zipcode +
              " " +
              customer.address.city,
          );
          console.log("Telefon: " + customer.phone);
          console.log("-------------------------------");
        }
      }

      getCustomers().catch((error) => console.error("Kunde inte läsa kunderna.", error));
    </script>
  </body>
</html>
```

#### Exempel 5 🛠️

Här bygger JavaScript-koden upp synliga element på webbsidan. Det är inte helt enkelt. Jag visar det främst för att du ska förstå varför man nästan alltid använder ett ramverk som SvelteKit, React, Angular eller Vue för front-end-utveckling. Efter koden visar jag hur samma sak ser ut i SvelteKit.

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>API</title>
    <style>
      article {
        border-bottom: 1px dashed gray;
      }
    </style>
  </head>
  <body>
    <h1>Kunder</h1>
    <main>
      <section id="customers"><!-- Innehåll --></section>
    </main>
    <script>
      async function getCustomers() {
        const url = "https://data.egyweb.se/api/company/readCustomer.php";
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const customers = await response.json();
        renderCustomers(customers);
      }

      function renderCustomers(customers) {
        const section = document.getElementById("customers");
        for (const customer of customers) {
          const article = document.createElement("article");

          const pName = document.createElement("p");
          pName.textContent = "Namn: " + customer.name;
          article.appendChild(pName);

          const address = document.createElement("address");
          address.append(
            customer.address.street,
            document.createElement("br"),
            customer.address.zipcode + " " + customer.address.city,
          );
          article.appendChild(address);

          section.appendChild(article);
        }
      }

      getCustomers().catch((error) => {
        document.getElementById("customers").textContent = "Kunde inte läsa kunderna.";
        console.error(error);
      });
    </script>
  </body>
</html>
```

`append()` kan lägga till flera noder på en gång, både element och text. Text som läggs till på det sättet tolkas aldrig som HTML.[^append]

I SvelteKit hade samma sida kunnat se ut så här. HTML och JavaScript ligger i samma fil, och koden blir betydligt enklare, kortare och mer strukturerad. När SvelteKit kompilerar sidan skapas kod som liknar den ovan.[^await-block]

```svelte
<script>
  async function getCustomers() {
    const url = "https://data.egyweb.se/api/company/readCustomer.php";
    const response = await fetch(url);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return response.json();
  }
</script>

<section>
  {#await getCustomers() then customers}
    {#each customers as customer}
      <p>{customer.name}</p>
      <address>
        {customer.address.street}<br />
        {customer.address.zipcode + " " + customer.address.city}
      </address>
      <hr />
    {/each}
  {:catch error}
    <p>Kunde inte läsa kunderna. {error.message}</p>
  {/await}
</section>
```

### createCustomer.php med fetch (CREATE – POST)

För att skicka data till ett API med metoden POST anger du metoden och datan i ett objekt som andra parameter till `fetch()`:

```js
const response = await fetch(url, {
  method: "POST",
  body: data, // Formulärdatan
});
```

Övriga endpoints kräver dessutom en API-nyckel, en så kallad _token_, för att skydda API:et mot obehörig användning. Det finns många sätt att autentisera sig mot ett API. Ett vanligt sätt är att skicka nyckeln i HTTP-huvudet `Authorization` (_headers_), som nedan.

**API-nyckel:** Nyckeln till kund-API:et finns i [ett separat dokument](https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing). I exemplen står `DIN-API-NYCKEL` där nyckeln ska skrivas in.

**fetch med POST och formulär**

```js
const form = document.getElementById("addCustomerForm");
const data = new FormData(form);
const apiKey = "DIN-API-NYCKEL";
const url = "https://data.egyweb.se/api/company/createCustomer.php";
const response = await fetch(url, {
  headers: {
    Authorization: "Key " + apiKey,
  },
  method: "POST",
  body: data, // Formulärdatan
});
```

#### Exempel 6 🛠️

Exemplet lägger till en kund med API:et. API-nyckeln ligger i en egen fil, `js/apiKey.js`, som importeras som en modul:[^nyckel]

**js/apiKey.js**

```js
export const apiKey = "DIN-API-NYCKEL";
```

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>CREATE</title>
    <script type="module">
      import { apiKey } from "./js/apiKey.js";

      const form = document.getElementById("addCustomerForm");
      form.addEventListener("submit", createCustomer);

      async function createCustomer(e) {
        // Förhindrar att formuläret laddar om sidan
        e.preventDefault();

        // FormData skickar formulärdatan som multipart/form-data
        const data = new FormData(form);
        const url = "https://data.egyweb.se/api/company/createCustomer.php";
        const response = await fetch(url, {
          headers: {
            Authorization: "Key " + apiKey,
          },
          method: "POST",
          body: data,
        });
        const result = await response.json();

        if (response.ok) {
          console.log(
            "Kund tillagd med id: " + result.id + ", namn: " + result.name,
          );
          form.reset(); // Tömmer formuläret
        } else {
          console.log("Fel: " + response.status);
        }
      }
    </script>
  </head>
  <body>
    <h1>Lägg till ny kund</h1>
    <form id="addCustomerForm">
      <label for="name">Namn:</label>
      <input type="text" id="name" name="name" required />
      <label for="phone">Telefon:</label>
      <input type="text" id="phone" name="phone" required />
      <label for="street">Gatuadress:</label>
      <input type="text" id="street" name="street" required />
      <label for="zipcode">Postnummer:</label>
      <input type="text" id="zipcode" name="zipcode" required />
      <label for="city">Ort:</label>
      <input type="text" id="city" name="city" required />
      <button type="submit">Lägg till kund</button>
    </form>
    <p>Resultatet skrivs ut i konsolen!</p>
  </body>
</html>
```

Skriptet ligger i `head`. Det går bra eftersom moduler körs först när hela HTML-dokumentet är inläst. Kom ihåg att moduler kräver att sidan visas via en webbserver, till exempel Live Server i VS Code.

Kontrollera att de nya kunderna har lagts till genom att öppna <https://data.egyweb.se/api/company/readCustomer.php> i webbläsaren. Nya kunder hamnar sist i listan.

Det finns ett [fullständigt exempel med CSS och felhantering](kund-api-kod.md).

> [!NOTE]
> `createCustomer.php` kan även anropas med en JSON-body, som beskrivs i nästa avsnitt.

### updateCustomer.php med fetch (UPDATE – PUT)

Kursens endpoint accepterar `PUT` med bara de kundfält som ska ändras, tillsammans med kundens ID. Det är kurs-API:ets kontrakt. I HTTP betyder `PUT` normalt att skapa eller ersätta resursens tillstånd, medan `PATCH` används för att beskriva partiella ändringar. [RFC 9110 om PUT](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.4) och [RFC 5789 om PATCH](https://www.rfc-editor.org/rfc/rfc5789.html#section-2).

`JSON.stringify()` gör om ett JavaScript-objekt till en JSON-sträng, alltså tvärtom mot `JSON.parse()`.

**fetch med PUT**

```js
const data = { id: 2, name: "Lisa Lisadotter", zipcode: "222 22" };
const apiKey = "DIN-API-NYCKEL";
const url = "https://data.egyweb.se/api/company/updateCustomer.php";
const response = await fetch(url, {
  headers: {
    Authorization: "Key " + apiKey,
    "Content-Type": "application/json",
  },
  method: "PUT",
  body: JSON.stringify(data),
});
```

#### Exempel 7 🛠️

Exemplet ändrar `name` och `zipcode` för kunden med `id` 2. Byt gärna kund och vad som ska ändras.

> [!IMPORTANT]
> Många använder samma API samtidigt, så det finns risk för krockar. Be din lärare att återställa API:et efter dina tester.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>UPDATE PUT</title>
  </head>
  <body>
    <h1>Testa att uppdatera en kund (PUT)</h1>
    <p>
      Se resultatet:
      <a href="https://data.egyweb.se/api/company/readCustomer.php?id=2">
        https://data.egyweb.se/api/company/readCustomer.php?id=2
      </a>
    </p>
    <script>
      async function updateCustomer() {
        const data = { id: 2, name: "Lisa Lisadotter", zipcode: "222 22" };
        const url = "https://data.egyweb.se/api/company/updateCustomer.php";
        const apiKey = "DIN-API-NYCKEL";
        const response = await fetch(url, {
          headers: {
            Authorization: "Key " + apiKey,
            "Content-Type": "application/json",
          },
          method: "PUT",
          body: JSON.stringify(data),
        });
        const result = await response.json();

        if (response.ok) {
          console.log("Uppdaterat", result);
        } else {
          console.log("Fel: " + response.status, result);
        }
      }

      updateCustomer();
    </script>
  </body>
</html>
```

Det finns ett [fullständigt exempel med CSS och felhantering](kund-api-kod.md).

### deleteCustomer.php med fetch (DELETE – DELETE)

Endpointen tar bort kunden med ett visst `id`. Metoden är DELETE, och datan skickas som en JSON-body.

```js
const data = { id: 1 };
const apiKey = "DIN-API-NYCKEL";
const url = "https://data.egyweb.se/api/company/deleteCustomer.php";
const response = await fetch(url, {
  headers: {
    Authorization: "Key " + apiKey,
  },
  method: "DELETE",
  body: JSON.stringify(data),
});
```

#### Exempel 8 🛠️

Exemplet tar bort kunden med `id` 1. Byt gärna `id`, och be din lärare att återställa API:et efter dina tester.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>DELETE</title>
  </head>
  <body>
    <h1>Testa att ta bort en kund (DELETE)</h1>
    <p>
      Se resultatet:
      <a href="https://data.egyweb.se/api/company/readCustomer.php">
        https://data.egyweb.se/api/company/readCustomer.php
      </a>
    </p>
    <script>
      async function deleteCustomer() {
        const data = { id: 1 };
        const apiKey = "DIN-API-NYCKEL";
        const url = "https://data.egyweb.se/api/company/deleteCustomer.php";
        const response = await fetch(url, {
          headers: {
            Authorization: "Key " + apiKey,
          },
          method: "DELETE",
          body: JSON.stringify(data),
        });
        const result = await response.json();

        if (response.ok) {
          console.log("Borttagen", result);
        } else {
          console.log("Fel: " + response.status, result);
        }
      }

      deleteCustomer();
    </script>
  </body>
</html>
```

## Inloggning med POST

Exemplet bygger på ett annat API, <https://data.egyweb.se/api/auth.php>. API:et tar emot nycklarna `user` och `pwd` och returnerar antingen `{"success": true}` eller `{"success": false}`. Om `user` är `admin` och `pwd` är `12345` blir resultatet `true`.

#### Exempel 9 🛠️

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Inloggning</title>
  </head>
  <body>
    <form method="post" id="authForm">
      <label for="user">Användarnamn</label>
      <input type="text" id="user" name="user" />
      <label for="pwd">Lösenord</label>
      <input type="password" id="pwd" name="pwd" />
      <button type="submit">Kontrollera</button>
    </form>
    <script>
      const form = document.getElementById("authForm");
      form.addEventListener("submit", (e) => {
        e.preventDefault();
        const user = document.getElementById("user").value;
        const pwd = document.getElementById("pwd").value;
        auth(user, pwd);
      });

      async function auth(user, pwd) {
        const data = new FormData();
        data.append("user", user);
        data.append("pwd", pwd);
        const url = "https://data.egyweb.se/api/auth.php";
        const response = await fetch(url, {
          method: "POST",
          body: data,
        });
        const check = await response.json();
        console.log(check.success);
      }
    </script>
  </body>
</html>
```

Raderna som skapar `FormData` kan skrivas kortare. Om du skickar med formuläret hämtar `FormData` alla fält som har ett `name`:

```js
const data = new FormData();
data.append("user", user);
data.append("pwd", pwd);
```

Ersätt med följande rad.

```js
const data = new FormData(form);
```

Vid inloggning används ofta sessioner och cookies. Då måste du lägga till inställningen `credentials` för att webbläsaren ska skicka med och spara cookies:[^credentials]

```js
const response = await fetch(url, {
  method: "POST",
  body: data,
  credentials: "include",
});
```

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

### Presentationer

- [DOM och JavaScript](dom-och-javascript.md): DOM-trädet och hur JavaScript läser in, ändrar och skapar dokumentobjekt.
- [JSON – Ett utbytesformat](json.md): JSON-formatets uppbyggnad och användning.
- [API och JavaScript](api-och-javascript.md): Hur JavaScript hämtar data från API:er.

### Dokument

- [Grunder i JavaScript](js-grunder.md): DOM, variabler, händelsehantering, funktioner och loopar med många exempel.
- [Fördjupning i JavaScript](js-fordjupning.md): Variabler, funktioner och loopar i sammandrag samt asynkrona funktioner och moduler.
- [Uppgifter att redovisa](uppgifter.md): Momentets uppgifter i JavaScript.

### Kod och filer

- [Fullständigt exempel med CSS och felhantering](kund-api-kod.md): Sidor som lägger till och uppdaterar kunder med kund-API:et.

### Externa resurser

- [Kund-API:ets dokumentation](https://data.egyweb.se/api/company/doc.html): Beskrivning av kursens kund-API och dess endpoints.
- [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch): MDN:s guide till `fetch`.
- [Working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON): MDN:s introduktion till JSON i JavaScript.

[^rest]: REST står för _Representational State Transfer_. [Roy Fieldings beskrivning av REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm).

[^json]: MDN, [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON). Tidigare stod det att JSON är det format som JavaScript lagrar sina objekt i. Det stämmer inte: objekt i JavaScript kan till exempel innehålla funktioner, vilket JSON inte kan.

[^append]: MDN, [Element: append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append). Tidigare samlade exemplet artiklarna i ett `DocumentFragment` och skrev adressen med `innerHTML`. Med `innerHTML` kan data från ett API innehålla HTML-kod som körs på sidan.

[^await-block]: Svelte, [{#await ...}](https://svelte.dev/docs/svelte/await). I SvelteKit hämtar man oftast data i en `load`-funktion i stället, vilket du lär dig i [momentet SvelteKit och API](../05-sveltekit-api/sveltekit-api.md).

[^nyckel]: En nyckel i JavaScript-kod som körs i webbläsaren är alltid synlig för den som besöker sidan. Riktiga API-nycklar ska därför ligga på servern. Lägg heller aldrig `apiKey.js` i ett publikt Git-repo, utan lägg till filen i `.gitignore`.

[^credentials]: MDN, [RequestInit: credentials](https://developer.mozilla.org/en-US/docs/Web/API/RequestInit#credentials). När API:et ligger på en annan domän måste servern även tillåta det med CORS-huvudet `Access-Control-Allow-Credentials`.
