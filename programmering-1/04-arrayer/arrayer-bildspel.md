## Slide 1

Programmering 1

Henrik Bygren

Fält eller Array, byt plats

## Slide 2

public   class   Array  {

	 public   static   void  main(String\[\]  args ) {

		 int   tal1  = 5;

		 int   tal2  = 7;

		 int   tal3  = 2;

		...

		 int   tal100  = 22; 

	}

}

A ntag att vi skall lagra väldigt många värden

Inte bra!!

## Slide 3

![](../.img/04-arrayer/arrayer-bildspel-1.png "Google Shape;98;p15")

## Slide 4

public   class  Array {

	 public   static   void  main(String\[\]  args ) {

		 int \[\]  tal  =  new   int \[100\];

		

		 tal \[0\] = 5;

		 tal \[1\] = 7;

		 tal \[2\] = 2;

		...

		 tal \[99\] = 22;

	}

}

Deklaration av fält/array

## Slide 5

public   class  ArrayTvå {

	 public   static   void  main(String\[\]  args ){

		 int \[\]  tal  = {2, 5, 7, 1};

		

		System. out .println( "tal1 = "  +  tal \[0\] +  "tal2 = "  + 

									 tal \[1\]);

	}

}

Deklaration och tilldelning av fält/array

## Slide 6

Byt plats på värden i fält/array 

![](../.img/04-arrayer/arrayer-bildspel-2.png "Google Shape;118;p18")

int   temp  =  tal \[0\]; 	 	

tal \[0\] =  tal \[2\];			

tal \[2\] =  temp ;	
