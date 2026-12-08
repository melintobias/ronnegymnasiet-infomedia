**Denna guide förutsätter att du har en Mac där Eclipse redan är installerad. Dessutom måste leJOS vara installerad på din EV3, vilket troligen redan är gjort. Om du vill installera leJos på din EV3 kan du läsa mer på [<u>Kom igång med leJos och Mindstorms</u>](https://drive.google.com/open?id=1HIOJOrcwsAHCg3oZlksXq-cV3jRVYq3U1UfdgZK1XiI).**

## 1 Bygg en modifierad TRACKER3R

1.  Hämta byggbeskrivningen på [<u>http://www.lego.com/sv-se/mindstorms/build-a-robot/track3r\
    </u>](http://www.lego.com/sv-se/mindstorms/build-a-robot/track3r)Eller häftet som medföljer

2.  Bygg fram tom sidan 20, eller i häftet sid 8-23

3.  Bygg ihop IR-sensor sid 32 -34 (häftet sid 37-39), fäst på motsatt sida (se bild nedan).

4.  Fäst ljussensorn bredvid IR-sensorn.

5.  Koppla in sladdar.\
    Motorerna i ingång A-D.\
    Sensorerna, IR och Ljussensor i ingång 1-4.![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-1.png)\
    OBS! Det är viktigt att veta vilka ingångar som används när du programmerar

## 2. Förbered Eclipse för leJOS

1.  Gå till [<u>http://sourceforge.net/projects/ev3.lejos.p/files/</u>](http://sourceforge.net/projects/ev3.lejos.p/files/)\
    och hämta följande fil\
    [<u>leJOS_EV3_0.9.1-beta.tar.gz</u>](https://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/leJOS_EV3_0.9.1-beta.tar.gz/download)\
    Alternativt väljer du den version som är mest aktuell.

2.  Packa upp filen på lämpligt ställe på din dator: Eclipse behöver sökvägen dit senare.

3.  Packa därefter upp lejosimage.zip\
    ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-2.png)

4.  Öppna “Eclipse Marketplace”, som ligger under menyn “Help”.\
    https://lejos.sourceforge.io/tools/eclipse/plugin/ev3/

5.  Skriv “lejos” i sökrutan och klicka på “Go”.\
    ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-3.png)

6.  Välj “leJOS EV3 Plug-In” och installera.

7.  Öppna inställningar i Eclipse som ligger under menyn “Eclipse”.Välj alternativet leJOS i det vänstra fönstret.\
    ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-4.png)

8.  Klicka på knappen “Browse” bredvid rutan för “EV3_HOME”. Sök därefter upp katalogen som du packade upp under punkt 3 i föregående beskrivning (se även bilden nedan). Markera check-rutorna och fyll i “10.0.1.1” som bilden ovan visar.\
    \
    ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-5.png)

## 3. Koppla datorn med EV3

I stället för bluetooth kommer vi använda den medföljande sladden. Koppla in ena änden i EV3´s PC-ingång och andra änden till datorns USB-ingång.

## 4. Första leJOS projektet med motorer

Här går vi igenom hur man skapar och kör ett leJOS program. Samtidigt tittar vi på hur motorerna kan programmeras i denna miljö.

Det är viktigt att koppla motorer och sensorer till rätt-port. Se i koden! Det är enklare att ändra i koden om du kopplat fel.

|  |  |
|:---|:---|
| **Motorer** | **Sensorer** |
| ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-6.png) | ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-7.png) |

1.  Skapa ett nytt LeJOS projekt. Välj “File/New/project...”. Leta reda på “leJOS EV3” katalogen och välj “leJOS EV3 Project”. Välj lämpligt namn på ditt projekt.\
    OBS! Java 1.8 skall användas.

2.  Skapa en ny klass, i mitt fall LeJosMotorTest.java. Kopiera in koden nedan.

3.  Se till att koppla upp datorn mot EV3 med medföljande sladd.

4.  Välj “Run As” och sedan “LeJOS EV3 Program”. Om detta inte fungerar kan man välja “Run Configurations …”. Be din lärare eller kamrat om hjälp för rätt inställningar.

5.  När programmet förs över visas en bild på displayen som bilden nedan.\
    När överföringen är klar <u>försvinner bilden</u>, du skall nu <u>dra ut sladden</u> från EV3.\
    ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-8.png)

<table style="width:99%;">
<colgroup>
<col style="width: 99%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>import lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
<p>import lejos.hardware.port.MotorPort;</p>
<p>import lejos.robotics.RegulatedMotor;</p>
<p>import lejos.utility.Delay;</p>
<p>public class LeJosMotorTest {</p>
<p>public static void main(String[] args) {</p>
<p>/**</p>
<p>* Skapar motorerobjekt till hjulen.</p>
<p>* Kontrollera att portarna är rätt för din EV3!</p>
<p>*/</p>
<p>RegulatedMotor leftWeel = new EV3LargeRegulatedMotor(MotorPort.B);</p>
<p>RegulatedMotor rightWeel = new EV3LargeRegulatedMotor(MotorPort.C);</p>
<p>/** Kör framåt */</p>
<p>leftWeel.forward();</p>
<p>rightWeel.forward();</p>
<p>/** Pausar, så att roboten kör framåt i 4 sekunder */</p>
<p>Delay.msDelay(4000);</p>
<p>/** Stoppar båda motorerna */</p>
<p>leftWeel.stop();</p>
<p>rightWeel.stop();</p>
<p>/** Roterar höger hjul 360° */</p>
<p>rightWeel.rotate(360);</p>
<p>rightWeel.waitComplete(); // För att vi inte skall backa innan rotationen är klar.</p>
<p>/** Backar */</p>
<p>leftWeel.backward();</p>
<p>rightWeel.backward();</p>
<p>/** Pausar, så att roboten kör bakåt i 2 sekunder */</p>
<p>Delay.msDelay(2000);</p>
<p>/** Stoppar båda motorerna */</p>
<p>leftWeel.stop();</p>
<p>rightWeel.stop();</p>
<p>/** Programmet slutar */</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Prova även koden nedan

### **Räta ut roboten genom att bestämma rotationen på bägge hjulen (Motor)**

<table style="width:99%;">
<colgroup>
<col style="width: 99%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>import lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
<p>import lejos.hardware.port.MotorPort;</p>
<p>import lejos.robotics.RegulatedMotor;</p>
<p>import lejos.utility.Delay;</p>
<p>public class LeJosMotorTest {</p>
<p>public static void main(String[] args) {</p>
<p>/**</p>
<p>* Skapar motorerobjekt till hjulen.</p>
<p>* Kontrollera att portarna är rätt för din EV3!</p>
<p>*/</p>
<p>RegulatedMotor leftWeel = new EV3LargeRegulatedMotor(MotorPort.B);</p>
<p>RegulatedMotor rightWeel = new EV3LargeRegulatedMotor(MotorPort.C);</p>
<p>/** Nollställer räknaren för hjulen (grader) */</p>
<p>rightWeel.resetTachoCount();</p>
<p>leftWeel.resetTachoCount();</p>
<p>/** Kör framåt */</p>
<p>rightWeel.forward();</p>
<p>leftWeel.forward();</p>
<p>Delay.msDelay(2000);</p>
<p>leftWeel.stop();</p>
<p>rightWeel.stop();</p>
<p>/**</p>
<p>* Rätar ut eftersom vänster hjul stoppas före höger.</p>
<p>* getTachoCount() ger antal grader hjulen roterat.</p>
<p>* Negativt om vi backar.</p>
<p>*/</p>
<p>int diff = rightWeel.getTachoCount() - leftWeel.getTachoCount();</p>
<p>leftWeel.rotate(diff);</p>
<p>leftWeel.waitComplete();</p>
<p>/** Programmet slutar */</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 4. Sensorer![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-9.png)

Alla sensorer fungerar på liknande sätt. Följande steg beskriver en IR-sensor som bestämmer avstånd i centimeter till ett hinder.

1.  Skapa en array av typen *float* som kan lagra sensorns värde. Sensorer kan lagra mellan 1 och 3 värden i fältet. Mina exempel visar enbart när vi lagrar i fältets första position, d v s ett värde\
    float\[\] distanceSample = new float\[3\];

2.  Skapa ett sensor-objekt som ansluter till rätt sensor. Kontrollera vilken port sensorn är ansluten till.\
    EV3IRSensor distanceSensor = new EV3IRSensor(SensorPort.S1);

3.  Sensorer kan ha olika “mode” för mätningar. En sensor kan mäta olika saker. Här säger vi till att IR-sensorn skall mäta avstånd.\
    distanceSensor.getDistanceMode();

4.  Läs in ett sensorvärde i fältet\
    distanceSensor.fetchSample(distanceSample, 0);

5.  Här testar vi om sensorns värde är mindre än 20 cm.\
    **if(distanceSample\[0\] \< 20){\
    …\
    }\
    *Avståndet i centimeter lagras i arrayen distanceSample på position 0.***

### **Undvik hinder genom att bestämma avstånd**

Programmet kommer använda en while-loop som avslutas när man trycker på mittenknappen. En while-loop återupprepar koden som står i kodblocket.

När avståndet är mindre än 20 cm kommer roboten stanna, vrida ena motorn -720° och därefter kör den åter framåt.

<table style="width:99%;">
<colgroup>
<col style="width: 99%" />
</colgroup>
<tbody>
<tr>
<td><p>import lejos.hardware.Button;</p>
<p>import lejos.hardware.Key;</p>
<p>import lejos.hardware.Sound;</p>
<p>import lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
<p>import lejos.hardware.port.MotorPort;</p>
<p>import lejos.hardware.port.SensorPort;</p>
<p>import lejos.hardware.sensor.EV3IRSensor;</p>
<p>import lejos.robotics.RegulatedMotor;</p>
<p>public class SensorTest {</p>
<p>public static void main(String[] args) {</p>
<p>/** Här lagras mätvärden från sensoren */</p>
<p>float[] distanceSample = new float[3];</p>
<p>/** IR-sensorn, används för att bestämma avstånd till hinder. Enhet cm! */</p>
<p>EV3IRSensor distanceSensor = new EV3IRSensor(SensorPort.S1);</p>
<p>distanceSensor.getDistanceMode();</p>
<p>/**</p>
<p>* Skapar motorerobjekt till hjulen.</p>
<p>* Kontrollera att portarna är rätt för din EV3!</p>
<p>*/</p>
<p>RegulatedMotor leftWeel = new EV3LargeRegulatedMotor(MotorPort.B);</p>
<p>RegulatedMotor rightWeel = new EV3LargeRegulatedMotor(MotorPort.C);</p>
<p>/** Kör framåt */</p>
<p>rightWeel.forward();</p>
<p>leftWeel.forward();</p>
<p>/** För att avbryta körningen i while-loopen */</p>
<p>Key centerKey = BrickFinder.getLocal().getKey("Enter");</p>
<p>/**</p>
<p>* Loopen</p>
<p>* Upprepas hela tiden så att vi får in nya värden från sensorn.</p>
<p>* Avbryts då mittentangenten trycks ner.</p>
<p>*/</p>
<p>while(centerKey.isUp()){</p>
<p>/** Avläser avstånd till ev hinder */</p>
<p>distanceSensor.fetchSample(distanceSample, 0);</p>
<p>if(distanceSample[0] &lt; 20){</p>
<p>Button.LEDPattern(1); // Lite ljus, prova (1,2,3)</p>
<p>rightWeel.stop();</p>
<p>leftWeel.stop();</p>
<p>leftWeel.rotate(-720);</p>
<p>leftWeel.forward();</p>
<p>rightWeel.forward();</p>
<p>Button.LEDPattern(0); // Släck ljuset</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här kan många förbättringar göras!

### **Övriga sensorer**

Nästa exempel visar hur övriga sensorer fungerar, samt lite andra funktioner. Testa, kör och undersök.

<table style="width:99%;">
<colgroup>
<col style="width: 18%" />
<col style="width: 6%" />
<col style="width: 27%" />
<col style="width: 6%" />
<col style="width: 40%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>IR-sensor</strong></p>
<p>(Avstånd)<br />
<img src="../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-9.png" /></p></td>
<td><p>+</p></td>
<td><p><strong>Color-sensor</strong><br />
(Avläser reflekterat ljus)</p>
<p><img src="../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-10.png" /></p></td>
<td><p>+</p></td>
<td><p><strong>Touch-sensor</strong><br />
(Inget värde tas upp i koden nedan)</p>
<p><img src="../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-11.png" /></p></td>
</tr>
</tbody>
</table>

####

<table style="width:99%;">
<colgroup>
<col style="width: 99%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>import lejos.hardware.*;</p>
<p>import lejos.hardware.ev3.EV3;</p>
<p>import lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
<p>import lejos.hardware.port.*;</p>
<p>import lejos.hardware.sensor.*;</p>
<p>import lejos.hardware.Button;</p>
<p>import lejos.robotics.RegulatedMotor;</p>
<p>import lejos.utility.Delay;</p>
<p>public class LeJosTest {</p>
<p>public static void main(String[] args) {</p>
<p>/** Här lagras mätvärden från olika sensorer */</p>
<p>float[] colorSample = new float[3];</p>
<p>float[] distanceSample = new float[3];</p>
<p>float[] touchSample = new float[3];</p>
<p>/** Skapar ett EV3 objekt */</p>
<p>EV3 ev3 = (EV3) BrickFinder.getLocal();</p>
<p>/** För att avbryta körningen i while-loopen */</p>
<p>Key centerKey = BrickFinder.getLocal().getKey("Enter");</p>
<p>/** Läser in ljudfil */</p>
<p>//final File soundFile = new File("gab_sound.wav");</p>
<p>/** Motorerna till hjulen */</p>
<p>RegulatedMotor leftWeel = new EV3LargeRegulatedMotor(MotorPort.B);</p>
<p>RegulatedMotor rightWeel = new EV3LargeRegulatedMotor(MotorPort.C);</p>
<p>/** Färgsensorn, finns flera olika lägen. Valde Ambient då den är enkel med ett</p>
<p>sensorvärde */</p>
<p>EV3ColorSensor colorSensor = new EV3ColorSensor(SensorPort.S3);</p>
<p>colorSensor.getAmbientMode();</p>
<p>/** Ultraljudsensorn, används för att bestämma avstånd till hinder. Enhet meter! */</p>
<p>EV3UltrasonicSensor distanceSensor = new EV3UltrasonicSensor(SensorPort.S4);;</p>
<p>distanceSensor.getDistanceMode();</p>
<p>/** Krocksensorn, 0 eller 1 */</p>
<p>EV3TouchSensor touchSensor = new EV3TouchSensor(SensorPort.S1);</p>
<p>touchSensor.getTouchMode();</p>
<p>/** Läser in underlaget för att kunna jämföra med */</p>
<p>colorSensor.fetchSample(colorSample, 0);</p>
<p>float lastCol = colorSample[0];</p>
<p>/** Kör framåt */</p>
<p>leftWeel.forward();</p>
<p>rightWeel.forward();</p>
<p>/**</p>
<p>* Huvudlopp</p>
<p>* Pågår tills man trycker på mittentangenten</p>
<p>*/</p>
<p>while(centerKey.isUp()) {</p>
<p>/** Avläser avstånd till ev hinder */</p>
<p>distanceSensor.fetchSample(distanceSample, 0);</p>
<p>if(distanceSample[0] &lt; 0.2){</p>
<p>Sound.buzz();</p>
<p>Button.LEDPattern(1);</p>
<p>rightWeel.stop();</p>
<p>leftWeel.stop();</p>
<p>leftWeel.rotate(360);</p>
<p>leftWeel.forward();</p>
<p>rightWeel.forward();</p>
<p>Button.LEDPattern(0);</p>
<p>}</p>
<p>/** Kontrollerar att vi inte är utanför området, annan färg */</p>
<p>colorSensor.fetchSample(colorSample, 0);</p>
<p>/** Byter underlag */</p>
<p>if(Math.abs(lastCol - colorSample[0]) &gt;= 0.02){</p>
<p>Sound.buzz();</p>
<p>Button.LEDPattern(2);</p>
<p>rightWeel.stop();</p>
<p>leftWeel.stop();</p>
<p>leftWeel.backward();</p>
<p>rightWeel.backward();</p>
<p>Delay.msDelay(800);</p>
<p>leftWeel.flt();</p>
<p>rightWeel.flt();</p>
<p>leftWeel.forward();</p>
<p>rightWeel.forward();</p>
<p>Button.LEDPattern(0);</p>
<p>}</p>
<p>/** kontrollerar om krock */</p>
<p>touchSensor.fetchSample(touchSample, 0);</p>
<p>if(touchSample[0] == 1){</p>
<p>// Spelar upp ljudfilen</p>
<p>// Sound.playSample(soundFile, 100);</p>
<p>Sound.buzz();</p>
<p>rightWeel.stop();</p>
<p>leftWeel.stop();</p>
<p>rightWeel.rotate(360);</p>
<p>leftWeel.forward();</p>
<p>rightWeel.forward();</p>
<p>Button.LEDPattern(0);</p>
<p>}</p>
<p>}</p>
<p>colorSensor.close();</p>
<p>distanceSensor.close();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 5. Uppgifter

#### **Uppgift 1**

Roboten skall gå rakt fram till en vägg på väggen finns en markör. Under färden kommer ett hinder dyka upp (ca 40 cm brett). Då skall roboten väja för detta hinder för att sedan återgå till sin tänkta rutt.

![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-12.png)![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-9.png)

#### **Uppgift 2**

Framför väggen finns en svart linje. När ljussensorn (color sensor) känner av det svarta strecket skall roboten stanna.

Testa ljussensorn för olika underlag och se vad den ger för värde. Använd ambient-mode som exemplet i avsnitt 7.

|  |  |  |
|----|:---|----|
| ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-10.png) | \+ | ![](../.img/01-introduktion/lejos-med-lego-mindstorms-ev3-9.png) |

#### **Uppgift 3**

Prova göra en egen bana med olika hinder och svart tejp. Testa så att du själv klarar banan. Be sedan en kamrat försöka klara av banan.
