## Teoriuppgifter

**Moment 0**

1.  Varför måste vi anropa våra php-sidor via adresserna 127.0.0.1 eller “localhost” istället för att öppna sidorna genom att klistra in sökvägen på datorn till filerna i adressfältet?

2.  Ge exempel på två olika serverskriptspråk

3.  Ge ett exempel på ett klientskriptspråk

4.  Varför är begreppet *exekveringsmiljö* viktigt att förstå vid webbutveckling?

5.  Redogör för begreppen front-end och back-end.

**Moment 1**

1.  Vad är ett html-formulär?

2.  Med vilka metoder kan man skicka data från ett html-formulär?

**Moment 2**

1.  Beskriv likheter och skillnader mellan UTF-8 och ASCII.

2.  Om jag endast skall skriva ut siffror, behöver jag då ange vilken teckenkodning som används? Motivera! Här får du undersöka och tänka, alternativt använda google.

**Moment 3**

1.  Beskriv skillnader och likheter mellan cookies och sessionsvariabler. Sök på nätet!

**Detta moment**

1.  Vad är Express JS?

2.  Vad är middleware-funktioner?

3.  I teorin installeras paketet "cors". Varför behövs det?

4.  Vad står CRUD för, och

    1.  hur mappar de fyra funktionerna mot motsvarande HTTP-metoder (t.ex. GET, POST, PUT, DELETE) i ett REST API?

    2.  vilka SQL-satser (som SELECT, INSERT, UPDATE, DELETE) motsvarar respektive funktion?"

5.  Det är brukligt att .env-filer i ett projekt har ett syfte. Vilket?\
    Vad bör man tänka på med dessa filer när man arbetar med git?

6.  Vad är

    1.  bcrypt?

    2.  Vad är ett "salt" i bcrypt och varför är det viktigt.

7.  JWT

    1.  Vad står JWT för och vilka tre delar består en token av?

    2.  Informationen i en JWT är oftast bara Base64-kodad, inte krypterad. Varför kan servern ändå lita på innehållet när den tar emot en JWT?

## <span class="mark">Praktiska uppgifter på API med databasen egytalk</span>

|  |  |
|----|----|
| ![](../.img/06-api-med-express/uppgifter-1.png) | Uppgifterna kommer till nytta i slutprojektet för Webbutveckling 2 på de högsta betygsnivåerna. |

### Uppgift 1

1.  Klona projektet: [<u>https://github.com/ByHe/docker-nodejs-auth-egytalk</u>](https://github.com/ByHe/docker-nodejs-auth-egytalk)\
    Samtliga uppgifter bygger på projektet. Bör redan vara gjort.

2.  Variablerna, respons och **result,** i koden är inte konsekvent i sin namngivning.\
    Rätta till!

3.  Koden i funktionerna **getUserFromCookie** och **getUserFromUid** har mycket gemensamt. Refaktorisera koden i funktionerna.

### ⬈Uppgift 2

De enda middleware-funktioner som inte behöver autentisering (via cookie) är

- router.post('/users', async function (req, res)

- router.post('/auth', async function (req, res)

- router.post('/logout', function (req, res)

En alternativ lösning är att lägga middleware-funktionen "router.get('/\*', async function (req, res, **next**)" efter dessa funktioner men före övriga funktioner.

Kontrollera att cookien är giltig. Om så är fallet kör next() så är resterande middleware-funktioner giltiga.

### **⬈**Uppgift 3

**Endpoint:** api/users/\[uid\]\
**Method:** GET

Skall hämta förnamn, efternamn och användarnamn tillhörande en användare med angivet uid. Skall endast vara tillgänglig för inloggad i EgyTalk.

**Exempel:**

Anrop: http://localhost/api/users/62b26c2c-8ac5-11ef-b1ac-0242ac143003

Resultat:

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"success": true,</p>
<p>"userInfo": {</p>
<p>"uid": "62b26c2c-8ac5-11ef-b1ac-0242ac143003",</p>
<p>"firstName": "Pontus",</p>
<p>"surName": "Höjer",</p>
<p>"userName": "hopo"</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### ⬈Uppgift 4

**Endpoint:** api/posts/\[uid\]\
**Method:** GET

Skapa ett API som tar emot ett uid och returnerar alla postade inlägg av personen med angivet uid.

**Exempel:**

Anrop: http://localhost/api/posts/4f999910-585e-11ed-807c-0242ac1e0003

Resultat:

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>{</mark></p>
<p><mark>"success": true,</mark></p>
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

### ⬆Uppgift 5

**Endpoint:** api/posts/\[uid\]\
**Method:** GET

**Utvidgning av uppgift 4**\
Skapa ett API som tar emot ett uid och returnerar alla postade inlägg med kommentarer. Vem som skrivit kommentarerna och när skall även framgå i resultatet.

Algoritm

1.  Hämta alla poster för en person som sparas i arrayen **posts**.

2.  Loopa igenom arrayen posts

3.  och hämta alla kommentarer till varje post

4.  Lägg till i arrayen, posts, kommentarerna till den aktuella posten. Ett nytt associativt index behövs. I mitt fall "comments", se nedan på resultatet av körningen.

**Exempel:**

Anrop: http://localhost/api/posts/4f999910-585e-11ed-807c-0242ac1e0003

Resultat:

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"success": true,</p>
<p>"userInfo": {</p>
<p>"firstname": "Anders",</p>
<p>"surname": "Larsson",</p>
<p>},</p>
<p>"posts": [</p>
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
<p>]</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### ⬆Uppgift 6

**Endpoint:** api/posts\
**Method:** GET

Skapa ett API som returnerar alla postade inlägg med kommentarer. Vem som skrivit inlägg/kommentarerna och vid vilket datum samt tid ska även framgå i resultatet.

**Exempel:**

Anrop: http://localhost/api/posts/

Resultat:

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"success": true,</p>
<p>"posts": [</p>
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
<p>]</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Uppgift 7

Alla inlägg och kommentarer ska sorteras i datumordning.
