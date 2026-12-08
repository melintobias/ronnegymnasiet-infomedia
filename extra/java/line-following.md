**Line following är ett klassiskt robotproblem som ligger i tiden med tanke på all forskning kring autonoma fordon. Vi kommer försöka få vår robot att röra sig så mjukt som möjligt längst en svart linje.\**

Vad är PID?

Vi kommer reglera våra två motorer med en PID-regulator. Detta för att roboten skall följa linjen så mjukt som möjligt utan störande svängningar.

Vi kommer reglera motorerna efter ljussensorns värden. Desto större avvikelse desto mer vitt/svart ljus kommer detekteras av ljussensorn. Avvikelsen skall vi kompensera genom att öka eller minska motorernas hastighet. En dålig reglering kan leda till självsvängning av systemet. Ett exempel på detta kan vi se på filmen när ett [<u>JAS plan kraschar</u>](https://www.youtube.com/watch?v=k6yVU_yYtEc).

Vi kommer kompensera för 3 olika typer av avvikelser (PID).

- **Proportionell**\
  Den momentana avvikelsen (just nu)

- **Integrerande**\
  Den totala avvikelsen sedan start.

- **Deriverande**\
  Hastigeten på avvikelsen

Programmeringen av vår EV3

Vi börjar med att titta på de olika delarna och hur de fungerar. I slutet kommer en kodmall till projektet.

Vi kommer skapa en klass med namnet LineFollowigEV3.

Medlemmar

Vi kommer skapa två motorer en ljussensor och en sampleprovider (läser in data från ljussensorn) som medlemmar till klassen.

**Offset** kommer lagra idealvärdet för sensorn. D. v. s. när sensorn ligger rätt placerad på linjen. Det sker när underlaget reflekterar hälften vitt, hälften svart.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>private EV3ColorSensor lightSensor = new EV3ColorSensor(SensorPort.S1);</p>
<p>private SampleProvider light = lightSensor.getRedMode();</p>
<p>UnregulatedMotor motorLeft = new UnregulatedMotor(MotorPort.B);</p>
<p>UnregulatedMotor motorRight = new UnregulatedMotor(MotorPort.C);</p>
<p>private float offset;</p></td>
</tr>
</tbody>
</table>

Metoder

**LineFollowigEV3() - Konstruktor**

Först tänder vi ljuset på sensorn. Det reflekterade ljuset kommer detekteras av sensorn.

Medoden **calibrate()** ser till att kalibrera för svart repektive vitt underlag. Sist anropas metoden **drive()** som startar roboten.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>public LineFollowigEV3() {</p>
<p>lightSensor.setFloodlight(Color.RED); // Tänder lampan!</p>
<p>calibrate();</p>
<p>drive();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**calibrate()**

Läser in underlagets reflekterade värden när sensorn är placerad över svart och sedan vitt underlag. Offset , idealvärdet, beräknas som medelvärdet av vitt och svart.

Använder metoderna getAvgLightValue() och waitForUser().

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>private void calibrate(){</p>
<p>waitForUser("Calibrate WHITE!");</p>
<p>float white = getAvgLightValue();</p>
<p>LCD.drawString("White: " + white, 0, 2);</p>
<p>waitForUser("Calibrate BLACK!");</p>
<p>float black = getAvgLightValue();</p>
<p>LCD.drawString("Black: " + black, 0, 3);</p>
<p>offset = (white + black) / 2; // Används för att beräkna felet.Idealvärdet!</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**getAvgLightValue()**\
Läser in ett antal värden (5) från ljussensorn. Beräknar sedan medelvärdet och returnerar det. Detta för att minska påverkan av eventuella felavläsningar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>public float getAvgLightValue() {</p>
<p>float[] sample = new float[1];</p>
<p>final int NUMBER_OF_SAMPLES = 5;</p>
<p>float sum = 0.0f;</p>
<p>for (int i = 0; i &lt; NUMBER_OF_SAMPLES; i++) {</p>
<p>light.fetchSample(sample, 0);</p>
<p>sum += sample[0];</p>
<p>}</p>
<p>float avg = sum / (float)NUMBER_OF_SAMPLES;</p>
<p>return avg;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**waitForUser(String message)**\
Matt emot en texträng som skrivs ut och väntar därefter på att användaren trycker på esc-knappen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>private synchronized void waitForUser(String message){</p>
<p>if (message != null) {</p>
<p>LCD.clear(1);</p>
<p>LCD.drawString(message, 0, 1);</p>
<p>}</p>
<p>Sound.twoBeeps();</p>
<p>Button.ENTER.waitForPressAndRelease();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**drive()**\
Denna metod kör igång roboten.

Först deklareras och initieras ett antal variabler.

<table style="width:96%;">
<colgroup>
<col style="width: 20%" />
<col style="width: 75%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>Varialbelnamn</strong></p></td>
<td><p><strong>Lagrar</strong></p></td>
</tr>
<tr>
<td><p>kp, ki, kp</p></td>
<td><p>Faktor som anger hur mycket de olika delarna i pid skall påverka.</p>
<p>OBS! Dessa variabler skall trimams in.</p></td>
</tr>
<tr>
<td><p>motorPower</p></td>
<td><p>Motorns grundhastighet (0 - 100)</p></td>
</tr>
<tr>
<td><p>error</p></td>
<td><p>Senaste avvikelsen från idealvärdet.</p></td>
</tr>
<tr>
<td><p>integral</p></td>
<td><p>Summan av alla avvikelser. integral += error;</p></td>
</tr>
<tr>
<td><p>derivate</p></td>
<td><p>Skillnad mellan nuvarande fel och föregående fel.</p></td>
</tr>
<tr>
<td><p>lastError</p></td>
<td><p>Föregående fel.</p></td>
</tr>
</tbody>
</table>

Därefter startar loopen som avbryts då man trycker på esc-knappen. Jag kommenterar inte koden i övrigt då den är tydlig.

Tänk på att kp, ki och kd skall trimmas in! Läs mer om detta i nästa avsnitt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>private void drive(){</p>
<p>// Trimma dessa värden!<br />
float kp = 1f;<br />
float ki = 0f;<br />
float kd = 0f;</p>
<p>float motorPower = 25.0f;</p>
<p>float error = 0;<br />
float integral = 0;<br />
float derivate = 0;</p>
<p>float lastError = 0;</p>
<p>waitForUser("START/STOP ESC");</p>
<p>while (!Button.ESCAPE.isDown()) {</p>
<p>float lightValue = getAvgLightValue();</p>
<p>error = 100f*(offset- lightValue);<br />
integral += error;<br />
derivate = error - lastError;</p>
<p>float correction = kp*error + ki*integral + kd*derivate;</p>
<p>motorLeft.setPower((int)(motorPower + correction));<br />
motorLeft.forward();</p>
<p>motorRight.setPower((int)(motorPower - correction));<br />
motorRight.forward();</p>
<p>lastError = error;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**Main()**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public static void main(String[] args) {</strong></p>
<p><strong>new LineFollowigEV3();</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

**Bestäm värden för kp, kd och kp**

1.  <span class="mark">Sätt alla värden till 0.</span>

2.  <span class="mark">Öka kp tills roboten börjar svänga när den kör rakt fram.</span>

3.  <span class="mark">Öka kd tills svängningarna upphör.</span>

4.  <span class="mark">Repetera steg 2 och 3 tills en ökning av kd inte häver svängningarn.</span>

5.  <span class="mark">Sätt kp och kd till de sista stabila värdena</span>

6.  <span class="mark">Öka ki tills roboten kör helt utan svängningar.</span>

**Programmet i sin helhet**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>import lejos.hardware.Button;</p>
<p>import lejos.hardware.Sound;</p>
<p>import lejos.hardware.lcd.LCD;</p>
<p>import lejos.hardware.motor.UnregulatedMotor;</p>
<p>import lejos.hardware.port.MotorPort;</p>
<p>import lejos.hardware.port.SensorPort;</p>
<p>import lejos.hardware.sensor.EV3ColorSensor;</p>
<p>import lejos.robotics.Color;</p>
<p>import lejos.robotics.SampleProvider;</p>
<p>/**</p>
<p>* Line Following med PID</p>
<p>* Fakta och kod från:</p>
<p>* http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html</p>
<p>* http://legomindstormsnxtprograms.blogspot.se/2012/11/line-follower.html</p>
<p>*</p>
<p>* @author Henrik Bygren</p>
<p>*</p>
<p>*/</p>
<p>public class LineFollowigEV3 {</p>
<p>private EV3ColorSensor lightSensor = new EV3ColorSensor(SensorPort.S1);</p>
<p>private SampleProvider light = lightSensor.getRedMode();</p>
<p>UnregulatedMotor motorLeft = new UnregulatedMotor(MotorPort.B);</p>
<p>UnregulatedMotor motorRight = new UnregulatedMotor(MotorPort.C);</p>
<p>private float offset;</p>
<p>public LineFollowigEV3() {</p>
<p>lightSensor.setFloodlight(Color.RED); // Tänder lampan!</p>
<p>calibrate();</p>
<p>drive();</p>
<p>}</p>
<p>/**</p>
<p>* Beräknar medelvärdet av reflekterat ljus från sensorn</p>
<p>*</p>
<p>* @return reflekterat ljus mellan 0 och 1</p>
<p>*/</p>
<p>public float getAvgLightValue() {</p>
<p>float[] sample = new float[1];</p>
<p>final int NUMBER_OF_SAMPLES = 5;</p>
<p>float sum = 0.0f;</p>
<p>for (int i = 0; i &lt; NUMBER_OF_SAMPLES; i++) {</p>
<p>light.fetchSample(sample, 0);</p>
<p>sum += sample[0];</p>
<p>}</p>
<p>float avg = sum / (float)NUMBER_OF_SAMPLES;</p>
<p>return avg;</p>
<p>}</p>
<p>/**</p>
<p>* Kalibrera! Läser in värdet för det vita och svarta underlaget.</p>
<p>*/</p>
<p>private void calibrate(){</p>
<p>waitForUser("Calibrate WHITE!");</p>
<p>float white = getAvgLightValue();</p>
<p>LCD.drawString("White: " + white, 0, 2);</p>
<p>waitForUser("Calibrate BLACK!");</p>
<p>float black = getAvgLightValue();</p>
<p>LCD.drawString("Black: " + black, 0, 3);</p>
<p>offset = (white + black) / 2; // Används för att beräkna felet.Idealvärdet!</p>
<p>}</p>
<p>/**</p>
<p>* Skapar meddelande och väntar på att escape trycks in.</p>
<p>*</p>
<p>* @param message Meddelandet som skall visas</p>
<p>*/</p>
<p>private synchronized void waitForUser(String message){</p>
<p>if (message != null) {</p>
<p>LCD.clear(1);</p>
<p>LCD.drawString(message, 0, 1);</p>
<p>}</p>
<p>Sound.twoBeeps();</p>
<p>Button.ENTER.waitForPressAndRelease();</p>
<p>}</p>
<p>/**</p>
<p>* Loopen!</p>
<p>* Roboten startar och kör längst svart linje.</p>
<p>* Avslutas då Escape trycks ner.</p>
<p>*/</p>
<p>private void drive(){</p>
<p>// Trimma dessa värden om så behövs 2.2, 0.07, 5</p>
<p>float kp = 1f;</p>
<p>float ki = 0f;</p>
<p>float kd = 0f;</p>
<p>float motorPower = 25.0f;</p>
<p>float error = 0;</p>
<p>float integral = 0;</p>
<p>float derivate = 0;</p>
<p>float lastError = 0;</p>
<p>waitForUser("START/STOP ESC");</p>
<p>while (!Button.ESCAPE.isDown()) {</p>
<p>float lightValue = getAvgLightValue();</p>
<p>error = 100f*(offset- lightValue);</p>
<p>integral += error;</p>
<p>derivate = error - lastError;</p>
<p>float correction = kp*error + ki*integral + kd*derivate;</p>
<p>motorLeft.setPower((int)(motorPower + correction));</p>
<p>motorLeft.forward();</p>
<p>motorRight.setPower((int)(motorPower - correction));</p>
<p>motorRight.forward();</p>
<p>lastError = error;</p>
<p>}</p>
<p>}</p>
<p>public static void main(String[] args) {</p>
<p>new LineFollowigEV3();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Länkar jag använt mig av

[<u>http://thetechnicgear.com/2014/03/howto-create-line-following-robot-using-mindstorms/</u>](http://thetechnicgear.com/2014/03/howto-create-line-following-robot-using-mindstorms/)

[<u>http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html</u>](http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html)
