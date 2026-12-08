## Slide 1

Webbutveckling  1

DOM och JavaScript

![](../.img/06-javascript/javascript-bildspel-1.png "Google Shape;86;p13")

## Slide 2

M 5  DOM och JavaScript

Momentet behandlar följande centrala innehåll

Behandlas i sin helhet

- Märkspråk och deras inbördes roller, syntax och semantik – där det huvudsakliga innehållet är standarderna för HTML och CSS samt orientering om Ecmaskript och dokumentobjektsmodellen (DOM).

Behandlas även delvis

- Terminologi inom området webbutveckling.
- Teknisk orientering om webbens protokoll, adresser, säkerhet och samspelet mellan klient och server.
- Riktlinjer för god praxis inom webbutveckling

## Slide 3

Vad är DOM?

- DOM är en förkortning av  D okument O bjekt M odellen.
- Definierar objekt och egenskaper för alla html element.
- Är standardiserad av W3C.
- Är språk- och plattforms-oberoende.
- Kan användas till att ändra, ta bort eller lägga till html element.

![](../.img/06-javascript/javascript-bildspel-2.png "Google Shape;98;p15")

![](../.img/06-javascript/javascript-bildspel-3.png "Google Shape;99;p15")

window

## Slide 4

Vad är JavaScript?

- JavaScript är ett klientskript språk, d v s klienten exekverar programmet.
- Med JavaScript kan man påverka dokumentobjekts olika egenskaper dynamiskt.
- Är en dialekt av det standardiserade språket  ECMAScript.

JavaScript ,  placering

För att komma igång med JavaScript gör vi det genom att studera ett antal exempel. JavaScript kan liksom CSS skrivas

- Direkt  i  html  (body)
- På sidan i head eller mellan \</body\> och \</html\>
- I en separat fil

## Slide 5

html, css och JavaScript

![](../.img/06-javascript/javascript-bildspel-4.png "Google Shape;113;p17")

![](../.img/06-javascript/javascript-bildspel-5.png "Google Shape;114;p17")

HTML

Beskriver sidans innehåll

CSS

Utseende/Design

JavaScript

Skapar dynamik, Programmering

Webbläsaren tolkar html och css.

JavaScript-koden körs av webbläsaren

## Slide 6

Händelselyssnare och JavaScript

Webbsida, html

……

……

\<p id='p1'\> Lorem ipsum dolor sit amet, consectetur adipiscing elit.\</p\>

……

……

…...

I javascript kan man styra så att en "händelse" triggar ett funktionsanrop.

En händelse kan vara att man "klickar" på ett html-element.

JavaScript

function  init (){

    let  pElement  =  document . getElementById ( 'p1' );

    pElement . onclick  =  p1Click ;

   ……

   ……

}

……

……

function  p1Click (){

    let  pElement  =  document . getElementById ( 'p1' );



    pElement . style . color  =  "red" ;

}

……

……

window . onload  =  init ;

Elementet med id = 'p1'  triggar funktionen  p1Click()  när man "klickar "på den.

Funktionen  läser in elementet med id='p1' och ändrar färgen, på texten, till  röd .

## Slide 7

I head

För att göra detta krävs att man skapar en eller flera funktioner. Dessa anropas sedan av en händelse  som utlöses av ett objekt.

![](../.img/06-javascript/javascript-bildspel-6.png "Google Shape;138;p19")

![](../.img/06-javascript/javascript-bildspel-7.png "Google Shape;139;p19")

Direkt i koden

## Slide 8

JavaScript-filen

![](../.img/06-javascript/javascript-bildspel-8.png "Google Shape;146;p20")

I en  separat  fil

HTML-filen

![](../.img/06-javascript/javascript-bildspel-9.png "Google Shape;149;p20")

## Slide 9

Utskrifter med JavaScript

Direkt i koden

![](../.img/06-javascript/javascript-bildspel-10.png "Google Shape;156;p21")

![](../.img/06-javascript/javascript-bildspel-11.png "Google Shape;157;p21")

![](../.img/06-javascript/javascript-bildspel-12.png "Google Shape;158;p21")

Meddelandefönster

Direkt i koden

I konsolen

Används ofta för att testa utan att webbsidan påverkas. För att se resultatet måste man i Chromium och Firefox högerklicka och välja Inspektera. Därefter välj Console

| \<script\>    let  sum  = 4 + 3; 	console . log ( "Summan = "  +  sum ); \</script\> |
|----|

![](../.img/06-javascript/javascript-bildspel-13.png "Google Shape;163;p21")

## Slide 10

Förändra stilmallen för ett element

![](../.img/06-javascript/javascript-bildspel-14.png "Google Shape;169;p22")

## Slide 11

Variabler

Variabler i JavaScript deklareras med nyckelordet  let . Det går att deklarera variabler utan nyckelordet  var , men då blir dessa variabler globala. Detta bör undvikas!

Villkor, operatorer och loopar

Jämförelse operatorerna == eller ===

Om du använder === testar du även att båda sidor är av samma datatyp. 0 === ”0” är inte sant, men 0 == ”0” är sant.

let   x  =  5 ;

const   z  = 1 5 ;

y  =  12 ;  // Bör undvikas

if ( x  ==  5 ) {

   alert ( "x == 5" );

} else  {

   alert ( "x != 5" );

}

for ( let   i  =  0 ;  i  \<  5 ;  i ++) {

   alert ( "i == "  +  i )

}

## Slide 12

Arrayer

Deklaration

Tilldelning av värde n

Utskrift

let   arrayOne  =  new   Array ();    // Skapar tom array

let   arrayTwo  = \[\];             // Skapar tom array

let   arrayThree  = \[ 1 , 2 , 3 , 4 , 5 \];  // Skapar och initierar en array

arrayOne . push ( 1 );

arrayOne . push ( 2 );

arrayOne . push ( 3 );

arrayOne \[ 0 \] =  5 ;   // Nytt värde på position 0

\<script\>

   let   words  = \[ 'Hello' ,  ' ' ,  'World' ,  '!' \];

   for  ( let   i  =  0 ;  i  \<  words . length ;  i ++) {

      document . write ( words \[ i \]);

  }

  for  ( const   word   of   words ) {

     document . write ( word );

  }

\</script\>

## Slide 13

Funktioner

Anrop av funktion

Deklaration

Vi tittar på funktioner i JavaScript för att kunna dra nytta av detta när vi går in på händelsehantering.

En funktion består av kodavsnitt som exekveras när ett anrop av funktionen sker. Om man vill att funktionen  ska  returnera ett värde så använder man nyckel ordet ”return”  följt av  värdet som skall returneras.

function   functionName () {

   kod  ...;

   return  ...;

}

functionName ();

// Om funktionen returnerar värde

let  x =  functionName ();

## Slide 14

Händelsehantering och inläsning av data

Alla dokumentobjekt (html-element) kan utlösa händelser som sedan startar ett JavaScript i form av ett funktionsanrop. Nedan beskrivs några vanliga händelser som kan utlösas.

![](../.img/06-javascript/javascript-bildspel-15.png "Google Shape;206;p26")

## Slide 15

För att skapa en händelse lyssnare skall man utföra följande steg.

- Skapa den funktion som skall anropas då händelsen utlöses.
- Registrera så att rätt element känner av en viss händelse och anropar  funktionen som skapades ovan.

![](../.img/06-javascript/javascript-bildspel-16.png "Google Shape;212;p27")

![](../.img/06-javascript/javascript-bildspel-17.png "Google Shape;213;p27")

## Slide 16

Praktiska exempel med händelsehantering

![](../.img/06-javascript/javascript-bildspel-18.png "Google Shape;219;p28")

index.html

script.js

Ligger i underkatalogen script

![](../.img/06-javascript/javascript-bildspel-19.png "Google Shape;224;p28")
