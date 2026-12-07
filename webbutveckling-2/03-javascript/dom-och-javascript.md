## Bild 1

````text
Webbutveckling 2
DOM och JavaScript
````

## Bild 2

````text
Vad är DOM?
DOM är en förkortning av DokumentObjektModellen.
Definierar objekt och egenskaper för alla html element.
Är standardiserad av W3C.
Är språk- och plattforms-oberoende.
Kan användas till att ändra, ta bort eller lägga till html element.
window
<html>
<head>
<title></title>
</head>
<body>
<h1></h1>
<table>
<tr>
<td></td><td></td>
</tr>
<tr>
<td></td><td></td>
</tr>
</table>
</body>
</html>
````

## Bild 3

````text
window
````

## Bild 4

````text
Vad är JavaScript?
JavaScript är ett klientskript språk, d v s klienten exekverar programmet.
Med JavaScript kan man påverka dokumentobjekts olika egenskaper dynamiskt.
Är en dialekt av det standardiserade språket ECMAScript.
JavaScriptets placering
För att komma igång med JavaScript gör vi det genom att studera ett antal exempel. JavaScript kan liksom CSS skrivas
Direkt i koden (body)
På sidan i header
I en separat fil
````

## Bild 5

````text
I head
För att göra detta krävs att man skapar en eller flera funktioner. Dessa anropas sedan av en händelse som utlöses av ett objekt.
Direkt i koden
<body>
<h1>JavaScript direkt i koden</h1>
<script>
document.write("<strong>Hej JavaScript</strong>");
</script>
</body>
<!DOCTYPE html>
<html>
<head>
<metacharset="UTF-8">
<script>
function init(){
let element = document.getElementById("headOne");
element.addEventListener("click",bytText);
}
function bytText(e){
    document.getElementById('headOne').innerHTML ="Ny text";
}
window.addEventListener("load",init);
</script>
</head>
<body>
<h2id="headOne">Klicka på denna rubrik</h2>
<p>blabla ...</p>
</body>
</html>
````

## Bild 6

````text
JavaScript-filen
I en separat fil
HTML-filen
let element = document.getElementById("headOne");
element.addEventListener("mouseover",over);
element.addEventListener("mouseout",out);
function over(e){
e.target.style.backgroundColor="red";
}
functionout(e){
e.target.style.backgroundColor="white";
}
<!DOCTYPE html>
<htmllang="sv">
<head>
<title>JavaScript</title>
<scriptsrc="script/script.js" defer></script>
</head>
<body>
<h2id="headOne">Dra musen över denna rubrik</h2>
<p>bla bla ...</p>
</body>
</html>
````

## Bild 7

````text
Utskrifter med JavaScript
I Konsolen
Meddelandefönster
Direkt i html-koden
console.log("Hello World!");
<body>
<h1>innerHTML</h1>
<pid="txtOne">Lite text ...</p>
<script>
   document.getElementById("txtOne").innerHTML = "JavaScript skriver ut!";
</script>
</body>
<body>
<h1>innerHTML</h1>
<p>Lite text 1</p>
<p>Lite text 2</p>
<script>
   document.getElementsByTagName("p")[0].innerHTML = "Första p-elementet";
   document.getElementsByTagName("p")[1].innerHTML = "Andra p-elementet";
</script>
</body>
alert("Meddelandefönster");
````

## Bild 8

````text
Förändra stilmallen för ett element
<body>
<h1>style</h1>
<pid="texOne">Lite text 1</p>
<script>
   document.getElementById("texOne").style.color = "Red";
   document.getElementById("texOne").style.background = "Green";
   document.getElementById("texOne").style.fontFamily = "Arial";
   document.getElementsByTagName("h1")[0].style.fontSize = "small" ;
</script>
</body>
````

## Bild 9

````text
Variabler
Variabler i JavaScript deklareras med nyckelordet let eller const. Det går att deklarera variabler utan nyckelordet var, men då blir dessa variabler globala. Detta bör undvikas!
Villkor, operatorer och loopar
Jämförelse operatorerna == eller ===
Om du använder === testar du även att båda sidor är av samma datatyp. 0 === ”0” är inte sant, men 0 == ”0” är sant.
let x = 5;
const y = 5;	// y får inte ändras
z = 3; 		// Bör undvikas!
if(x == 5){
 alert("x == " + x);
}else{
 alert("x != " + x);
}
for(let i = 0; i<5; i++){ // let i då i ändrar sitt värde.
  alert("i == " + i);
}
````

## Bild 10

````text
Arrayer
Deklaration
Tilldelning
Utskrift
const arrayOne = new Array(); // Skapar tom array. let fungerar oxå
const arrayTwo = [];          // Skapar tom array. let fungerar oxå
const arrayThree = [1,2,3,4]; // Skapar och initierar en array. let fungerar oxå
arrayOne.push(1);
arrayOne.push(2);
arrayOne.push(3);
for(let i = 0; i<arrayOne.length; i++){  // let i då i ändrar sitt värde
  console.log(arrayOne[i]);
}
````

## Bild 11

````text
Funktioner
Utskrift
Deklaration
Vi tittar på funktioner i JavaScript för att kunna dra nytta av detta när vi går in på händelsehantering.
En funktion består av kodavsnitt som exekveras när ett anrop av funktionen sker. Om man vill att funktionen skall returnera ett värde så använder man nyckel ordet ”return” och värdet.
<script>
 function myFunction(){
   kod…
   return …; // Endast om funktionen skall returnera något.
}
</script>
<script>
  myFunction();
</script>
````

## Bild 12

````text
Händelsehantering och inläsning av data
Alla dokumentobjekt (html-element) kan utlösa händelser som sedan startar ett JavaScript i form av ett funktionsanrop. Nedan beskrivs några vanliga händelser som kan utlösas.
````

## Bild 13

````text
För att skapa en händelse lyssnare skall man utföra följande steg.
Skapa den funktion som skall anropas då händelsen utlöses.
Registrera så att rätt element känner av en viss händelse och anropar funktionen som skapades ovan.
function init(){
// Registrera övriga händelser här
 Objektet.addEventListener("händelse",funktionen_namn);
}
window.addEventListener("load",init,false); // Placeras längst ner i JavaScript-filen. Ej defer!
<!DOCTYPEhtml>
<htmllang="sv">
<head>
<scriptsrc="script/script.js"></script> <!-- Ej defer –>
</head>
<body>
</body>
</html>
````

## Bild 14

````text
Praktiska exempel med händelsehantering
index.html
script.js
Ligger i underkatalogen script
<!DOCTYPEhtml>
<htmllang="sv">
<head>
<title>JavaScript</title>
<metacharset="UTF-8">
<scriptsrc="script/script.js"defer></script>
</head>
<body>
<h2id="headOne">Klicka på rubriken</h2>
<p>bla bla ...</p>
</body>
</html>
const element = document.getElementById('headOne');
element.addEventListener("click",changeTxt);
/* Anropas då man klickar på elementet med id = headOne */
function changeTxt(e){
 document.getElementById("headOne").innerHTML = "Nytt innehåll";
// Alternativt fungerar detta. Bra om flera element delar samma funktion.
 e.target.innerHTML = "Nytt innehåll";
}
````

## Bild 15

````text
Skapa html-element dynamiskt med JavaScript
function createDOM(){
let parent = document.querySelector('main');
// Skapar dynamiskt 3 p-element
let p1 = document.createElement("p");
let p2 = document.createElement("p");
let p3 = document.createElement("p");
// v1 innehåll
p1.innerText = 'Henrik';
//v2 innehåll
p2.textContent = 'Bygren';
//v3 innehåll
let txtNode = document.createTextNode('Lisa');
p3.appendChild(txtNode);
// Lägger till p-elementen i main
parent.appendChild(p1); // sist
parent.appendChild(p2); // sist
parent.prepend(p3);     // först
}
<!DOCTYPE html>
<html lang="sv">
<head>
   <meta charset="UTF-8">
   <title>DOM</title>
   <script src="createDOM.js" defer></script>
</head>
<body>
   <header>
       <h1>Dynamisk DOM med JavaScript</h1>
   </header>
   <main>
<p>Lisa</p>
       <h2>DOM med JavaScript</h2>
       <p>Henrik</p>
       <p>Bygren</p>
   </main>
   <footer></footer>
   </body>
</html>
````

## Bild 16

````text
Skapa ett nytt element table.(child till main)
Skapa ett nytt element tr
skapa 3 nya element td med innehåll.
lägg till de 3 td till tr.
lägg till tr till table
gör pkt 2-5 en gång till
lägg till table till main.
````

## Bild 17

````text
Asynkrona funktioner
````

## Bild 18

````text
async, await och fetch
asyncfunctionfetchCustomer() {
consturl = "https://data.egyweb.se/api/company/readCustomer.php";
constcustomers = awaitfetch(url);
}
fetchCustomer(); // kör anropet av API:et
async function fetchCustomer() {
  const url = "https://data.egyweb.se/api/company/readCustomer.php";
  const response = awaitfetch(url);
  const customers = awaitresponse.json();
for(const customer of customers){
console.log(customer.name);
  }
}
fetchCustomer(); // kör anropet av API:et
Tyvärr kommer inte resultatet direkt från fetch utan man måste hämta det med ytterligare ett asynkront anrop som även detta är ett s.k. promise.
````
