## Bild 1

````text
JSON - Ett utbytesformat
id
namn
telefon
1
Henrik Bygren
876 03
2
Mia Larsson
899 07
3
Karl Johansson
877 01
<?xml version="1.0"?>
<personer>
<person id="1">
<namn>Henrik Bygren</namn>
<telefon>876 03</telefon>
</person>
<person id="2">
<namn>Mia Larsson</namn>
<telefon>899 07</telefon>
</person>
<person id="3">
<namn>Karl Johansson</namn>
<telefon>877 01</telefon>
</person>
</personer>
[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},
 {"id":2,"namn":"Mia Larsson","telefon":"233 22"},
 {"id":3,"namn":"Karl Johansson","telefon":"322 33"}]
XML
JSON
- id: 1
  namn: Henrik Bygren
  telefon: 234 23
- id: 2
  namn: Mia Larsson
  telefon: 233 22
- id: 3
  namn: Karl Johansson
  telefon: 322 33
YAML
````

## Bild 2

````text
{"nyckel": "värde"}
{"nyckel_1": "värde_1", "nyckel_2": "värde_2", "nyckel_3": "värde_3"}
{"id": 1,"namn":"Henrik Bygren","telefon":"076 256 95 16"}
Samma som ovan men med ett verkligt innehåll.
Ett JSON-objekt skrivs mellan två klamrar ”{ }”.
I JSON struktureras objektets data med en tillhörande nyckel. Varje nyckel - data separeras med  ett komma.
Självklart kan ett objekt innehålla flera värden. Dessa separeras då med ett komma-tecken.
JSON-objekt
````

## Bild 3

````text
let jsonObj ={"id": 1,"namn":"Henrik Bygren","telefon":"076 256 95 16"};
jsonObj.id
jsonObj.namn
jsonObj.telefon
För att komma åt de olika värdena i objektet
JSON till JavaScript
let jsonObj = JSON.parse('{"id": 1,"namn":"Henrik Bygren","telefon":"076 256 95 16"}');
JSON-formatet kan kan tilldelas direkt i JavaScript
För att konvertera en json-sträng till ett json-objekt i JavaScript skriver man
````

## Bild 4

````text
JSON Array
[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},
 {"id":2,"namn":"Mia Larsson","telefon":"233 22"},
 {"id":3,"namn":"Karl Johansson","telefon":"322 33"}]
Ofta kommer json i form av en array av json-objekt. En sådan array kan se ut som nedan.
let jsonObj = JSON.parse('[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},{"id":2,"namn":"Mia Larsson","telefon":"233 22"},{"id":3,"namn":"Karl Johansson","telefon":"322 33"}]');
Arrayen innesluts mellan [ och ]. Varje json-objekt separeras med ett komma-tecken.Koden nedan visar hur vi läser in en json-array.
jsonObj[2].namn;
För att komma åt det tredje objektet med index "namn" skriver man
````

## Bild 5

````text
JSON Array - Praktiskt exempel
<!DOCTYPE html>
<html lang="sv">
<head>
   <meta charset="UTF-8">
   <title>JSON - Array</title>
</head>
<body>
<script>
let jsonObj = JSON.parse('[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},{"id":2,"namn":"Mia Larsson","telefon":"233 22"},{"id":3,"namn":"Karl Johansson","telefon":"322 33"}]');
for(let i = 0; i < jsonObj.length; i++){
document.write(jsonObj[i].id);
document.write('<br>');
document.write(jsonObj[i].namn);
document.write('<br>');
document.write(jsonObj[i].telefon);
document.write('<hr>');
   }
</script>
</body>
</html>
````

## Bild 6

````text
{"nyckel_1": "värde_1", "nyckel_2": "värde_2", "nyckel_3": "värde_3"}
JSON-objekt
Värdet kan vara ett nytt objekt eller array
{"nyckel_1": {"nyckel_1.1": "v_1.1","nyckel_1.2": "v_1.2"},"nyckel_2": "värde_2",...}
````

## Bild 7

````text
Nästlade JSON-objekt
{
"id": "0001",
"type": "donut",
"name": "Cake",
"ppu": 0.55,
"batters": {
"batter":   [
       { "id": "1001", "type": "Regular" },
       { "id": "1002", "type": "Chocolate" },
       { "id": "1003", "type": "Blueberry" },
       { "id": "1004", "type": "Devil's Food" }
   ]
   },
"topping":[
   { "id": "5001", "type": "None" },
   { "id": "5002", "type": "Glazed" },
   { "id": "5005", "type": "Sugar" },
   { "id": "5007", "type": "Powdered Sugar" },
   { "id": "5006", "type": "Chocolate with Sprinkles" },
   { "id": "5003", "type": "Chocolate" },
   { "id": "5004", "type": "Maple" }
]
}
jsonObj.batters.batter[2].type
jsonObj.topping[4].type
Mer i teorin hur du arbetar praktiskt med detta i JavaScript.
````

## Bild 8

````text
jsonObj.batters.batter[2].type
Nästlade JSON-objekt
Alternativ skrivsätt
jsonObj['batters']['batter'][2]['type']
jsonObj['batters'].batter.[2].type
````
