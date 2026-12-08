# Teoriuppgifter

1.  Vad är en **klass**?

2.  Vad är ett **objekt**?

3.  Vad menas med att man skapar en **instans av en klass**?

4.  Visa med **kod** hur man skapar en instans av klassen JFrame.

5.  Vilket **namn** valde du att döpa referensen till i uppgift 4?

6.  Vad kallas en variabel som tillhör en klass?

7.  Vad är skillnaden mellan **public** och **private**?

8.  Vad är och gör en **konstruktor**?

9.  Vilken regel gäller för konstruktorns namn?

10. Vad innebär det att man deklarerar något med **static**?

11. Varför använder man **set-** och **getmetoder** (åtkomstmetoder)?

# Praktiska uppgifter

### Uppgift 1

Uppgiften bygger på Lego Mindstorms. Gå igenom avsnittet om sensorer i [<u>dokumentet om leJOS</u>](https://docs.google.com/document/d/1erB5PuZXfYeyYBXxIXI6ypXawuc6Yxpbuxdh8tcgihg/edit?usp=sharing).

Roboten ska gå rakt fram till en vägg, på väggen finns en markör. Under färden kommer ett hinder dyka upp (ca 40 cm brett). Då skall roboten väja för detta hinder för att sedan återgå till sin tänkta rutt.

![](../.img/07-klasser-och-objekt/uppgifter-1.png)

### Uppgift 2

Utgå från programmet i exempel 5.1. Rita ut en fylld röd cirkel med radien = 30px på positionen (50,30).

### Uppgift 3

Utgå ifrån klassen Person i exemplet 3.2.1. Gör om klassen så att den följer klassdiagrammet nedan.

![](../.img/07-klasser-och-objekt/uppgifter-2.png)

printInfo() skall skriva ut namn, personnummer(ssn) och telefonnummer.

Skriv även en testklass, personTest som testar klassen Person.

### ↗Uppgift 4

Utgå ifrån klassen Person i exemplet 3.3.1 och 3.4.1.. Gör om klassen så att den följer klassdiagrammet nedan.

![](../.img/07-klasser-och-objekt/uppgifter-3.png)

Konstruktorn tar emot parametrarna name, ssn och phone.

Skriv även en testklass, personTest som testar klassen Person. Alla metoder skall testas!

### ↗Uppgift 5

Utgå ifrån programmet i exempel 5.1. Skapa en klass enligt klassdiagrammet nedan.

OBS! När du kör programmet kan du få upp 4:a kvadrater.

![](../.img/07-klasser-och-objekt/uppgifter-4.png)

Testa med programmet nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> java.awt.*;</p>
<p><strong>import</strong> javax.swing.JFrame;</p>
<p><strong>public</strong> <strong>class</strong> SquareTest <strong>extends</strong> JFrame {</p>
<p><strong>private</strong> Square s1, s2;</p>
<p><strong>public</strong> SquareTest() {</p>
<p>s1 = <strong>new</strong> Square(20, 30, 40, Color.<em><strong>red</strong></em>);</p>
<p>s2 = <strong>new</strong> Square(120, 130, 120, Color.<em><strong>blue</strong></em>);</p>
<p>setSize(400, 300);</p>
<p>setVisible(<strong>true</strong>);</p>
<p>setDefaultCloseOperation(<em><strong>EXIT_ON_CLOSE</strong></em>);</p>
<p>test();</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> test(){</p>
<p>s1.setPos(200, 50);</p>
<p>s2.setColor(Color.<em><strong>black</strong></em>);</p>
<p>s2.setSide(80);</p>
<p>repaint();</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> paint(Graphics g){</p>
<p>s1.draw(g);</p>
<p>s2.draw(g);</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>new</strong> SquareTest();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### ↗Uppgift 6

Framför väggen finns en svart linje. När ljussensorn (color sensor) känner av det svarta strecket skall roboten stanna.

Testa ljussensorn för olika underlag och se vad den ger för värde. Använd ambient-mode som exemplet i avsnitt 5.4 (Övriga Sensorer)

**Kortfattat**

float\[\] colorSample = new float\[3\];

EV3ColorSensor colorSensor = new EV3ColorSensor(SensorPort.S3);

colorSensor.getAmbientMode();

I while-loopen

colorSensor.fetchSample(colorSample, 0);

if(colorSample\[0\] \>= ...){

}

### ↗Uppgift 7

Gör Line “Following medPID”: [<u>https://docs.google.com/document/d/1y2jvwXx-wpjCrOMlYjsh1cwLjJu4Iwi3Q0yObKq-vDs/edit?usp=sharing</u>](https://docs.google.com/document/d/1y2jvwXx-wpjCrOMlYjsh1cwLjJu4Iwi3Q0yObKq-vDs/edit?usp=sharing)

Visa upp och förklara PID.
