## Slide 1

Från klass till Objekt

![](../.img/07-klasser-och-objekt/klasser-och-objekt-bildspel-1.png "Google Shape;55;p13")

## Slide 2

Skillnad mellan klass och objekt

| En  klass  är en beskrivning eller som en ritning. Ett  objekt  är det verkliga som skapats efter beskrivningen/ritningen. |
|----|

![](../.img/07-klasser-och-objekt/klasser-och-objekt-bildspel-2.png "Google Shape;62;p14")

![](../.img/07-klasser-och-objekt/klasser-och-objekt-bildspel-3.png "Google Shape;63;p14")

Ritning/Klass					       Objekt (instanser) av ritningen/klassen

## Slide 3

![Skärmavbild 2016-03-21 kl. 13.18.47.png](../.img/07-klasser-och-objekt/klasser-och-objekt-bildspel-4.png "Google Shape;69;p15")

| import  javax.swing.JFrame;   public   class  KlassTillObjekt1 {      public   static   void  main(String\[\]  args ){         JFrame  window  =  new  JFrame();                	          window .setSize(400, 300);          window .setVisible( true );     } } |
|----|

![](../.img/07-klasser-och-objekt/klasser-och-objekt-bildspel-5.png "Google Shape;71;p15")

## Slide 4

| public   class  Person {     public  String  name ;     public   int   age ;        public   void  printInfo(){   	System. out .println( "Namn: " + name );   	System. out .println( "Ålder: "  +  age );    } } |
|----|

| public   class  PersonTest { 	 public   static   void  main(String\[\]  args ){    	     /\* Skapar en  instanser av klassen  Person med referensen                 person1 och person2 till de olika  objekten  \*/    	    Person  person1  =  new  Person();    	    Person  person2  =  new  Person();    	    	     person1 . name  =  "Henrik Bygren" ;    	     person1 . age  = 52;    	            person2 . name  =  "Ewa Larsson" ;            person2 . age  = 32;    	    	     person1 .printInfo();    	     person2 .printInfo(); 	} } |
|----|

## Slide 5

![](../.img/07-klasser-och-objekt/klasser-och-objekt-bildspel-1.png "Google Shape;82;p17")

## Slide 6

Konstruktorn

| Konstruktorn är en metod som anropas då en instans av klassen skapas. |
|-----------------------------------------------------------------------|

| RegulatedMotor  LeftMotor  =  new  EV3LargeRegulatedMotor(MotorPort. B ); |
|----|

| public   class  Person { 	 public  String  name ; 	 public   int   age ; 	        /\*\* Konstruktor \*/ 	 public  Person(String  name ,  int   age ){     	    this . name  =  name ;     	    this . age  =  age ; 	} 	 	 public   void  printInfo(){     	   System. out .println( "Namn: "  +  name );     	   System. out .println( "Ålder: "  +  age ); 	} } |
|----|

Person  person1  =  new  Person( "Henrik Bygren" , 52);

## Slide 7

| public   class  Person { 	 private  String  name ; 	 private   int   age ; 	 	 /\*\* Konstruktor \*/ 	 public  Person(String  name ,  int   age ){      	     this . name  =  name ;      	     this . age  =  age ; 	} 	 	 /\*\* Åtkomstmetod, set - metod \*/ 	 public   void  setAge( int   age ){      	     this . age  =  age ; 	} 	 	 /\*\* Åtkomstmetod, get - metod \*/ 	 public   int  getAge(){      	     return   this . age ; 	} 	 	 public   void  printInfo(){      	    System. out .println( "Namn: "  +  name );      	    System. out .println( "Ålder: "  +  age ); 	} } |
|----|

Åtkomstmetoder, set- och getmetoder

## Slide 8

| Alla medlemmar som deklareras med  static  kan nås genom anrop med klassens namn. Det behövs ingen instans av klassen. Medlemmarna är gemensamma för alla instanser av klassen. Dessa kallas klassmetoder eller klassmedlemmar |
|----|

Varför kan man anropa metoder utan att skapa ett objekt?

| int root = Math . sqrt ( 9 ); |
|-------------------------------|

Varför kan vi starta ett program från en klass?

| Ett körbart program i java har en klass med metoden  public static void main(String\[\] args) . Eftersom metoden är deklarerad static behövs inte en instans av klassen skapas för att nå mainmetoden. När JVM startar en klass letar den efter main-metoden och kör den. |
|----|

## Slide 9

| public   class  SquareCalc { 	 	 public  SquareCalc() {    	     int   x  = 5;    	    System. out .println( "Kvadraten på "  +  x  +  " = "  + square( x )); 	}   	 public   int  square( int   a ) {    	     return   a \* a ; 	}   	 public   static   void  main(String\[\]  args ) {    	     new  SquareCalc(); 	} }   |
|----|

| public   class  SquareCalc { 	 	 public   static   int  square( int   a ) {    	     return   a \* a ; 	}   	 public   static   void  main(String\[\]  args ) {    	     int   x  = 5;    	    System. out .println( "Kvadraten på "  +  x  +  " = "  +  square ( x )); 	} } |
|----|
