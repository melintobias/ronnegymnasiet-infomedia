# Teoriuppgifter

Dessa redovisas muntligt med det praktiska.

1.  Förklara begreppet inkapsling. Varför kan detta vara att föredra före arv?

2.  Förklara begreppet överskuggning och överlagring i OOP.

3.  Vad är dubbelbuffring och vilka problem kan detta förbättra i ett spel.

# Praktiska uppgifter

## DEL E - D

### Uppgift 1

Gör klart i teorin kap 2, "MVC i praktiken". Du skall få ett av dina spel att fungera. Det kommer inte fungera att enbart "klippa och klistra" kod från teorin. Du måste lösa vissa problem på egen hand.

### Uppgift 2

Repetera tidigare delar av kursen så att du behärskar grundläggande OOP.

## DEL C - A

### Uppgift 1

Se till att spelet som teorin mynnar ut i (3.7 Ett enkelt spel 🛠️) fungerar.

Implementera även dubbelbuffring med ***BufferStrategy***.

### Uppgift 2

Skapa metoden ***private void createWindow()***.

Flytta nu all kod som har med skapandet av fönster, canvas och bufferStrategy i ***konstruktorn*** till metoden ***createWindow***.

Anropa i stället den nya metoden från konstruktorn.

### Uppgift 3

Metoderna ***render*** har mycket gemensam kod. Se till att bryta ut de gemensamma kodsegmenten och skapa metoder som anropas i stället.

Tänk på att du inte skall köra raden nedan mer än en gång under en och samma rendering.

|                                                          |
|----------------------------------------------------------|
| Graphics2D g = (Graphics2D)backBuffer.getDrawGraphics(); |

### Uppgift 4

Ta ett av era spel och byt ut GameScreen mot er egna GameView.

Se nu till att göra nödvändiga förändringar så att spelet fungerar igen. Ni får i nuläget **inte** ändra i ***GameView***.

Om problem uppstår där förändringar är absolut nödvändiga, så kontakta läraren.

### Uppgift 5

Gör så att GameView kan renderas med en valfri bakgrundsbild.

### ↑Uppgift 6

I förra momentet blev det problem med rendering av flera objekt. GameScreen löste detta genom att använda metoderna

***beginRender()***

***openRender()***

***show()***

Render-metoden kunde se ut som nedan i eran class, controller (Game eller GameMain).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public void</strong> render(){</p>
<p>gameScreen.beginRender();</p>
<p>gameScreen.openRender(msg);</p>
<p>gameScreen.openRender(spriteList);</p>
<p>gameScreen.show();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Skapa egna metoder som klarar av detta i GameView
