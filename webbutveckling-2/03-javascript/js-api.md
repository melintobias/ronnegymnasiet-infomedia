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
licens: CC-BY-NC-SA-4.0
---

# JavaScript och API

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Vi kommer att arbeta mycket med formatet JSON i momentet. Firefox visar JSON formaterat och sökbart direkt, och Chromium har en kryssruta för att formatera texten (_Pretty print_).

Exempel som du bör testa själv är markerade med 🛠️.

## API

Ett **API** (_Application Programming Interface_) är ett gränssnitt som låter olika program eller system kommunicera med varandra. Det fungerar som en mellanhand som gör att data kan delas på ett strukturerat sätt, till exempel när en webbsida hämtar data från en server.

### REST och HTTP-API:er

**REST** är en arkitekturstil för distribuerade system. Ett REST-API identifierar resurser och överför representationer av dem med ett enhetligt gränssnitt. Exemplen i det här dokumentet använder HTTP-API:er.[^rest]

HTTP har metoder som `GET`, `POST`, `PUT`, `PATCH` och `DELETE`. `GET` är standard i `fetch()` och används normalt när du öppnar en adress i webbläsaren.

Många API:er går att testa direkt i webbläsaren, med metoden GET. Webbläsaren anropar API:et, som skickar tillbaka ett resultat. Testa med kursens egna test-API:er.

**Exempel 1**

Anropet 💻 <https://data.egyweb.se/api/getName.php> returnerar namnet ”Henrik Bygren”.

![Svaret från getName.php i webbläsaren: name Henrik Bygren](../.img/03-javascript/js-api-getname.png)

**Exempel 2: Skicka data till API:et**

Anropet 💻 <https://data.egyweb.se/api/celsiusToFahrenheit.php?temp=20> skickar med `temp=20` till API:et, som räknar om 20 grader Celsius till Fahrenheit (68).

![Svaret från celsiusToFahrenheit.php i webbläsaren: fahrenheit 68](../.img/03-javascript/js-api-celsius.png)

### Endpoints

De olika sökvägarna i ett API kallas API:ets _endpoints_. På 💻 <https://data.egyweb.se/api/world/> finns till exempel ett API med tre endpoints, en för varje fil.

![Katalogen /api/world/ med filerna country.php, getcities.php och getcountries.php](../.img/03-javascript/js-api-endpoints.png)

### Testa API:er med Postman eller EchoAPI

För att testa API:er med andra metoder än GET kan du installera tillägget **Postman** eller **EchoAPI** i VS Code. Postman är mest känt, men kräver ett konto. EchoAPI kräver ingen inloggning, och det är det jag rekommenderar i kursen.

### API:er med JavaScript

Vi använder JavaScript för att kommunicera med API:er. I kursen Webbserverprogrammering skapar vi egna API:er.

Arbetsgången är:

1. En webbsida anropar ett API (en endpoint) med JavaScript.
2. API:et svarar med data i formatet JSON.
3. JavaScript-koden uppdaterar sidan med datan från API:et.

### Ett eget API i PHP

Ett enkelt API behöver bara en PHP-fil som skriver ut ett svar med `echo`. Adressen till filen är API:ets endpoint. Du kan öppna den i webbläsaren eller anropa den med JavaScript. Svaret bör vara JSON, och huvudet `Content-Type` talar om det för den som anropar.

**api/getName.php**

```php
<?php
header('Content-Type: application/json; charset=utf-8');
echo '{"name": "Henrik Bygren"}';
```

Ett API som alltid svarar samma sak är inte så användbart. Med metoden GET kan du skicka med data i adressen. Skriv ett frågetecken efter adressen och sedan nyckel och värde. Flera par skiljs åt med `&`. Testa länkarna:

- 💻 <https://data.egyweb.se/api/getName.php?name=Henrik>
- 💻 <https://data.egyweb.se/api/getName.php?name=Lisa&city=Ängelholm>

I PHP läser du värdena med `$_GET`, och med metoden POST hamnar de i `$_POST`. API:et nedan räknar om grader Celsius till Fahrenheit och tar emot temperaturen med båda metoderna. `json_encode()` gör om en PHP-array till JSON.[^nan]

**api/celsiusToFahrenheit.php**

```php
<?php
$temp = $_POST['temp'] ?? $_GET['temp'] ?? null;
$fahrenheit = is_numeric($temp) ? 1.8 * $temp + 32 : null;

header('Content-Type: application/json; charset=utf-8');
echo json_encode(['fahrenheit' => $fahrenheit]);
```

Anropa ditt eget API med till exempel `api/celsiusToFahrenheit.php?temp=20`. Sökvägen beror på var filen ligger på din server.

Ett riktigt API hämtar oftast data från en databas. Kursens API 💻 <https://data.egyweb.se/api/getCountry.php?name=Sw> söker till exempel efter länder i databasen `world`. Hur du hämtar data från MySQL med PHP och gör om resultatet till JSON finns i [PHP och MySQL](../../webbserverprogrammering-1/php/06-php-och-mysql/php-och-mysql.md) i kursen Webbserverprogrammering 1.

### Anrop från andra domäner (CORS)

Webbläsaren låter som standard inte JavaScript läsa svar från en annan domän än sidans egen. Ett API som ska gå att anropa från andra domäner måste tillåta det med HTTP-huvudet `Access-Control-Allow-Origin`. I PHP lägger du raden före `echo`:

```php
header('Access-Control-Allow-Origin: *');
```

`*` tillåter alla domäner. Det är för frikostigt för de flesta API:er. Ange hellre den domän som får anropa API:et, till exempel `https://www.example.com`. Kursens test-API:er på data.egyweb.se skickar `*`, och därför fungerar exemplen från vilken sida som helst.[^cors]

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

Vi utgår från API:et 💻 <https://data.egyweb.se/api/company>, som har fyra endpoints:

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

Dokumentationen för kundregistret: 💻 <https://data.egyweb.se/api/company/doc.html>

### fetch

I JavaScript anropar du ett API (en endpoint) med funktionen `fetch`. Anropet kan använda metoderna GET, POST, PUT, PATCH och DELETE. GET är standard, och det är den metoden webbläsaren har använt i de tidigare exemplen.

Vid ett synkront anrop stannar programmet och väntar på resultatet. Om anropet tar tid verkar sidan ha hängt sig. Vid ett asynkront anrop fortsätter programmet medan svaret hämtas, och svaret tas om hand när det kommer. Tidigare angav man en _callback-funktion_ som tog emot svaret. I dag används promise tillsammans med `async` och `await`. Tekniken kallades länge AJAX (_Asynchronous JavaScript and XML_). Namnet används ibland fortfarande, trots att svaret i dag nästan alltid är JSON.[^async]

`fetch` är asynkron och returnerar ett promise. Med `await` väntar den aktuella funktionen på svaret innan den fortsätter. Använd `await` i en `async`-funktion eller på toppnivån i en JavaScript-modul. Se [Fördjupning i JavaScript](js-fordjupning.md#async-och-await).

```js
async function fetchCustomers() {
  const url = "https://data.egyweb.se/api/company/readCustomer.php";
  const response = await fetch(url);
}

fetchCustomers(); // Anropar API:et
```

Svaret från `fetch` innehåller en statuskod. Kontrollera `response.ok` före behandling av ett lyckat svar. Läs sedan JSON-innehållet med det asynkrona anropet `response.json()`. 📖 [Fetch-standarden](https://fetch.spec.whatwg.org/#fetch-method).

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

Exemplen använder endpointen 💻 <https://data.egyweb.se/api/company/readCustomer.php>.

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

**API-nyckel:** Fråga din lärare efter nyckeln till kund-API:et. I exemplen står `DIN-API-NYCKEL` där nyckeln ska skrivas in.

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

Kontrollera att de nya kunderna har lagts till genom att öppna 💻 <https://data.egyweb.se/api/company/readCustomer.php> i webbläsaren. Nya kunder hamnar sist i listan.

Det finns ett [fullständigt exempel med CSS och felhantering](kund-api-kod.md).

> [!NOTE]
> `createCustomer.php` kan även anropas med en JSON-body, som beskrivs i nästa avsnitt.

### updateCustomer.php med fetch (UPDATE – PUT)

Kursens endpoint accepterar `PUT` med bara de kundfält som ska ändras, tillsammans med kundens ID. Det är kurs-API:ets kontrakt. I HTTP betyder `PUT` normalt att skapa eller ersätta resursens tillstånd, medan `PATCH` används för att beskriva partiella ändringar. 📖 [RFC 9110 om PUT](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.4) och 📖 [RFC 5789 om PATCH](https://www.rfc-editor.org/rfc/rfc5789.html#section-2).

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

Exemplet ändrar `name` och `zipcode` för kunden med `id` 2 när sidan laddas. Skapa först en egen testkund med [exempel 6](#exempel-6-️) och byt `2` mot dess `id`, så att du inte ändrar någon annans kund. Byt gärna vad som ska ändras.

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

Exemplet tar bort kunden med `id` 1 när sidan laddas. Skapa först en egen testkund med [exempel 6](#exempel-6-️) och byt `1` mot dess `id` innan du öppnar sidan, så att du inte tar bort någon annans kund. Be din lärare att återställa API:et efter dina tester.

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

Exemplet bygger på ett annat API, 💻 <https://data.egyweb.se/api/auth.php>. API:et tar emot nycklarna `user` och `pwd` och returnerar antingen `{"success": true}` eller `{"success": false}`. Om `user` är `admin` och `pwd` är `12345` blir resultatet `true`.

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

## Fler exempel med egna API:er

Exemplen använder API:erna från avsnittet [Ett eget API i PHP](#ett-eget-api-i-php).

#### Exempel 10 🛠️

Sidan skickar en temperatur i Celsius till `celsiusToFahrenheit.php` med GET och visar svaret. `URL` och `searchParams` bygger adressen och kodar värdet rätt, även om det innehåller specialtecken.[^url]

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Celsius till Fahrenheit</title>
  </head>
  <body>
    <h1>Celsius till Fahrenheit</h1>
    <form id="tempForm">
      <label for="temp">Grader Celsius</label>
      <input type="number" id="temp" name="temp" step="any" required />
      <button type="submit">Räkna om</button>
    </form>
    <p id="result">Här visas resultatet av anropet.</p>
    <script>
      const form = document.getElementById("tempForm");
      form.addEventListener("submit", async (e) => {
        e.preventDefault();
        const url = new URL("https://data.egyweb.se/api/celsiusToFahrenheit.php");
        url.searchParams.set("temp", document.getElementById("temp").value);
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        document.getElementById("result").textContent = data.fahrenheit + " °F";
      });
    </script>
  </body>
</html>
```

#### Exempel 11 🛠️

Samma sida kan skicka temperaturen med POST i stället. `FormData` hämtar fälten i formuläret, och nycklarna blir fältens `name`, inte deras `id`. Kursens API tar bara emot GET, så anropa ditt eget `celsiusToFahrenheit.php`. Ersätt händelselyssnaren i exempel 10 med koden nedan.

```js
form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const response = await fetch("api/celsiusToFahrenheit.php", {
    method: "POST",
    body: new FormData(form),
  });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const data = await response.json();
  document.getElementById("result").textContent = data.fahrenheit + " °F";
});
```

#### Exempel 12 🛠️

`getCountry.php` svarar med en array. En sökning på `Sw` ger till exempel:

```json
[
  { "Name": "Swaziland", "Population": 1008000 },
  { "Name": "Sweden", "Population": 8861400 },
  { "Name": "Switzerland", "Population": 7160400 }
]
```

Om svaret finns i variabeln `countries` når du Sverige med `countries[1].Name` och `countries[1].Population`. Sidan nedan visar sökresultatet i en tabell. Funktionen `createTable()` skapar en ny tabell för varje sökning och ersätter den förra med `replaceChildren()`.[^replace]

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Länder</title>
  </head>
  <body>
    <h1>Sök länder</h1>
    <form id="countryForm">
      <label for="country">Landets namn börjar på</label>
      <input type="text" id="country" name="name" required />
      <button type="submit">Sök</button>
    </form>
    <div id="result"></div>
    <script>
      const form = document.getElementById("countryForm");
      form.addEventListener("submit", async (e) => {
        e.preventDefault();
        const url = new URL("https://data.egyweb.se/api/getCountry.php");
        url.searchParams.set("name", document.getElementById("country").value);
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const countries = await response.json();
        createTable(countries);
      });

      function createTable(countries) {
        const result = document.getElementById("result");
        if (countries.length === 0) {
          result.textContent = "Inga länder hittades.";
          return;
        }
        const table = document.createElement("table");
        for (const country of countries) {
          const tr = document.createElement("tr");
          for (const value of [country.Name, country.Population]) {
            const td = document.createElement("td");
            td.textContent = value;
            tr.appendChild(td);
          }
          table.appendChild(tr);
        }
        result.replaceChildren(table);
      }
    </script>
  </body>
</html>
```

#### Exempel 13 🛠️

Ett API kan också svara med färdig data, utan databas. Det är ett enkelt sätt att testa `fetch`. Filen `getposts.php` svarar med inläggen från exempel 3 i [Nästlade JSON-objekt](#nästlade-json-objekt).

**api/getposts.php**

```php
<?php
$posts = '[{"pid":2,"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","post_txt":"Hej node","date":"2022-10-21 06:23:20","firstname":"Henrik","surname":"Bygren","comments":[{"comment_txt":"Funkar","date":"2022-10-21 06:26:08","uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Lisa","surname":"Johansson"},{"comment_txt":"Kul att det fungerar även för dig","date":"2022-10-18 03:01:15","uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Henrik","surname":"Bygren"}]},{"pid":7,"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","post_txt":"I kväll skall jag på fest!","date":"2022-10-18 02:50:22","firstname":"Henrik","surname":"Bygren","comments":[{"comment_txt":"Intressant!","date":"2022-10-18 03:01:15","uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Lisa","surname":"Johansson"}]}]';

header('Access-Control-Allow-Origin: *');
header('Content-Type: application/json; charset=utf-8');
echo $posts;
```

Sidan hämtar inläggen och bygger upp ett `article`-element per inlägg, med kommentarerna i ett eget `article`-element. Lägg `index.html` i katalogen ovanför `api`. Sökvägen i `fetch` utgår från sidans adress.

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Inlägg</title>
  </head>
  <body>
    <h1>Inlägg</h1>
    <main>
      <section id="posts"></section>
    </main>
    <script>
      function createText(tag, text) {
        const element = document.createElement(tag);
        element.textContent = text;
        return element;
      }

      async function getPosts() {
        const response = await fetch("api/getposts.php");
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const posts = await response.json();
        createPosts(posts);
      }

      function createPosts(posts) {
        const section = document.getElementById("posts");
        for (const post of posts) {
          const article = document.createElement("article");
          article.append(
            createText("h2", post.firstname + " " + post.surname + ", " + post.date),
            createText("p", post.post_txt),
          );
          if (post.comments.length > 0) {
            article.appendChild(createText("h3", "Kommentarer"));
          }
          for (const comment of post.comments) {
            const commentArticle = document.createElement("article");
            commentArticle.append(
              createText("p", comment.comment_txt),
              createText("p", "Av: " + comment.firstname + " " + comment.surname),
            );
            article.appendChild(commentArticle);
          }
          section.appendChild(article);
        }
      }

      getPosts().catch((error) => {
        document.getElementById("posts").textContent = "Kunde inte läsa inläggen.";
        console.error(error);
      });
    </script>
  </body>
</html>
```

## Externa API:er

Med ett externt API behöver du inte skapa något eget API. Svårigheten är i stället att förstå hur svaret är uppbyggt. Ofta krävs dessutom en API-nyckel.[^nyckel]

### Valutaomvandlare

Sidan räknar om ett belopp i en utländsk valuta till svenska kronor. Valutakurserna kommer från 🌐 [Open Exchange Rates](https://openexchangerates.org/signup/free). Med ett gratiskonto får du 1 000 anrop i månaden och ett _App ID_ som är API-nyckeln.

Svaret ser ut ungefär så här, förkortat till några valutor. Kurserna anges i förhållande till amerikanska dollar (`base`).

```json
{
  "disclaimer": "Usage subject to terms: https://openexchangerates.org/terms",
  "license": "https://openexchangerates.org/license",
  "timestamp": 1580115600,
  "base": "USD",
  "rates": {
    "AED": 3.67296,
    "AFN": 76.97292,
    "ALL": 110.515479,
    "AMD": 478.509821,
    "ZMW": 14.47749,
    "ZWL": 322.000001
  }
}
```

Alla valutor ligger i objektet `rates`. Armeniens valuta når du med `data.rates.AMD`. När valutakoden finns i en variabel använder du hakparenteser i stället, till exempel `data.rates[key]`. Se [Nästlade värden](json.md#nästlade-värden).

Valutorna i `rates` ligger inte i en array utan är nycklar i ett objekt. Med `for...in` går du igenom nycklarna:[^for-in]

```js
for (const key in data.rates) {
  console.log(key + " = " + data.rates[key]);
}
```

#### Exempel 14 🛠️

Fältet för valuta är kopplat till en `datalist` med attributet `list`. Listan är tom från början. JavaScript fyller den med ett `option`-element per valuta när kurserna har laddats.

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Valutaomvandlare</title>
    <script type="module" src="js/currency.js"></script>
  </head>
  <body>
    <h1>Valutaomvandlare</h1>
    <form id="currencyForm">
      <label for="amount">Belopp</label>
      <input type="number" id="amount" min="0" step="any" required />
      <label for="currency">Valuta</label>
      <input type="text" id="currency" list="currencyList" required />
      <datalist id="currencyList"></datalist>
      <button type="submit">Räkna om till kronor</button>
    </form>
    <p id="result">Beräknat belopp</p>
  </body>
</html>
```

**js/currency.js**

```js
const appId = "DITT-APP-ID";
const url = "https://openexchangerates.org/api/latest.json?app_id=" + appId;
let rates = {};

async function loadRates() {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const data = await response.json();
  rates = data.rates;
  createListItems();
}

function createListItems() {
  const dataList = document.getElementById("currencyList");
  for (const key in rates) {
    const option = document.createElement("option");
    option.value = key;
    dataList.appendChild(option);
  }
}

function calculate(e) {
  e.preventDefault();
  const key = document.getElementById("currency").value.toUpperCase();
  const amount = Number(document.getElementById("amount").value);
  const result = document.getElementById("result");
  if (!(key in rates)) {
    result.textContent = "Okänd valuta.";
    return;
  }
  const amountInSEK = (rates.SEK / rates[key]) * amount;
  result.textContent = amountInSEK.toFixed(2) + " kr";
}

document.getElementById("currencyForm").addEventListener("submit", calculate);
loadRates().catch((error) => {
  document.getElementById("result").textContent = "Kunde inte läsa valutakurserna.";
  console.error(error);
});
```

Beloppet i kronor blir kursen för SEK delad med kursen för den valda valutan, gånger beloppet. Båda kurserna anges i förhållande till dollar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch): MDN:s guide till `fetch`.

[^rest]: REST står för _Representational State Transfer_. 🌐 [Roy Fieldings beskrivning av REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm).

[^json]: MDN, 📖 [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON). Tidigare stod det att JSON är det format som JavaScript lagrar sina objekt i. Det stämmer inte: objekt i JavaScript kan till exempel innehålla funktioner, vilket JSON inte kan.

[^append]: MDN, 📖 [Element: append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append). Tidigare samlade exemplet artiklarna i ett `DocumentFragment` och skrev adressen med `innerHTML`. Med `innerHTML` kan data från ett API innehålla HTML-kod som körs på sidan.

[^await-block]: Svelte, 📖 [{#await ...}](https://svelte.dev/docs/svelte/await). I SvelteKit hämtar man oftast data i en `load`-funktion i stället, vilket du lär dig i [momentet SvelteKit och API](../05-sveltekit-api/sveltekit-api.md).

[^nyckel]: En nyckel i JavaScript-kod som körs i webbläsaren är alltid synlig för den som besöker sidan. Riktiga API-nycklar ska därför ligga på servern. Lägg heller aldrig `apiKey.js` i ett publikt Git-repo, utan lägg till filen i `.gitignore`.

[^nan]: Kursens API svarar med texten `"NaN"` när temperaturen saknas eller inte är ett tal. JSON har inget värde för NaN, så exemplet svarar med `null` i stället. Se PHP-manualen för 📖 [json_encode](https://www.php.net/manual/en/function.json-encode.php) och 📖 [is_numeric](https://www.php.net/manual/en/function.is-numeric.php).

[^cors]: MDN, 📖 [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) och 📖 [Access-Control-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin).

[^async]: Promise standardiserades i ES2015, och `fetch` kom i webbläsarna samma år. `async` och `await` kom med ES2017. MDN, 📖 [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises) och 📖 [async function](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function). Se även MDN, 📖 [AJAX](https://developer.mozilla.org/en-US/docs/Glossary/AJAX).

[^url]: MDN, 📖 [URL: searchParams](https://developer.mozilla.org/en-US/docs/Web/API/URL/searchParams). Tidigare byggdes adressen med `+`, till exempel `"api/celsiusToFahrenheit.php?temp=" + value`. Det fungerar för tal, men text med till exempel `&` eller mellanslag måste kodas.

[^replace]: MDN, 📖 [Element: replaceChildren()](https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceChildren). Tidigare tog exemplet bort den gamla tabellen med `removeChild()` innan den nya lades till.

[^for-in]: MDN, 📖 [for...in](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in). `Object.keys(data.rates)` ger samma nycklar som en array, som du kan gå igenom med `for...of` eller `forEach`.

[^credentials]: MDN, 📖 [RequestInit: credentials](https://developer.mozilla.org/en-US/docs/Web/API/RequestInit#credentials). När API:et ligger på en annan domän måste servern även tillåta det med CORS-huvudet `Access-Control-Allow-Credentials`.
