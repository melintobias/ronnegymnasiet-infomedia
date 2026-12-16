<!-- cspell:ignore ingenjörsdisipliner -->
<!-- Stavfelet ovan kommer från originalet och rättas i bearbetningen. -->

# Teoriuppgifter

1.  Robotik handlar inte enbart om programmering. Vilka fler ingenjörsdisipliner ingår?

2.  Vilka är de viktigaste delarna som måste finnas för att få en fungerande robot.

3.  Ge exempel på vardagsmaskiner som faller in under robotik.

4.  Varför är efterfrågan på personer som har kunskaper i robotik stor.

# Praktiska uppgifter

### Uppgift 1

Fullfölj exemplen i teorin. Visa upp och förklara hur koden fungerar i exempel **5.4.1**.

### Uppgift 2

Roboten skall gå rakt fram till en vägg på väggen finns en markör. Under färden kommer ett hinder dyka upp (ca 40 cm brett). Då skall roboten väja för detta hinder för att sedan återgå till sin tänkta rutt.

![](../.img/11-robotik-med-lego-mindstorms/uppgifter-1.png)

### Uppgift 3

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

### ↗Uppgift 4

Gör Line “Following medPID”: [<u>https://docs.google.com/document/d/1y2jvwXx-wpjCrOMlYjsh1cwLjJu4Iwi3Q0yObKq-vDs/edit?usp=sharing</u>](https://docs.google.com/document/d/1y2jvwXx-wpjCrOMlYjsh1cwLjJu4Iwi3Q0yObKq-vDs/edit?usp=sharing)

Visa upp och förklara PID.
