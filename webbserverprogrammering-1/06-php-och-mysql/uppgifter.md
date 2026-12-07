## Teoriuppgifter

*Lämnas in dessa uppgifter i Fronter.\*

1.  Vad är en SQL-injektion.

2.  Hur kan man skydda sig mot SQL.injektioner?

## Praktiska uppgifter

När du är färdig med uppgifterna skall dessa redovisas för din lärare. Se till att du blir markerad som färdig i fronter.

### Uppgift 1

Gör ett PHP-program som skriver ut alla städer som börjar med bokstaven ”Z”

### Uppgift 2

Skapa en enkel webbplats där man kan söka efter städer. Resultatet skall presentera staden och antalet invånare. Sortering ska ske efter städernas namn.

### Uppgift 3

Skapa en enkel webbplats, där man kan lägga till användare i tabellen user.

### ⬈Uppgift 4

Utgå från en tidigare uppgift i moment 3 eller 4.

Skapa en webbplats där olika användare kan logga in.

Användarinformation hämtas från tabellen *user* i databasen egytalk.

### Uppgifter på API med db world

### Uppgift 5

Skapa ett API som returnerar alla länder med namn, antal invånare och landskod i json-formatet. Beskrivs i film och teori.

### Uppgift 6

Skapa ett API som ovan men tar emot en parameter "name". API:et skall returnera alla länder som börjar med "name" i json-formatet. Anropet av API:et kan se ut som nedan. Beskrivs i film.

localhost/api/getcountriesbyname.php?name=sw

### Uppgift 7

Skapa ett API som tar emot landskoden som parameter och returnerar alla städer i aktuellt land. Valfri information om städerna skall returneras i json-formatet. API:et kan se ut som nedan.

***localhost/api/getcities.php?code=swe***

## Uppgifter på API med databasen egytalk

|  |  |
|----|----|
| ![](../.img/06-php-och-mysql/uppgifter-1.png) | Uppgifterna kommer till nytta i slutprojektet för Webbutveckling 2 på de högsta betygsnivåerna, |

Utgå från MVC-arkitekturen. Som **modell** skapar du klassen ***DbEgyTalk.php*** eller ***dbFunctions.php*** enligt teorin. ***Controllern*** blir de API:er du skalpar.

### **⬈**Uppgift 8

Skapa metoden/funktionen ***getUserFromUid(\$uid)*** i ***DbEgyTalk.php*** eller ***getUserFromUid(\$db, \$uid)*** i ***dbFunctions.php***.

Metoden kommer och bör ha stora likheter med metoden ***auth(\$userName, \$passWord)***.

Det är svårt att kontrollera metoden innan du börjat med ett eventuellt framtida projekt. Metoden behövs för att kunna bygga vidare på ett projekt som kräver inloggning/autentisering. (Slutprojekt EgyTalk)

### ⬈Uppgift 9

Skapa ett API som tar emot ett uid och returnerar alla postade inlägg av personen med angivet uid.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>{</mark></p>
<p><mark>"posts": [</mark></p>
<p><mark>{</mark></p>
<p><mark>"pid": 3,</mark></p>
<p><mark>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</mark></p>
<p><mark>"post_txt": "Kalle!",</mark></p>
<p><mark>"date": "2022-10-27T15:01:54.000Z"</mark></p>
<p><mark>},</mark></p>
<p><mark>{</mark></p>
<p><mark>"pid": 8,</mark></p>
<p><mark>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</mark></p>
<p><mark>"post_txt": "Skall på konsert i kväll. Häng på!",</mark></p>
<p><mark>"date": "2022-11-01T17:39:15.000Z"</mark></p>
<p><mark>}</mark></p>
<p><mark>]</mark></p>
<p><mark>}</mark></p></td>
</tr>
</tbody>
</table>

### ⬆Uppgift 10

Skapa ett API som tar emot ett uid och returnerar alla postade inlägg med kommentarer. Vem som skrivit kommentarerna och när skall även framgå i resultatet.

Modifiera det du gjorde i uppgift 9.

Algoritm

1.  Hämta alla poster för en person som sparas i arrayen **posts**.

2.  Loopa igenom arrayen posts

3.  och hämta alla kommentarer till varje post

4.  Lägg till i arrayen, posts, kommentarerna till den aktuella posten. Ett nytt associativt index behövs. I mitt fall "comments", se nedan på resultatet av körningen.

**Exempel:** http://localhost/api/getpostbyuid.php?uid=4f998b98-585e-11ed-807c-0242ac1e0003

Resultat

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>[</p>
<p>{</p>
<p>"pid": 3,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Kalle!",</p>
<p>"date": "2022-10-27T15:01:54.000Z",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 2,</p>
<p>"pid": 3,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"comment_txt": "Bra",</p>
<p>"date": "2022-11-02T07:27:15.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 8,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Skall på konsert i kväll. Häng på!",</p>
<p>"date": "2022-11-01T17:39:15.000Z",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 3,</p>
<p>"pid": 8,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "Test 1",</p>
<p>"date": "2022-11-02T09:07:51.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>},</p>
<p>{</p>
<p>"cid": 5,</p>
<p>"pid": 8,</p>
<p>"uid": "9d6e1ae5-59ea-11ed-a460-0242c0a81002",</p>
<p>"comment_txt": "Jepp! Du har rätt.",</p>
<p>"date": "2022-12-02T08:24:17.000Z",</p>
<p>"firstname": "Björn",</p>
<p>"surname": "Åberg"</p>
<p>}</p>
<p>]</p>
<p>}</p>
<p>]</p></td>
</tr>
</tbody>
</table>

### ⬆Uppgift 11

Skapa ett API som returnerar alla postade inlägg med kommentarer. Vem som skrivit inlägg och kommentarerna samt när ska även framgå i resultatet.

**Exempel:** http://localhost/api/getallposts.php

Resultat

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>[</p>
<p>{</p>
<p>"pid": 3,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Kalle!",</p>
<p>"date": "2022-10-27T15:01:54.000Z",</p>
<p>"firstname": "Anders",</p>
<p>"surname": "Larsson",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 2,</p>
<p>"pid": 3,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"comment_txt": "Bra",</p>
<p>"date": "2022-11-02T07:27:15.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 1,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Hej",</p>
<p>"date": "2022-10-30T15:01:02.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 1,</p>
<p>"pid": 1,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "Kommentar från Henrik Bygren eller...",</p>
<p>"date": "2022-11-02T07:20:22.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>},</p>
<p>{</p>
<p>"cid": 6,</p>
<p>"pid": 1,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "asdas",</p>
<p>"date": "2024-01-24T08:14:32.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 5,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Bra skrivet.",</p>
<p>"date": "2022-11-01T08:36:51.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 4,</p>
<p>"pid": 5,</p>
<p>"uid": "4556c7b3-59c0-11ed-bf0e-0242ac1f0002",</p>
<p>"comment_txt": "Kul det du skriver!",</p>
<p>"date": "2022-12-02T09:21:52.000Z",</p>
<p>"firstname": "Filip",</p>
<p>"surname": "Älgström"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 6,</p>
<p>"uid": "ffa6fea0-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Intressant inlägg!",</p>
<p>"date": "2022-11-01T09:36:51.000Z",</p>
<p>"firstname": "Mia",</p>
<p>"surname": "Johansson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 7,</p>
<p>"uid": "ffa6fea0-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "KOmmer hem idag.",</p>
<p>"date": "2022-11-01T08:39:15.000Z",</p>
<p>"firstname": "Mia",</p>
<p>"surname": "Johansson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 8,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Skall på konsert i kväll. Häng på!",</p>
<p>"date": "2022-11-01T17:39:15.000Z",</p>
<p>"firstname": "Anders",</p>
<p>"surname": "Larsson",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 3,</p>
<p>"pid": 8,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "Test 1",</p>
<p>"date": "2022-11-02T09:07:51.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>},</p>
<p>{</p>
<p>"cid": 5,</p>
<p>"pid": 8,</p>
<p>"uid": "9d6e1ae5-59ea-11ed-a460-0242c0a81002",</p>
<p>"comment_txt": "Jepp! Du har rätt.",</p>
<p>"date": "2022-12-02T08:24:17.000Z",</p>
<p>"firstname": "Björn",</p>
<p>"surname": "Åberg"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 9,</p>
<p>"uid": "4556c4c5-59c0-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Hej Test",</p>
<p>"date": "2023-03-31T08:49:47.000Z",</p>
<p>"firstname": "Ajna",</p>
<p>"surname": "Andersson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 10,</p>
<p>"uid": "79e89465-5b5b-11ed-9e4f-0242c0a82002",</p>
<p>"post_txt": "Jobbigt med SQL-prov!!",</p>
<p>"date": "2023-05-15T08:17:48.000Z",</p>
<p>"firstname": "Börje",</p>
<p>"surname": "Nilsson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 11,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Jag skall gå på Studentbalen om ni andra går.",</p>
<p>"date": "2023-05-07T08:13:18.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 12,</p>
<p>"uid": "4556c4c5-59c0-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Kul!",</p>
<p>"date": "2024-02-05T09:27:53.000Z",</p>
<p>"firstname": "Ajna",</p>
<p>"surname": "Andersson",</p>
<p>"comments": []</p>
<p>}</p>
<p>]</p></td>
</tr>
</tbody>
</table>

### Uppgift 12

Se till att api:ets inlägg och kommentarer sorteras i datumordning.
