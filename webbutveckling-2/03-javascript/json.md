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
---

# JSON som utbytesformat

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

JSON är ett textformat för strukturerade värden. En tabell med personer kan också uttryckas i till exempel XML eller YAML. JSON använder klamrar för objekt och hakparenteser för arrayer. Objektnamn och textvärden skrivs med dubbla citattecken. Värden kan också vara tal, `true`, `false`, `null`, objekt eller arrayer. Se [JSON-standarden RFC 8259](https://www.rfc-editor.org/rfc/rfc8259).

```json
[
  { "id": 1, "namn": "Eva", "telefon": "010-000 00 01" },
  { "id": 2, "namn": "Kim", "telefon": "010-000 00 02" }
]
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

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Dokument

- [JavaScript och API](js-api.md#json-javascript-object-notation). Teorin visar hur nästlade objekt används i webbsidor.

[^json]: Se MDN:s referenser för [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse), [JSON.stringify](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify) och [Response.json](https://developer.mozilla.org/en-US/docs/Web/API/Response/json).
