## Programmering i Java

Moment 2

## Några praktiska råd

- Använd AI som ett interaktiv läromedel
- Klipp och klistra
- Modifiera
- Lek och skapa
- Våga göra fel
- Programmer ofta
- Programmera i par

## Slide 3

Grundstruktur vid programkonstruktion

Input

För att kunna utföra en uppgift behöver programmet information. Det kan vara från skärmen, sensorer eller en fil på internet.

Output

Resultatet av programmet! Kan vara en siffra, bild, en motor som startar.

Sekventiell exekvering

Exekverar instruktioner, en efter en.

Villkorsstyrd exekvering

Utifrån ett villkor, hoppar över eller exekverar ett visst antal instruktioner.

Repetition

Repeterar ett antal instruktioner, ofta med viss variation.

Återanvändning

Ett antal instruktioner i en sekvens skrivas separat och namnges för 

att kunna anropas flera gånger från programmet.

## Kom igång med Eclipse

![](../.img/02-introduktion-till-java/introduktion-till-java-bildspel-1.png "Google Shape;79;p16")

Källkod Hello.java

Kompilera till byteskod Hello.class

Kör Hello.class med Java Runtime Enviroment (JRE)

## class och main

public   class  KlassNamn {

}

![](../.img/02-introduktion-till-java/introduktion-till-java-bildspel-2.png "Google Shape;88;p17")

public   class  KlassNamn {

    public   static   void  main(String\[\]  args ){

       

           Koden placeras här

   }

}

Brackets { … }

Används för att visa var något börjar och slutar.

## Utmatning							Inmating

public   class  Hello {

    public   static   void  main(String\[\]  args ) {

   	

       System. out .println( "Hello World" );   

   }

}

System. out .println( "Hej \\"Lisa\\"" );

JOptionPane. showMessageDialog ( null ,  " Hej " );

import  java.util.Scanner;

public   class  PersonInfo {

   public   static   void  main(String\[\]  args ) {

        Scanner  input  =  new  Scanner(System. in );

   	

   	  System. out .println( "Skriv in ditt namn:" );

   	  String  name  =  input .nextLine();

   	

   	  System. out .println( "Ange din ålder:" );

   	   int   age  =  input .nextInt();

   	

   	  System. out .println( name  +  " är "  +  age  +  " 

år gammal" );

   String  firstName  =  

          JOptionPane. showInputDialog ( "Skriv 

                           in ditt förnamn" );

                                                 

   }

}

## Primitivadatatyper

| Datatyp | Representerar        | Minnesstorlek, bitar | Intervall, ca max-min     |
|---------|----------------------|----------------------|---------------------------|
| int     | Heltal (0, 4, -11)   | 32                   | -2 31  - 2 31             |
| double  | Flyttal (1.23453)    | 64                   | -1.7x10 308  - 1.7x10 308 |
| float   | Flyttal (1.235)      | 32                   | -3.4x10 38  - 3.4x10 38   |
| char    | Tecken, heltal (A,b) | 16                   | 0 - 65 535                |
| boolean | true eller false     | 1                    | \-                        |

## Deklaration och tilldelning av variabler

int   age ;	// Deklaration

int   yearLeft  = 22;	// Deklaration och tilldelning

yearsLeft  = 65 -  age ; 	// yearsLeft tilldelas 65-age

/\*\*

 \* Förbjudet att tilldela från vänster

 \* till höger

 \*/

65 -  age = yearsLeft ;

## Samlingsklassen String

String tillhör inte de primitiva datatyperna utan är en samlingsklass för tecken. Skillnaden är att en primitiv datatyp endast innehåller ett värde och inget mer, medans String-klassen innehåller ett antal tecken av den primitiva datatypen char. Dessutom har ett String-objekt ett antal metoder som kan hantera textinnehållet.

Deklaration och tilldelning

String  name  =  "Henrik Bygren" ;

String  firstName  =  "Henrik" ;

String  surName  =  "Bygren" ;

              	

String  name  =  "Namn: "  +  surName  + ", "  +  firstName ;

## Samlingsklassen String

String  name  =  "Henrik Bygren" ;

char   charAtPos3  =  name .charAt(2); 

## Aritmetik eller räknelära

De fyra räknesätten:  +	  - 	\*   /  

Modulus %, det 5:e räknesättet

 

| Vad blir resten vid heltals divisionen 8/3? Svar:  Eftersom 3 går 2 hela gånger i 8 blir resten 2  (8 - 3x2 = 2). |
|----|

| import  java.util.Scanner;   public   class  IntegerArithmetic {        public   static   void  main(String\[\]  args ) {     	  Scanner  input  =  new  Scanner(System. in );       	  System. out .println( "Mata in två heltal som skall divideras: " );     	   int   nrOne  =  input .nextInt();     	   int   nrTwo  =  input .nextInt();     	                int   div  =  nrOne / nrTwo ;     	   int   remainder  =  nrOne % nrTwo ;     	     	  System. out .println( "Kvot="  +  div  +  " Rest="  +  remainder );     } } |
|----|

## Exempel 6.2.2

Modulus är användbart vid tidsomvandlingar. Programmet omvandlar en inläst tid i sekunder till timmar, minuter och sekunder.

Läser in antalet sekunder i variabeln  sec .

Beräknar antalet timmar. Hur många gånger går 3600 i  sec   (1h = 3600s)?

Antalet sekunder som återstår av tiden, vilket är resten från divisionen ovan.

Beräknar antalet minuter. Hur många gånger går 60 i  secLeft  (1min = 60s)?

![](../.img/02-introduktion-till-java/introduktion-till-java-bildspel-3.png "Google Shape;142;p24")
