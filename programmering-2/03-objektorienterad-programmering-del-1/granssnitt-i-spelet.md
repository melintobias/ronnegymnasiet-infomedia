## Slide 1

Gränsnittet  Drawable

public Interface  Drawable {

	 public void  draw (Graphics2D  g );

}

Klassen   ImgContainer

public class  ImgContainer   implements   Drawable {

    . . .

     public void  draw (Graphics2D  g ){

          g.drawImage(image, (int)x, (int)y, null);

     }

}

I Vårt spel

ImgContainer  player  = new ImgContainer(20, 30, "playerImg.png");

## Slide 2

![](../.img/03-objektorienterad-programmering-del-1/granssnitt-i-spelet-1.png "Google Shape;64;p14")

GameScreen

Skapar ett grafiskt fönster som innehåller en "Canvas" som grafik kan renderas på.

För att rendera på Canvas:en så gör man detta genom canvasens  Graphics2D  objekt. Den brukar vi benämna i kod med namnet  g .

I  GameScreen  finns metoden:

Canvas

public void  render (Drawable  drawable ){

	Graphics2D  g  = (Graphics2D)canvas.getDrawGraphics();

	drawable.draw( g );

}

När vi vill rendera något på GameScreen så anropar vi metoden render och skickar med objektet som skall renderas

gameScreen.render(player);

## Slide 3

GameScreen  har flera "varianter" av metoden  render.

Enda skillnaden är inparametrarna till metoderna.

Detta kallas för  överlagring .

public   void  render(Drawable  drawable )  					 // Renderar ett objekt

public   void  render(Drawable\[\]   drawableArray )				 // Renderar en primitiv-array med objekt

public   void  render(Collection\<?  extends  Drawable\>  drawableList )	 // Renderar exempelvis en ArrayList med objekt

public   void  render(Image  img ,  int   x ,  int   y )					 // Renderar en bild på en viss position
