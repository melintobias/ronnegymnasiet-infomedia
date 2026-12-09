**Denna guide förutsätter att du har en Mac där Eclipse redan är installerad. Eftersom leJOS körs från SD-kortet så fungerar EV3 som vanligt när det plockas ut.**

## 1. Installera leJOS på EV3 (med Mac)

Om din EV3 redan har leJOS installerad hoppar du vidare till del 2.

1.  Införskaffa ett micro SD-kort på 2 - 32 GB. SDXC fungerar inte till EV3.

2.  Radera och formatera SD-kortet med en FAT32 partition. Använd Skivverktyget, MS-DOS (FAT)!

3.  Gå till [<u>http://sourceforge.net/projects/ev3.lejos.p/files/</u>](http://sourceforge.net/projects/ev3.lejos.p/files/)\
    och hämta följande fil\
    [<u>leJOS_EV3_0.9.0-beta.tar.gz</u>](http://sourceforge.net/projects/ev3.lejos.p/files/0.9.0-beta/leJOS_EV3_0.9.0-beta.tar.gz/download)\
    Alternativt väljer du den version som är mest aktuell.

4.  Packa upp filen på lämpligt ställe på din dator: Eclipse behöver sökvägen dit senare.

5.  Packa därefter upp lejosimage.zip\
    ![](../.img/01-introduktion/installera-lejos-pa-ev3-1.png)

6.  Kopiera alla filer i lejoimage (markerad på bilden ovan) till SD-kortets rot.

7.  Gå till [<u>http://www.oracle.com/technetwork/java/embedded/downloads/javase/javaseemeddedev3-1982511.html</u>](http://www.oracle.com/technetwork/java/embedded/downloads/javase/javaseemeddedev3-1982511.html)\
    och hämta följande fil eller senare version (man måste tyvärr registrera dig)\
    [<span class="mark"><u>ejre-7u60-b19-ejre-7u60-fcs-b19-linux-arm-sflt-headless-07_may_2014.tar.gz</u></span>](http://www.oracle.com/technetwork/java/embedded/downloads/javase/javaseemeddedev3-1982511.html)\
    Välj dock inte ejdk-8-...[^1]

8.  Kopiera filen du hämtade ejre-7u60-fcs-b19-linux-arm-sflt-headless-07_may_2014.gz\
    till SD-kortets rot.

9.  Sätt in SD-kortet i EV3 och starta. Efter ca 8 minuter är allt klart.

## 2. Parkoppla datorn med EV3

Vi gör detta för att kunna skicka över våra program trådlöst med blåtand till EV3.**\**

- Öppna BlueTooth-inställningar\
  ![](../.img/01-introduktion/installera-lejos-pa-ev3-2.png)

- Klicka på knappen “Parkoppla”.

- Högerklicka sedan och välj “Anslut till nätverk”.

## 3. Installera leJOS plug-In till Eclipse

1.  Öppna “Eclipse Marketplace”, som ligger under menyn “Help”.

2.  Skriv “lejos” i sökrutan och klicka på “Go”.\
    ![](../.img/01-introduktion/installera-lejos-pa-ev3-3.png)

3.  Välj “leJOS EV3 Plug-In” och installera.

4.  Öppna inställningar i Eclipse som ligger under menyn “Eclipse”.Välj alternativet leJOS i det vänstra fönstret.\
    ![](../.img/01-introduktion/installera-lejos-pa-ev3-4.png)

5.  Klicka på knappen “Browse” bredvid rutan för “EV3_HOME”. Sök därefter upp katalogen som du packade upp under punkt 4 i föregående beskrivning. Se bilden nedan och ovan. Markera check-rutorna och fyll i “10.0.1.1” som bilden ovan visar.\
    \
    ![](../.img/01-introduktion/installera-lejos-pa-ev3-5.png)

## 4. Kom igång med programmering av EV3

**Detta avsnitt är endast tänkt som en guide för att hantera motorer, sensorer med mera. För att komma igång med programmeringen, gå till [<u>Programmera Mindstorms med leJOS</u>](https://docs.google.com/document/d/1erB5PuZXfYeyYBXxIXI6ypXawuc6Yxpbuxdh8tcgihg/edit?usp=sharing).**

Programmet nedan beskriver hur olika sensorer och motorer kan hanteras, samt lite annat smått och gott. Tänk på att sensorer och motorer kan vara inkopplade på andra portar än vad som är i koden.

1.  Skapa ett nytt LeJOS projekt

2.  Skapa en ny klass, i mitt fall LeJosTest.java. Kopiera in koden nedan.

3.  Se till att koppla upp datorn mot EV3 med bluetooth.

4.  Välj “Run As” och sedan “LeJOS EV3 Program”. Om detta inte fungerar kan man välja “Run Configurations …”. Be din lärare eller kamrat om hjälp för rätt inställningar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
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
<p>float[] gyroSample = new float[3];</p>
<p>/** Skapar ett EV3 objekt */</p>
<p>EV3 ev3 = (EV3) BrickFinder.getLocal();</p>
<p>/** För att avbryta körningen i while-loopen */</p>
<p>Key key = ev3.getKey("Enter");</p>
<p>/** Läser in ljudfil */</p>
<p>//final File soundFile = new File("gab_sound.wav");</p>
<p>/** Motorerna till hjulen */</p>
<p>RegulatedMotor leftWeel = new EV3LargeRegulatedMotor(MotorPort.B);</p>
<p>RegulatedMotor rightWeel = new EV3LargeRegulatedMotor(MotorPort.C);</p>
<p>/** Färgsensorn, finns flera olika lägen. Valde Ambient då den är enkel med ett</p>
<p>sensorvärde */</p>
<p>EV3ColorSensor colorSensor = new EV3ColorSensor(SensorPort.S3);</p>
<p>colorSensor.setCurrentMode("Ambient");</p>
<p>/** Ultraljudsensorn, används för att bestämma avstånd till hinder. Enhet meter! */</p>
<p>EV3UltrasonicSensor distanceSensor = new EV3UltrasonicSensor(SensorPort.S4);</p>
<p>distanceSensor.setCurrentMode("Distance");</p>
<p>/** Krocksensorn, 0 eller 1 */</p>
<p>EV3TouchSensor touchSensor = new EV3TouchSensor(SensorPort.S1);</p>
<p>touchSensor.setCurrentMode("Touch"); // touchSensor.getTouchMode(); fungerar oxå!</p>
<p>/** Gyrot i grader */</p>
<p>EV3GyroSensor gyroSensor = new EV3GyroSensor(SensorPort.S2);</p>
<p>gyroSensor.getAngleMode();</p>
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
<p>while(key.isUp()) {</p>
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
<p>/** getTachoCount() är bra att använda för att avgöra hur långt roboten kommit */</p>
<p>//System.out.println(leftWeel.getTachoCount());</p>
<p>/** Gyrot */</p>
<p>gyroSensor.fetchSample(gyroSample, 0);</p>
<p>System.out.println(gyroSample[0]);</p>
<p>}</p>
<p>colorSensor.close();</p>
<p>distanceSensor.close();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**Uppgift**

Programmet kommer först skriva ut en texten “Hej EV3” på displayen, köra roboten samt avläsa avstånd till ett hinder med hjälp av ultraljudssensorn. När roboten är 0,2 m från ett hinder stannar den, backar snett bakåt, för att sedan köra rakt fram igen. Programmet avslutas genom att trycka på enter-knappen (knappen i mitten) på EV3’s panel.

Flödesschemat visar hur programmet är tänkt att fungera.

![](../.img/01-introduktion/installera-lejos-pa-ev3-1.png)

# Appendix

## Installera leJOS på EV3 med Java 8

1.  Införskaffa ett micro SD-kort på 2 - 32 GB. SDXC fungerar inte till EV3.

2.  Radera och formatera SD-kortet med en FAT32 partition. Använd Skivverktyget, MS-DOS (FAT)!

3.  Gå till [<u>http://sourceforge.net/projects/ev3.lejos.p/files/</u>](http://sourceforge.net/projects/ev3.lejos.p/files/)\
    och hämta följande fil\
    [<u>leJOS_EV3_0.9.0-beta.tar.gz</u>](http://sourceforge.net/projects/ev3.lejos.p/files/0.9.0-beta/leJOS_EV3_0.9.0-beta.tar.gz/download)\
    Alternativt väljer du den version som är mest aktuell.

4.  Packa upp filen på lämpligt ställe på din dator: Eclipse behöver sökvägen dit senare.

5.  Packa därefter upp lejosimage.zip\
    ![](../.img/01-introduktion/installera-lejos-pa-ev3-1.png)

6.  Kopiera alla filer i lejoimage (markerad på bilden ovan) till SD-kortets rot.

7.  Gå till [<u>http://www.oracle.com/technetwork/java/embedded/downloads/javase/javaseemeddedev3-1982511.html</u>](http://www.oracle.com/technetwork/java/embedded/downloads/javase/javaseemeddedev3-1982511.html)\
    och hämta följande fil eller senare version (man måste tyvärr registrera dig)\
    [<u>ejdk-8-fcs-b132-linux-arm-sflt-03_mar_2014.tar.gz</u>](http://www.oracle.com/technetwork/java/embedded/downloads/javase/javaseemeddedev3-1982511.html)

8.  Jag har sparat filen ovan i Dokument och har användarnamnet henrikbygren. Skriv i terminalen.\
    \>cd /Users/henrikbygren/Documents/\
    \>gunzip ejdk-8-fcs-b132-linux-arm-sflt-03_mar_2014.tar.gz\
    \>tar xvf ejdk-8-fcs-b132-linux-arm-sflt-03_mar_2014.tar\
    \>cd ejdk1.8.0/bin\
    \>export JAVA_HOME=/usr\
    \>./jrecreate.sh --dest ../../ejre-8u1-linux-arm-15_nov_2015 --profile compact2 --vm client\
    // HÄR KAN FELMEDDELANDEN VISAS, IGNORERA DESSA!\
    \>cd ../..\
    \>tar cvf ejre-8u1-linux-arm-15_nov_2015.tar ejre-8u1-linux-arm-15_nov_2015\
    \>gzip ejre-8u1-linux-arm-15_nov_2015.tar

9.  Nu har det skapats en fil (ligger i mitt fall i Dokument) som heter\
    ejre-8u1-linux-arm-15_nov_2015.tar.gz\
    Kopiera den till SD-kortets root.

10. Sätt in SD-kortet i EV3 och starta. Efter ca 8 minuter är allt klart.

[^1]: I nuläget är det lite bökigare att installera stödet för Java 8. Men det går, se [<u>http://gjf2a.blogspot.se/2015/05/setting-up-lejos-09-with-java-8.html</u>](http://gjf2a.blogspot.se/2015/05/setting-up-lejos-09-with-java-8.html) eller sista delen i denna guide.
