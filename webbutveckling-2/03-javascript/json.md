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

- [JavaScript och API](js-api.md#json-javascript-object-notation). Teorin visar hur nästlade objekt används i webbsidor.

### Externa resurser

- [Working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON). MDN visar hur du läser och bearbetar JSON i JavaScript.

[^json]: Se MDN:s referenser för [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse), [JSON.stringify](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify) och [Response.json](https://developer.mozilla.org/en-US/docs/Web/API/Response/json).
