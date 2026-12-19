---
titel: JSON som utbytesformat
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
taggar: [json, javascript, dataformat]
licens: CC-BY-NC-SA-4.0
---

# JSON som utbytesformat

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

JSON är ett textformat för strukturerade värden. En tabell med personer kan också uttryckas i till exempel XML eller YAML. JSON använder klamrar för objekt och hakparenteser för arrayer. Objektnamn och textvärden skrivs med dubbla citattecken. Värden kan också vara tal, `true`, `false`, `null`, objekt eller arrayer. Se 📖 [JSON-standarden RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html).

```json
[
  { "id": 1, "namn": "Eva", "telefon": "010-000 00 01" },
  { "id": 2, "namn": "Kim", "telefon": "010-000 00 02" }
]
```

## JSON och XML

XML (_Extensible Markup Language_) är ett äldre och väletablerat format för strukturerad data. Det liknar HTML, med start- och sluttaggar. JSON kom senare och är i dag det vanligaste formatet för datautbyte på webben, eftersom det är kortare och lätt att använda i JavaScript. Se 📖 [XML-standarden](https://www.w3.org/TR/xml/).

Samma personer som ovan ser ut så här i XML:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<personer>
  <person id="1">
    <namn>Eva</namn>
    <telefon>010-000 00 01</telefon>
  </person>
  <person id="2">
    <namn>Kim</namn>
    <telefon>010-000 00 02</telefon>
  </person>
</personer>
```

## Från JSON-text till JavaScript

En JavaScript-objektliteral som `{ namn: "Eva" }` skapar ett objekt direkt. `JSON.parse()` läser i stället en text och returnerar motsvarande JavaScript-värde. `JSON.stringify()` gör om ett JavaScript-värde till JSON-text. När JSON kommer från `fetch()` kan du läsa in det med `await response.json()`.[^json]

```js
const people = JSON.parse('[{"id":1,"namn":"Eva"},{"id":2,"namn":"Kim"}]');
for (const person of people) {
  console.log(person.namn);
}
```

## Nästlade värden

När ett objekt innehåller en array kan du kombinera punktnotation och hakparenteser. Arrayer börjar på index `0`.

```js
const recipe = JSON.parse('{"dough":{"flavors":["vanilj","choklad"]}}');
console.log(recipe.dough.flavors[1]);
console.log(recipe["dough"]["flavors"][1]);
```

Här ger båda uttrycken `choklad`. Hakparenteser behövs bland annat om namnet kommer från en variabel.

Svar från API:er är ofta större än så. Strukturen kan se komplicerad ut, men den går att följa steg för steg. Objektet nedan beskriver en munk.[^munk] Nyckeln `batters` innehåller ett objekt, vars nyckel `batter` innehåller en array med smeter. Nyckeln `topping` innehåller också en array.

```json
{
  "id": "0001",
  "type": "donut",
  "name": "Cake",
  "ppu": 0.55,
  "batters": {
    "batter": [
      { "id": "1001", "type": "Regular" },
      { "id": "1002", "type": "Chocolate" },
      { "id": "1003", "type": "Blueberry" },
      { "id": "1004", "type": "Devil's Food" }
    ]
  },
  "topping": [
    { "id": "5001", "type": "None" },
    { "id": "5002", "type": "Glazed" },
    { "id": "5005", "type": "Sugar" },
    { "id": "5007", "type": "Powdered Sugar" },
    { "id": "5006", "type": "Chocolate with Sprinkles" },
    { "id": "5003", "type": "Chocolate" },
    { "id": "5004", "type": "Maple" }
  ]
}
```

Om objektet finns i variabeln `donut` ger `donut.batters.batter[2].type` värdet `Blueberry`. Med `for...of` går du igenom de nästlade arrayerna:

```js
console.log("Namn: " + donut.name);
for (const batter of donut.batters.batter) {
  console.log("Smet: " + batter.type);
}
for (const topping of donut.topping) {
  console.log("Topping: " + topping.type);
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [JavaScript och API](js-api.md#json-javascript-object-notation). Teorin visar hur nästlade objekt används i webbsidor.

[^munk]: Exemplet kommer från Adobes 🌐 [JSON Data Set Sample](https://web.archive.org/web/20180404203556/http://opensource.adobe.com/Spry/samples/data_region/JSONDataSetSample.html). Sidan finns inte längre kvar hos Adobe, så länken går till en arkiverad kopia.

[^json]: Se MDN:s referenser för 📖 [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse), 📖 [JSON.stringify](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify) och 📖 [Response.json](https://developer.mozilla.org/en-US/docs/Web/API/Response/json).
