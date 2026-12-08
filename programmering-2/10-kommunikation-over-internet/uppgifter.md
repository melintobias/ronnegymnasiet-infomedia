# Teoriuppgifter

1.  Vad är en socket?

2.  Vad är en ServerSocket i java och vad skiljer sig den i från en vanlig socket?

3.  Varför anger man en port när man skapar en socket?

4.  Vad är skillnaden mellan en Socket och en DatagramSocket i Java?

5.  Vad innebär att en metod eller exempelvis en HashMap är synkroniserad?

6.  På vilka sätt kan man ta han om undantag i Java?

7.  Vad menas med överlagrade metoder?

# Praktiska uppgifter

### Uppgift 1

Gör klart exemplet med ett klient-server-spelet i teorin.

### Uppgift 2

Se till att konstruktorn i PlayerThread inte kastar undantaget IOException.

### Uppgift 3

Implementera så att om den egna spelaren åker utanför spelplanen skall den dö och spelet avslutas.

- Klienten skickar meddelande till server med lämpligt kommando.\
  Tips! Undersök Command.java.

- Se till att servern plockar bort spelaren.

- Notifierar alla klienter om att spelaren skall plockas bort. Kontrolleras om det redan görs per automatik.

- Klienterna skall plocka bort den döda spelaren från respektive spel. Kontrollera om detta redan görs per automatik.

### ↑Uppgift 4

Välj en av nedanstående uppgifter.

#### ↗ Chatprogram

Skapa ett egen chat som använder ett grafiskt gränssnitt till klienten.\
En grundstomme som Eclipse-projekt kan laddas ner här: [<u>ChatClient.zip</u>](https://drive.google.com/file/d/1VxmV8s3xrLXGWn2AaedndXetW-sV3bB4/view?usp=sharing)

![](../.img/10-kommunikation-over-internet/uppgifter-1.png)

#### ↑ Effektivisera spelet

Gör om spelet men byt ut Socket mot DatagramSocket. Enklast och kanske bäst med en Socket för själva anslutningen till servern.

[<u>Bra länk-\></u>](https://phoenix.goucher.edu/~kelliher/s2011/cs325/feb25.html)
