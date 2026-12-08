## Slide 1

![](../.img/09-mvc-och-separation-av-logik/mvc-bildspel-1.png "Google Shape;54;p13")

MVC-Arkitekturen

View

Gränssnittet mot användaren. I  vårt spel är detta  GameScreen . Gränssnitt behöver inte vara grafiskt.

Controller

Controllern är programmets styrenhet och sköter samspelet mellan modellen och vyn. I Vårt program är detta  GameMain .

Model

Programmets bild av verkligheten. I vårt spel är det våra Entiteter som  AlienEntity ,  ShipEntity  och  MissileEntity . Förändringar i dessa skall inte medföra att förändringar måste göras i de övriga delarna.

## Slide 2

View

Controller

Model

![](../.img/09-mvc-och-separation-av-logik/mvc-bildspel-2.png "Google Shape;67;p14")

![](../.img/09-mvc-och-separation-av-logik/mvc-bildspel-3.png "Google Shape;68;p14")

![](../.img/09-mvc-och-separation-av-logik/mvc-bildspel-4.png "Google Shape;69;p14")

![](../.img/09-mvc-och-separation-av-logik/mvc-bildspel-5.png "Google Shape;70;p14")

Uppdatera

Rendera

GameScreen

GameMain/GameController

ShipEntity /AlienEntity/Entity  (+ Map)

![](../.img/09-mvc-och-separation-av-logik/mvc-bildspel-6.png "Google Shape;82;p14")

public void  render(Drawable drawObj) {

   Graphics2D g = (Graphics2D)canvas.getGraphics();

   g.setColor(Color.black);

   g.fillRect( 0 ,  0 , width, height);

   drawObj.draw(g);

}

public void  render() {

    gv .render( Ship );

}

public void  draw(Graphics2D g) {

    g.drawImage(image,( int )xPos,( int )yPos, null );

}

## Slide 3

public void  render(Drawable drawObj) {

   Graphics2D g = (Graphics2D)canvas.getGraphics();

   g.setColor(Color.black);

   g.fillRect( 0 ,  0 , width, height);

   drawObj.draw(g);

}

public void  draw(Graphics2D g) {

     g.drawImage(image,( int )xPos,( int )yPos, null );

}

public void  render() {

    gv .render( entityList );

}
