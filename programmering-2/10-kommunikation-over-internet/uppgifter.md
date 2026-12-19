---
titel: Uppgifter i kommunikation över internet
kurs: programmering-2
moment: 10-kommunikation-over-internet
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, nätverk, socket, trådar, synkronisering, undantag, överlagring]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i kommunikation över internet

_Programmering 2 · Moment 10 · Kommunikation över internet · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Kommunikation över internet](kommunikation-over-internet.md) innan du börjar. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vad är en socket?
2. Vad är en `ServerSocket` i Java, och hur skiljer den sig från en vanlig `Socket`?
3. Varför anger man en port när man skapar en socket?
4. Vad är skillnaden mellan en `Socket` och en `DatagramSocket` i Java?
5. Vad innebär det att en metod eller till exempel en `HashMap` är synkroniserad?
6. På vilka sätt kan man hantera undantag i Java?
7. Vad menas med överlagrade metoder?

## Praktiska uppgifter

### Uppgift 1

Bygg klart spelet med klient och server från genomgången, från [spelservern](kommunikation-over-internet.md#multiplayerspelet-spelservern) till [klienten](kommunikation-over-internet.md#spelet-klienten). Kör det med några klasskamrater.

### Uppgift 2

Se till att konstruktorn i `PlayerThread` inte kastar undantaget `IOException`.

### Uppgift 3

**C-nivå.** Om den egna spelaren hamnar utanför spelplanen ska den dö och spelet avslutas.

- Klienten skickar ett meddelande till servern med ett lämpligt kommando. Tips: undersök `Command.java`.
- Servern tar bort spelaren.
- Servern meddelar alla klienter att spelaren ska tas bort. Kontrollera om det redan sker automatiskt.
- Klienterna tar bort den döda spelaren ur sina spel. Kontrollera om det redan sker automatiskt.

### Uppgift 4

Välj en av uppgifterna nedan.

#### Chattprogram

**C-nivå.** Skapa en egen chatt med ett grafiskt gränssnitt i klienten. En stomme finns i 💻 [`kod/chattklient`](kod/chattklient/ChatClient.java).

Gör klienten användarvänlig och tillgänglig enligt [genomgången i moment 9](../09-mvc-och-separation-av-logik/mvc-och-separation-av-logik.md#gör-programmet-tillgängligt):

- Koppla etiketten till textfältet med `setLabelFor`.
- Låt Enter skicka meddelandet.
- Visa ett begripligt meddelande när anslutningen misslyckas eller bryts.

![Chattfönster med en meddelandelogg där fyra personer har skrivit, ett textfält med etiketten Meddelande och knappen Skicka.](../.img/10-kommunikation-over-internet/uppgifter-chattklient.png)

#### Effektivisera spelet

**A-nivå.** Gör om spelet och byt ut `Socket` mot `DatagramSocket`. Det är enklast, och kanske bäst, att behålla en `Socket` för själva anslutningen till servern.

🌐 [Föreläsningsanteckningar om TCP- och UDP-socketar i Java](https://phoenix.goucher.edu/~kelliher/s2011/cs325/feb25.html) från Goucher College visar hur `DatagramSocket` och `DatagramPacket` används.[^udp]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^udp]: Se även 📖 [Oracles handledning om datagram](https://docs.oracle.com/javase/tutorial/networking/datagrams/index.html).
