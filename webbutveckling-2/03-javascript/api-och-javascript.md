Textutskrift av originalpresentationen. API-nyckeln är maskerad.

## Bild 1

````text
API och JavaScript
API
Ett API (Application Programming Interface) är ett gränssnitt som låter olika program eller system kommunicera med varandra.
Rest API
Ett Rest API är ett sätt för olika system att kommunicera över internet, oftast med HTTP-förfrågningar.
Vid anrop används olika metoder,
GET			(Hämtar)
POST		(Lägger till)
PUT, PATCH	(uppdaterar/ändrar)
DELETE		(Tar bort)
Klient
FrontEnd
Server
BackEnd
A
P
I
Data
````

## Bild 2

````text
API i webbläsaren
````

## Bild 3

````text
API och end-points
API och JavaScript
````

## Bild 4

````text
CRUD och API:et customer
Endpoint
Funktion
Metod
createCustomer.php
Skapar en ny kund
POST
readCustomer.php
Hämtar en specifik eller alla kunder
GET
updateCustomer.php
Uppdaterar en kunds data
PUT
deleteCustomer.php
Tar bort en kund
DELETE
id
name
street
zipcode
city
phone
1
Anna Andersson
Storgatan 12
111 52
Stockholm
070-1234567
2
Benny Berg
Kaptensgatan 5
413 02
Göteborg
073-9876543
3
Clara Dahl
Sveavägen 78
113 59
Stockholm
076-5551234
4
David Eriksson
Lundavägen 22
212 24
Malmö
070-4445678
5
Emma Fredriksson
Kungsgatan 15
753 32
Uppsala
072-32198
API: https://data.egyweb.se/api/company/
Dokumentation: https://data.egyweb.se/api/company/doc.html
````

## Bild 5

````text
Fetch och API:et customer
constresponse = awaitfetch(url, {
headers: {
"Authorization":"Key [MASKERAD API-NYCKEL]",
"Content-Type":"application/x-www-form-urlencoded"// eller "application/json"
   },
method:"POST", "PUT", eller "DELETE" ("GET"),
body:data
});
const customerList = await response.json();
I JavaScript används fetch för att anropa ett API (eg. end-point). Anrop av ett API kan ske med metoderna get, post, put (, patch) och delete.
Funktionen fetch är en asynkron funktion.
````

## Bild 6

````text
Endpoint readCustomer.php (READ-GET)
URL:https://data.egyweb.se/api/company/readCustomer.php
asyncfunction getCustomer() {
consturl = "https://data.egyweb.se/api/company/readCustomer.php";
const response = await fetch(url);
const customerList = await response.json();
for (let customer of customerList) {
        console.log("Namn: " + customer.name);
        console.log("Adress: " + customer.address.street + ". " +
           customer.address.zipcode + " " + customer.address.city);
        console.log("Tele: " + customer.phone);
        console.log("-------------------------------");
     }
  };
  getCustomer();
````

## Bild 7

````text
Endpoint createCustomer.php (POST)
constform = e.target; // Eller hämta formuläret med getElementById
constdata = newFormData(form);
constapiKey = "D...t";
consturl = 'https://data.egyweb.se/api/company/createCustomer.php';
const response = await fetch(url, {
headers: {
'Authorization':'Key ' +  apiKey,
'content-type': 'application/x-www-form-urlencoded' // 'application/json'
   },
   method: "POST",    body: data  // formulär-datan
});
if (response.ok) {} // Kontroll att allt gått bra.
URL:https://data.egyweb.se/api/company/createCustomer.php
Kräver autentisering
Ange metod och body
Bör ange 'content-type'
````

## Bild 8

````text
Endpoint updateCustomer.php (PUT)
URL:https://data.egyweb.se/api/company/updateCustomer.php
Kräver autentisering
Ange metod och body
constdata = { "id":2, "name":"Lisa Lisadotter", "zipcode":"222 22" }
constapiKey = "D...t"; // Hämta API-nyckeln från teorin (länk).
constresponse = awaitfetch(url, {
headers: {
'Authorization':"Key " +  apiKey
   },
method:'PUT',
body:JSON.stringify(data)
});
````

## Bild 9

````text
Endpoint deleteCustomer.php (DELETE)
URL:https://data.egyweb.se/api/company/deleteCustomer.php
Kräver autentisering
Ange metod och body
constdata = { "id":1 }
constapiKey = "D...t"; // Hämta API-nyckeln från teorin (länk).
consturl = 'https://data.egyweb.se/api/company/deleteCustomer.php';
constresponse = awaitfetch(url, {
headers: {
'Authorization':"Key " +  apiKey
   },
method:'DELETE',
body:JSON.stringify(data)
});
````
