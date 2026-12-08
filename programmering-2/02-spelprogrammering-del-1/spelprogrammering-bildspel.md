## Programmering 2 Spelprogrammering 1 med Java och Eclipse

## Slide 2

Grundstrukturen för ett spelprogram

- Spelloop (gameLoop) Själva hjärtat, en loop (ofta while) som “snurrar runt” och lyssnar på händelser, uppdaterar och renderar.
- Uppdatering (update) Skrivs som en separat metod och uppdaterar lägen på spelfigurer.
- Rendering (render) Separat metod som ritar ut bakgrund och spelfigurer på spelets rityta, ofta en Canvas.
- händelselyssnare  Lyssnar på händelser som tangentnedtryckningar. I java kommer vi använda oss av ett s.k. gränssnitt som heter  KeyListener .

## Slide 3

Spelbiblioteket  se.egy.graphics.v7. 6.4 .jar 

- Innehåller bl. a. klassen GameScreen
- Hämta biblioteket från  data.egyweb.se/graphics/
- Spara biblioteket på lämpligt ställe
- Importera biblioteket till projektet

<!-- -->

- Högerklicka på projektet och välj “Build Path/Add External Archives…”
- Välj filen se.egy.graphics.v7. 6.4 .jar som du laddade ner

## Slide 4

| public   class  Game  implements  KeyListener{    private   boolean  gameRunning =  true ;    private  GameScreen gameScreen =  new  GameScreen( "Game" ,                800, 600,  true );  // false vid testkörning    public  Game(){ 	gameScreen.setKeyListener( this ); 	loadImages(); 	gameLoop();   }    public   void  loadImages(){}    public   void  update(){}    public   void  render(){}    public   void  gameLoop(){ 	 while (gameRunning){ 	  update(); 	  render(); 	   // Fördröjning 	   try  { 		 Thread .sleep(10); 	  }  catch  ( InterruptedException  e) {}       }   } |
|----|

|    /\*\* Spelets tangentbordslyssnare \*/    public   void  keyTyped(KeyEvent e) {}    public   void  keyPressed(KeyEvent e) {}    public   void  keyReleased(KeyEvent e) {}    public   static   void  main( String \[\] args) { 	 new  Game();   } } |
|----|

## Slide 5

Lägg till bilder i Eclipse-projekt

- Höger-klicka på projektet och välj  New/Source Folder . Döp katalogen till “ resources ”.
- Flytta en bild i datorn till den katalogen. 

![](../.img/02-spelprogrammering-del-1/spelprogrammering-bildspel-1.png "Google Shape;77;p17")

## Slide 6

private   Image  ship;

ship  =   new   ImageIcon ( "images/ship.png" ) . getImage();

private   Canvas  gameCanvas;

public   void   createWindow (){    gameCanvas  =   new   Canvas ();    gameCanvas . setSize( 800 ,  600 );    gameCanvas . setFocusable( false );              this . add(gameCanvas);     this . pack();     this . setVisible( true );     this . setDefaultCloseOperation(EXIT_ON_CLOSE); }

![](../.img/02-spelprogrammering-del-1/spelprogrammering-bildspel-2.png "Google Shape;84;p18")

Canvas

800x600

## Slide 7

private   int  x, y;

x  =  gameCanvas . getWidth() / 2   -  ship . getWidth( null ) / 2 ; y  =  gameCanvas . getHeight()  -  ship . getHeight( null );

public   void   render (){      Graphics2D  g  =  ( Graphics2D )gameCanvas . getGraphics();              g . setColor( Color . BLACK);     g . fillRect( 0 ,  0 , gameCanvas . getWidth(), gameCanvas . getHeight());     g . drawImage(ship, x, y,  null ); }

## Slide 8

private   HashMap\<String, Boolean\>  keyDown  =   new   HashMap\<\> ();

// Sätt “left” och “right” till false

public   void   keyPressed ( KeyEvent   e ) {       int  key  =  e . getKeyCode();       if (key  ==   KeyEvent . VK_LEFT)         keyDown . put( "left" ,  true );       else   if (key  ==   KeyEvent . VK_RIGHT)         keyDown . put( "right" ,  true ); }      public   void   keyReleased ( KeyEvent   e ) {       int  key  =  e . getKeyCode();       if (key  ==   KeyEvent . VK_LEFT)         keyDown . put( "left" ,  false );       else   if (key  ==   KeyEvent . VK_RIGHT)         keyDown . put( "right" ,  false ); }

public   void   update (){      if (keyDown . get( "right" ))         x  +=   5 ;      if (keyDown . get( "left" ))         x  -=   5 ; }
