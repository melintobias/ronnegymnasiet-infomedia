## Slide 1

Från klass till Objekt

![](../.img/03-objektorienterad-programmering-del-1/fran-klass-till-objekt-1.png "Google Shape;55;p13")

## Slide 2

Skillnad mellan klass och objekt

| En  klass  är en beskrivning eller som en ritning. Ett  objekt  är det verkliga som skapats efter beskrivningen/ritningen. |
|----|

![](../.img/03-objektorienterad-programmering-del-1/fran-klass-till-objekt-2.png "Google Shape;62;p14")

![](../.img/03-objektorienterad-programmering-del-1/fran-klass-till-objekt-3.png "Google Shape;63;p14")

Ritning/Klass					       Objekt (instanser) av ritningen/klassen

## Slide 3

![Skärmavbild 2016-03-21 kl. 13.18.47.png](../.img/03-objektorienterad-programmering-del-1/fran-klass-till-objekt-4.png "Google Shape;69;p15")

| import  javax.swing.JFrame;   public   class  KlassTillObjekt1 {      public   static   void  main(String\[\]  args ){         JFrame  window  =  new  JFrame();                	          window .setSize(400, 300);          window .setVisible( true );     } } |
|----|

![](../.img/03-objektorienterad-programmering-del-1/fran-klass-till-objekt-5.png "Google Shape;71;p15")

Klassen JFrame -\> Objekt

## Slide 4

| public   class  Person {     public  String  name ;     public   int   age ;        public   void  printInfo(){   	System. out .println( "Namn: " + name );   	System. out .println( "Ålder: "  +  age );    } } |
|----|

| public   class  PersonTest { 	 public   static   void  main(String\[\]  args ){    	     /\* Skapar en  instanser av klassen  Person med referensen                 person1 och person2 till de olika  objekten  \*/    	    Person  person1  =  new  Person();    	    Person  person2  =  new  Person();    	    	     person1 . name  =  "Henrik Bygren" ;    	     person1 . age  = 52;    	            person2 . name  =  "Ewa Larsson" ;            person2 . age  = 32;    	    	     person1 .printInfo();    	     person2 .printInfo(); 	} } |
|----|

## Slide 5

![](../.img/03-objektorienterad-programmering-del-1/fran-klass-till-objekt-1.png "Google Shape;83;p17")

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

Person

-  name : String

- age : int

+ Person(String, int)

+ setAge(int)

+ getAge():int

+ printInfo()

## Slide 8

| Alla medlemmar som deklareras med  static  kan nås genom anrop med klassens namn. Det behövs ingen instans av klassen. Medlemmarna är gemensamma för alla instanser av klassen. Dessa kallas klassmetoder eller  klassmedlemmar |
|----|

Varför kan man anropa metoder utan att skapa ett objekt?

| int root = Math . sqrt ( 9 ); |
|-------------------------------|

Varför kan vi starta ett program från en klass?

| Ett körbart program i java har  en klass  med metoden  public static void main(String\[\] args) . Eftersom metoden är deklarerad static behövs inte en instans av klassen skapas för att anropa main-metoden. När JVM startar en klass letar den efter main-metoden och kör den. |
|----|

## Slide 9

| public   class  SquareCalc { 	 	 public  SquareCalc() {    	     int   x  = 5;    	    System. out .println( "Kvadraten på "  +  x  +  " = "  + square( x )); 	}   	 public   int  square( int   a ) {    	     return   a \* a ; 	}   	 public   static   void  main(String\[\]  args ) {    	     new  SquareCalc(); 	} }   |
|----|

| public   class  SquareCalc { 	 	 public   static   int  square( int   a ) {    	     return   a \* a ; 	}   	 public   static   void  main(String\[\]  args ) {    	     int   x  = 5;    	    System. out .println( "Kvadraten på "  +  x  +  " = "  +  square ( x )); 	} } |
|----|

## Slide 10

Gränssnitt, interface

Ett gränssnitt i java påminner om en klass. I ett gränssnitt anger man ett antal metoder. Dessa metoder måste sedan skapas i de klasser som implementerar gränssnittet.

| public   interface  CalculatorXY {      public   double  calc();      public   double  getX();      public   double  getY(); } |
|----|

| public   class  AddXY  implements  CalculatorXY{ 	 private   double  x,y; 	 	 public  AddXY( double  x,  double  y) { 		 this .x = x; 		 this .y = y; 	}        // Nedanstående 3 metoder MÅSTE implementeras 	 public   double  calc() { 		 double  sum = x + y; 		 return  sum; 	} 	 public   double  getX() { 		 return  x; 	} 	 public   double  getY() { 		 return  y; 	} } |
|----|

## Slide 11

Gränssnitt, interface och polymorfism

En av fördelarna med gränssnitt är att de kan användas som inparameter till metoder. Detta innebär att alla klasser som implementerar ett visst gränssnitt kan också skickas till metoder som tar emot detta gränssnitt. Detta brukar kalla  polymorfism , olika klasser kan skickas till samma metod. Detta tack vare att de implementerar samma gränssnitt.

## Slide 12

Gränssnitt, interface och polymorfism

| public   interface  Drawable {      /\*\*       \*  Renderar figuren / bilden       \*   @param  g grafikobjekt som figuren skall renderas av.      \*/      public   void  draw(Graphics2D g); } |
|----|

| /\*\*   \*  Renderar en enskild Drawable.   \*  Kan exempelvis vara en bild som lagrats i en { @ link ImgContainer}.   \*     \*   @param  drawable Bildbehållaren  \*/ public  void render(Drawable drawable) {     beginRender();     drawable.draw(g);     show(); } |
|----|

I spelbiblioteket ni importerat följer gränssnittet  Drawable  med.

Detta gör att alla klasser som implementerar  Drawable   måste  implementera metoden  draw . Om vi tittar på Klassen  GameScreen  och specifikt hur en av metoderna  render  är skriven.
