<!-- cspell:ignore Weel ultraljudsensorn sensoren -->
<!-- Stavfelen ovan kommer från originalet och rättas i bearbetningen. -->

# 1 Robotik vad är det![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-1.png)

Ordet robotik (robotics) myntades första gången i en av science fiction-författaren Isaac Asimov böcker år 1941.

Robotik handlar, inte helt oväntat, om robotar och omfattar flera ingenjörsdiscipliner som maskinteknik, datavetenskap, ellära och elektronik.

För att få en fungerande robot krävs:

- Att man konstruerar en mekanisk maskin.

- Roboten bör ha olika elektriska motorer som kan styra olika delar på roboten som hjul, armar och gripklor.

- Sensorer som kan läsa av omgivningen och leverera digital data.

- Ett program som kan läsa av sensorerna och utifrån dess data styra motorerna på lämpligt sätt.

- En dator som kan köra programmen på roboten,

I dag är robotik ett “hett” ämne. Detta beror på att robotar tar över allt mer mekaniska sysslor från oss människor. Nästan alla biltillverkare lägger stora resurser på forskning och utveckling av autonoma (självgående) bilar.

Den bit vi kommer titta på är själva programmerandet av robotar. Mycket av programmering av robotar handlar om att ta emot och bearbeta data från olika sensorer.

# 2 Med vad och hur kommer vi arbeta med robotik![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-2.png)

- **Lego Mindstorms**\
  Detta är en legobyggsats utvecklad av Lego med dator, motorer, sensorer m.m som krävs för att bygga allt från enkla till avancerade robotar.

- **LeJOS**\
  LeJOS är ett operativsystem som utvecklats av universitet/högskolor till Lego Mindstorms för att göra det möjligt att programmera i andra språk än Legos egna.

- **LeJOS plugin och Eclipse**\
  Vi kommer använda programmeringsspråket Java för att programmera våra robotar. Som verktyg för programmeringen kommer vi använda Eclipse med ett tillägg för leJOS.

# 3 Bygg en robot

För att enkelt komma igång med robotik, rekommenderas att bygga en robot efter beskrivningen nedan. Det går då lättare att följa arbetsgången kring hur man programmerar för att läsa av sensorer och styra motorer. Därefter är det enklare att bygga egna robotar för att klara egna ställda krav på funktion och design.

## 3.1 Bygg en modifierad TRACKER3R

1.  Hämta byggbeskrivningen på [<u>http://www.lego.com/sv-se/mindstorms/build-a-robot/track3r\
    </u>](http://www.lego.com/sv-se/mindstorms/build-a-robot/track3r)Eller häftet som medföljer

2.  Bygg fram tom sidan 20, eller i häftet sid 8-23

3.  Bygg ihop IR-sensor sid 32 -34 (häftet sid 37-39), fäst på motsatt sida (se bild nedan).

4.  Fäst ljussensorn bredvid IR-sensorn.

5.  Koppla in sladdar.\
    Motorerna i ingång A-D.\
    Sensorerna, IR och Ljussensor i ingång 1-4.![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-3.png)\
    OBS! Det är viktigt att veta vilka ingångar som används när du programmerar

# 4 Installation av programvara

## 4.1 Hämta LeJOS

1.  Gå till [<u>http://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/</u>](http://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/)\
    och hämta följande fil\
    [<u>leJOS_EV3_0.9.1-beta.tar.gz\
    </u>](http://sourceforge.net/projects/ev3.lejos.p/files/0.9.1-beta/leJOS_EV3_0.9.1-beta.tar.gz/download)Alternativt väljer du den version som är mest aktuell.

2.  Packa upp filen på lämpligt ställe på din dator: Eclipse behöver sökvägen dit senare.

## 4.2 Förbered Eclipse för leJOS![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-4.png)

***Punkterna 1-4 beskrivs även i filmen [<u>https://youtu.be/Em6k-41A1Eg</u>](https://youtu.be/Em6k-41A1Eg).\
Tänk på att filmen inte visar punkterna 5-7.***

1.  Starta Eclipse och stäng välkomstskärmen.

2.  Välj från menyn ***Help/Install New Software…\***
    ![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-5.png)***\***
    Klistra in [<u>http://lejos.sourceforge.net/tools/eclipse/plugin/ev3</u>](http://lejos.sourceforge.net/tools/eclipse/plugin/ev3) i rutan ***Work with*** som\
    bilden visar och klicka på knappen ***Add…***

3.  Marker i samma fönster leJOS EV3 Support.

4.  Klicka på ***Next \>*** och godkänn allt som kommer i din väg tills installationen är klar. Eclipse kommer nu att behöva startas om.

5.  Öppna inställningar (Preferences) i Eclipse som ligger under menyn “Windows”.Välj alternativet ***leJOS EV3*** i det vänstra fönstret.

6.  Klicka på knappen ***Browse...*** bredvid rutan för ***EV3_HOME***. Sök därefter upp ***katalogen*** som du packade upp under punkt 2 i avsnitt **4.1**. Se bilderna nedan.\
    ![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-6.png)![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-7.png)

7.  Markera check-rutorna och fyll i “10.0.1.1” som bilden ovan visar.

# 5 Då kör vi …

I detta avsnitt kommer vi testa att programmera roboten. Syftet är att ni skall lära er hur man styr motorer och avläser sensorer.

|  |
|----|
| *I detta avsnitt är det viktigt att veta vilka portar motorerna och sensorerna är kopplade till. Du kan behöva ändra i koden om du använt andra portar än jag gjorde.*![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-8.png) |

## 5.1 Koppla ihop datorn med EV3

EV3 är robotens dator som vi nu skall koppla upp oss mot och överföra några program som roboten kan köra.

I stället för bluetooth kommer vi använda den medföljande sladden. Koppla in ena änden i EV3´s PC-ingång och andra änden till datorns USB-ingång.

1.  Skapa ett nytt LeJOS projekt. Välj “File/New/project...”. Leta reda på “leJOS EV3” katalogen och välj “leJOS EV3 Project”. Välj lämpligt namn på ditt projekt.'

2.  Se till att JavaSE-1.8 är valt.![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-9.png)

3.  Skapa en ny klass, i mitt fall LeJosMotorTest.java. Kopiera in koden nedan.\
    Kontrollera att motorerna är kopplade till rätt ingång i EV3. Lättas är att ändra i koden!

4.  Se till att koppla upp datorn mot EV3 med medföljande sladd.

5.  Välj “Run As” och sedan “LeJOS EV3 Program”. Om detta inte fungerar kan man välja “Run Configurations …”. Be din lärare eller kamrat om hjälp för rätt inställningar.

6.  När programmet förs över visas en bild på displayen som bilden nedan.\
    När överföringen är klar <u>försvinner bilden</u>, du skall nu <u>dra ut sladden</u> från EV3.\
    ![](../.img/11-robotics-med-lego-mindstorms/robotics-med-lego-mindstorms-10.png)

**LeJosMotorTest.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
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

## 5.2 Räta ut roboten

När man stoppar roboten kommer motorerna inte stanna samtidigt då dessa inte är synkroniserade (vilket skall gå). Detta innebär att roboten kommer stanna med en liten vinkel. I stället kan man kompensera så att det hjul som stannar först efteråt roterar lika mycket som det 2:a hjulet gått längre.

*I detta exempel utgår vi från samma program som tidigare.*

**LeJosMotorTest.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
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

## 5.3 Mer styrning av motorer

I detta exempel skall roboten köra rakt fram en bestämd sträcka (grader) för att sedan byta riktning. Därefter skall roboten köra framåt en bestämd sträcka innan den stannar och programmet avslutas.

**RobotOneTest.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
<p>import lejos.hardware.port.MotorPort;</p>
<p>import lejos.robotics.RegulatedMotor;</p>
<p>public class RobotOneTest {</p>
<p>public static void main(String[] args) {</p>
<p>/**</p>
<p>* Skapar motorerobjekt till hjulen.</p>
<p>* Kontrollera att portarna är rätt för din EV3!</p>
<p>*/</p>
<p>RegulatedMotor leftWeel = new EV3LargeRegulatedMotor(MotorPort.B);</p>
<p>RegulatedMotor rightWeel = new EV3LargeRegulatedMotor(MotorPort.C);</p>
<p>/**</p>
<p>* Ger roboten lite mer speed, när den körs!</p>
<p>* Skriv innan motorerna skall startas.</p>
<p>*/</p>
<p>rightWeel.setSpeed(700);</p>
<p>leftWeel.setSpeed(700);</p>
<p>/**</p>
<p>* Första rotate anges true efter vinkel. Om inte detta anges kommer</p>
<p>* högra motorn rotera sina 3600° och förs därefter kommer vänster</p>
<p>* motor att rotera.</p>
<p>* Testa utan true!!</p>
<p>*/</p>
<p>rightWeel.rotate(3600, true);</p>
<p>leftWeel.rotate(3600);</p>
<p>/** Byter riktning */</p>
<p>rightWeel.rotate(-820);</p>
<p>/** Åter framåt */</p>
<p>rightWeel.rotate(1500,true);</p>
<p>leftWeel.rotate(1500);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 5.4 Sensorer

Alla sensorer fungerar på liknade sätt. Följande steg beskriver en IR-sensor som bestämmer avstånd i centimeter till ett hinder.

1.  Skapa ett fält som kan lagra sensorns värde. Sensorer kan lagra mellan 1 och 3 värden i fältet. Mina exempel visar enbart när vi lagrar i fältets första position, d v s ett värde\
    **float\[\] distanceSample = new float\[3\];**

2.  Skapa ett sensorobjekt som ansluter till rätt sensor. Kontrollera vilken port sensorn är ansluten till.\
    **EV3IRSensor distanceSensor = new EV3IRSensor(SensorPort.S1);**

3.  Sensorer kan ha olika “mode” för mätningar. En sensor kan mäta olika saker. Här säger vi till att ultraljudsensorn skall mäta avstånd.\
    **distanceSensor.getDistanceMode();**

4.  Läs in ett sensorvärde i fältet\
    distanceSensor.fetchSample(distanceSample, 0);

5.  Här testar vi om sensorns värde är mindre än 20 cm.\
    **if(distanceSample\[0\] \< 20){\
    …\
    }**

### 5.4.1 Undvik hinder genom att bestämma avstånd

Programmet kommer använda en while-loop som avslutas när man trycker på mittenknappen. En while-loop återupprepar koden som står i kodblocket.

När avståndet är mindre än 20 cm kommer roboten stanna, vrida ena motorn -720° och därefter kör den åter framåt.

**SensorTes.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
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
<p>import lejos.hardware.BrickFinder;</p>
<p>public class SensorTest{</p>
<p>public static void main(String[] args) {</p>
<p>/** Här lagras mätvärden från sensoren */</p>
<p>float[] distanceSample = new float[3];</p>
<p>/** IR-sensorn, används för att bestämma avstånd till hinder. Enhet cm!<br />
*/</p>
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

### 5.4.2 Övriga sensorer

Nästa exempel visar hur övriga sensorer fungerar, samt lite andra funktioner. Programmet är mer tänkt som ett uppslag hur olika sensorer kan användas. Tänk på att du måste koppla in de sensorer som skall testas.

OBS! Det finns endast en gyro.sensor, så skippa den nedan.

**LeJosTest.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import lejos.hardware.*;</p>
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
<p>/** Färgsensorn, finns flera olika lägen. Valde Ambient då den är enkel med ett sensorvärde */</p>
<p>EV3ColorSensor colorSensor = new EV3ColorSensor(SensorPort.S3);</p>
<p>colorSensor.getAmbientMode();</p>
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

# Länkar Problem

[<u>https://www.ev3dev.org/docs/tutorials/connecting-to-the-internet-via-usb/?os=Windows&os-version=10</u>](https://www.ev3dev.org/docs/tutorials/connecting-to-the-internet-via-usb/?os=Windows&os-version=10)
