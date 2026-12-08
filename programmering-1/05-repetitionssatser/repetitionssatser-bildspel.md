## Slide 1

Programmering 1

Repetitionssatser

Henrik Bygren

![loop.png](../.img/05-repetitionssatser/repetitionssatser-bildspel-1.png "Google Shape;58;p13")

## Repetitionssatser

|     |     |
|-----|-----|

![](../.img/05-repetitionssatser/repetitionssatser-bildspel-2.png "Google Shape;64;p14")

Kod som skall köras flera gånger

![](../.img/05-repetitionssatser/repetitionssatser-bildspel-3.png "Google Shape;67;p14")

## Repetitionssatser

WHILE

| int i = 0; while(i \< 10){    	System.out.print(i + ", ");        i++; } |
|-------------------------------------------------------------------------|

Hur länge?

## Repetitionssatser

| for(int i = 0; i \< 10; i++){    	System.out.print(i + ", "); // i är lokal i detta scope {} } |
|----|

FOR

Startvärde

Hur länge?

Sist i loopen

## NU, NYTTAN MED ARRAY!

![](../.img/05-repetitionssatser/repetitionssatser-bildspel-4.png "Google Shape;94;p17")

## Slide 6

public   class  Statistik {

 

       	 public   static   void  main(String\[\]  args ) {

                  	Scanner  input  =  new  Scanner(System. in );

                  	

                  	System. out .println( "Detta program skapar statistik av ett antal heltal" );

                  	System. out .println( "På hur många heltal skall  beräkningen  ske på: " );

                  	 int   antal  =  input .nextInt();

                  	

                  	 int \[\]  talArray  =  new   int \[ antal \];

                  	

                  	 /\*\*

                  	 \* Läser in heltalen till arrayen talArray

                  	 \*/

                  	 for ( int   i  = 0;  i  \<  antal ;  i ++){

                             	System. out .print( "Mata in tal nr "  + ( i +1) +  ": " );

                             	 talArray \[ i \] =  input .nextInt();

                  	}

                  	

                  	 /\*\*

                  	 \* Beräknar summan av alla heltal

                  	 \*/

                  	 int   summa  = 0;

                  	

                  	 for ( int   i  = 0;  i  \<  antal ;  i ++){

                             	 summa  +=  talArray \[ i \];

                  	}

                  	

                  	System. out .println( "Summan = "  +  summa );

       	}

}

## Repetitionssatser

DO-WHILE

| int i = 0; do{    	System.out.print(i + ", ");        i++; }while(i \< 10);  // OBS! semikolon “;” |
|----|

Hur länge?
