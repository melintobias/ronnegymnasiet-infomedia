## Slide 1

Programmering 1

![](../.img/06-metoder/metoder-bildspel-1.png "Google Shape;55;p13")

- Metoder 1, Introduktion

## Slide 2

Programmering 1

 Metoder

Vad är metoder

Metoder

- delar upp programmet i mindre delar
- utför en bestämd uppgift
- kan ta emot data och returnera data
- I vissa språk används termen  funktion

![](../.img/06-metoder/metoder-bildspel-2.png "Google Shape;63;p14")

![](../.img/06-metoder/metoder-bildspel-3.png "Google Shape;64;p14")

![](../.img/06-metoder/metoder-bildspel-4.png "Google Shape;65;p14")

| Lådan tar emot ett tal och levererar tillbaka kvadraten på talet Lådan tar emot två tal och levererar tillbaka det minsta talet. Lådan anropas och skriver då ut en meny på skärmen |
|----|

Black box

## Slide 3

Programmering 1

 Hur skapar man Metoder

När man skapar en metod är det viktigt att metoden  

- utför en bestämd sak, detta för att separera olika delar av programmet
- har ett namn som beskriver vad den gör
- har en kommentar som beskriver metoden

| /\*\*  \* Metoden ...  \*/ public   static   returtyp  metodNamn( typ   variabelnamn,  typ  variabelnamn, ... ){ 	// Kod 	return värde eller variabel; } |
|----|

Variablerna i parentesen kallas  parametrar  eller  argument .

## Slide 4

Programmering 1

 Metod som kvadrerar två tal

public   static   int  square( int   number ){

  	 int   sqr  =  number  \*  number ;

  	 return   sqr ;

}

- public static Förklaringen till varför vi skriver detta kommer i nästa moment, men skall vara med.
- int  före metodnamnet, square talar om vilken typ av värde som metoden returnerar. I detta fall ett heltal, int.
- square namnet på metoden.
- int number talar om att metoden tar emot ett heltal av typen int och lagrar värdet i variabeln,  parametern ,  number . parametern  number  kan användas i metodens kod.
- return sqr Här returneras värdet på variablen  sqr .

## Slide 5

Programmering 1

 Anrop av en Metod

| int   number  = 5;  int   sqr  =  square ( number ); |
|------------------------------------------------------|

![](../.img/06-metoder/metoder-bildspel-5.png "Google Shape;89;p17")

## Slide 6

Programmering 1

 Metoder utan returtyp

| public   static   void  printMenu(){  	System. out .println( "\[1\] Skriv in ett tal" );  	System. out .println( "\[2\] Summera" );  	System. out .println( "\[3\] Beräkna medel" );  	System. out .println( "\[4\] avsluta" ); } |
|----|

| public   static   void  printStars( int   nrOfStars ){ 	for ( int   i  = 0;  i  \<  nrOfStars ;  i ++){      	     System. out .print( '\*' );       } } |
|----|

| printStars (6); |
|-----------------|

| \*\*\*\*\*\* |
|--------------|

## Slide 7

Programmering 1

 Fullständigt exempel

| public   class  SquareTest {   	 /\*\*   	 \* Metoden beräknar kvadraten på ett heltal   	 \*/   	 public   static   int  square( int   number ){        	 int   square  =  number  \*  number ;        	 return   square ;   	}   	   	 public   static   void  main(String\[\]  args ) {        	Scanner  input  =  new  Scanner(System. in );        	        	System. out .println( "Mata in ett heltal" );        	 int   number  =  input .nextInt();        	        	 int   sqr  =  square ( number );        	        	System. out .println( number  +  "² = "  +  sqr );   	} } |
|----|

## Slide 8

Programmering 1

![](../.img/06-metoder/metoder-bildspel-1.png "Google Shape;110;p20")

- Metoder 2, Metoder i metoder

## Slide 9

Ange höjd och bredd på en rektangel du vill rita:

3 5

\*\*\*\*\*

\*\*\*\*\*

\*\*\*\*\*

Programmering 1

 Metod som anropar metoder

  	 public   static   void  printStars( int   nrOfStars ){

            for ( int   i  = 0;  i  \<  nrOfStars ;  i ++){

              System. out .print( '\*' );

          }

 	}

 	

      /\*\* Skriver ut en rektangel med stjärnor \*/

 	 public   static   void  printRectangle( int   width ,  int   height ){

      	 for ( int   i  = 0;  i  \<  height ;  i ++){

           	     printStars ( width );

           	    System. out .println();  // Radbrytning för ny rad.

      	}

 	}

Programkörning  

Metoder  

## Slide 10

Programmering 1

![](../.img/06-metoder/metoder-bildspel-1.png "Google Shape;126;p22")

- Metoder 3, Variabler, synlighet, scope

## Slide 11

Programmering 1

  Variabler, synlighet och scope

| Variabler existerar bara inom sitt  scope . I Java innebär detta att variablerna endast existerar inom ett block av kod. Dessa block avgränsas med { och }. Variabler existerar även i underblock. En metod är ett eget scope. Därför kan vi deklarera variabler med samma namn på två olika ställen i koden. |
|----|

| public   class  Scope {  // Scope 0       static   int   var_0 ;  // Synlig överallt, även i metoder   	       public   static   void  main(String\[\]  args ) { // Scope 1        	 int   var_1 ;  // Synlig i hela main d.v.s. scope 1, 2, 3A, 3 B. Inte Synlig i metoder        	{ // Scope 2                      int   var_2 ;  // Synlig i scope 2, 3A, 3 B                     { // Scope 3A                 	     int   var_3a ;  // Synlig i endast 3A                      } //--- END 3A ---             	                      { // Scope 3B                 	      int   var_3b ;  // Synlig i endast 3A                       } //--- END 3B ---        	  } //--- END 2 ---       } //--- END 1 --- } //--- END 0 --- |
|----|

## Slide 12

Programmering 1

![](../.img/06-metoder/metoder-bildspel-1.png "Google Shape;140;p24")

- Metoder 4,  Array som parameter till metoder

## Slide 13

Programmering 1

  Array som parameter till metoder

| Eftersom en array kan uppta ett stort minnesutrymme. Därför skickas endast adressen till minnet där arrayen ligger. Det man skickar som värde till metoden kallas för en  referens . Det innebär att, ändrar man arrayen inuti metoden så ändrar man även arrayen i main. Detta eftersom det är  samma array . |
|----|

Datorns minne

{1,2,3,4,.., 1000000}

public   static   void  changeArrayValue( int \[\]  array ){

     array \[2\] = 100;

}

int \[\]  talArray  = {1,2,3,4,...,1000000};

changeArrayValue( talArray )

## Slide 14

Programmering 1

![](../.img/06-metoder/metoder-bildspel-1.png "Google Shape;158;p26")

- Metoder 5,  Kommentera och dokumentera

## Slide 15

Programmering 1

  Kommentera och dokumentera

| Taggar | Beskrivning |
|----|----|
| @author | Namnet på utvecklaren. |
| @param | För att beskriva en parameter till en funktion |
| @return | Beskrivning vad metoden returnerar |
| @see | Anger en koppling till en annan metod eller klass. Om en metod använder en annan metod skall den nämnas här. |
| @since | När klassen skapades |
| @version | Version av koden. Uppdateras då ändringar görs. |

Om man kommenterar metoder och klasser korrekt enligt JavaDoc-standarden, så kan Eclipse (Java) skapa en dokumentation över klasser och metoder. 

Korrekta kommentarer ger även standardiserad dokumentation.

Till vår hjälp har vi ett antal JavaDoc-taggar.

## Slide 16

Programmering 1

![](../.img/06-metoder/metoder-bildspel-1.png "Google Shape;172;p28")

- Metoder 6\*, Rekursiva anrop av funktioner

OBS!  I ngår ej i kursen

## Slide 17

Programmering 1

 Rekursiva funktionsanrop,  Ingår ej i kursen

public   class  Fraktorial {

   public   static   int  fractorial( int   n ) {

      if ( n  == 1)

         return  1;

      else  {

         return   n  \*  fractorial ( n -1);

     }

  }

 

   public   static   void  main(String\[\]  args ) {

      int   number  = 4;

      int   result  =  fractorial (4);

    

     System. out .println( "Fakulteten av "  +  number  +  " = "  +  result );

  }

}

result = fractorial(4) 

fractorial(4) = 4 x  fractorial(3)

fractorial(3) = 3 x fractorial(2)

fractorial(2) = 2 x fractorial(1)

fractorial(1) = 1
