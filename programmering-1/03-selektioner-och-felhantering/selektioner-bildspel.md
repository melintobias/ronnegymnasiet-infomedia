## Slide 1

Programmering 1

Henrik Bygren

Villkorssatser

## If - satsen

if ( villkor == true/false ){

	// OM true

	System. out .println( ”SANT" );

} else {

	// OM false

	 int   yearsToRetire  = 65 -  age ;

	System. out .println( ”FALSKT, inte sant );

}

## Slide 3

| Relationsoperatorer      | Symbol | Exempel | Värde |
|--------------------------|--------|---------|-------|
| Lika med                 | ==     |  3 == 5 | false |
| Skilt ifrån              | !=     | 3 != 5  | true  |
| Större än                | \>     | 3 \> 5  | false |
| Större än eller lika med | \>=    | 3 \>= 5 | false |
| Mindre än                | \<     | 3 \< 5  | true  |
| Mindre än ler lika med   | \<=    | 3 \<= 5 | true  |

if ( myAge  ==  friendsAge ){

	System. out .println( "Ni är lika gamla" );

}

## Slide 4

| Logisk operator | Symbol                | Exempel                | Värde |
|-----------------|-----------------------|------------------------|-------|
| OCH             | &&                    | (x ==7) && (y == 9)    | false |
| ELLER           | \|\|       (alt  \< ) | (x ==7) \|\| (y == 9)  | true  |
| ICKE            | !                     | !((x ==7) && (y == 9)) | true  |

int   x  = 7,  y  = 5;

if ( myAge  \>= 65 &&  myAge  \<= 75){

	System. out .println( "Du är mellan 65 OCH 75 år gammal" );

}

## Jämföra strängar  equals() eller equalsIgnoreCase()

String textEtt =  "Henrik" ;

String textTvå =  "Kalle" ;

		

if (textEtt.equals( "henrik" )){

	System.out.println( "Du heter Henrik" );

} else {

	System.out.println( "Du heter INTE Henrik" );

}

if (textEtt.equals(textTvå)){

	System.out.println( "Samma namn" );

} else {

	System.out.println( "Olika namn" );

}

## switch – case

int   val  =  input .nextInt();

		

switch ( val ){

	 case  1:

		// Kod om val == 1

		 break ;

	 case  2:

		 // Kod om val == 2

		 break ;

	case  3:

		 // Kod om val == 3

		 break ;

	 case  4:

		 // Kod om val == 4

		 break ;

	 default : // Måste inte vara med!!

		 // Kod om inget värde på val passar in

}
