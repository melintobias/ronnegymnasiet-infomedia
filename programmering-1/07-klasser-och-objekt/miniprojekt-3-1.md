---
titel: Miniprojekt 3.1
kurs: programmering-1
moment: 07-klasser-och-objekt
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, lejos, ev3, robotprogrammering, pid, linjeföljning]
---

# Miniprojekt 3.1

_Programmering 1 · Moment 7 · Klasser och objekt · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**Linjeföljning (line following) är ett klassiskt robotproblem och aktuellt med tanke på all forskning om självkörande fordon. Målet är att roboten ska följa en svart linje så mjukt som möjligt.**

Projektet kräver en LEGO Mindstorms EV3 med leJOS och en färgsensor. Se [leJOS med LEGO Mindstorms EV3](../01-introduktion/lejos-med-lego-mindstorms-ev3.md). Projektet har en koppling till derivator och integraler i Matematik 3.

## Vad är PID?

Robotens två motorer styrs av en så kallad PID-regulator, så att roboten följer linjen mjukt utan störande svängningar.

PID-regulatorn får värden från färgsensorn. Ju längre från linjens kant sensorn är, desto mer vitt eller svart ser den. Avvikelsen kompenseras genom att den ena motorn får mer kraft och den andra mindre. En dålig reglering kan få systemet att självsvänga, alltså svänga fram och tillbaka allt kraftigare. Ett exempel är när ett 🎞️ [JAS 39 Gripen kraschade 1989](https://www.youtube.com/watch?v=k6yVU_yYtEc).[^pio]

En PID-regulator kompenserar för tre sorters avvikelse:

- **Proportionell (P):** avvikelsen just nu.
- **Integrerande (I):** summan av alla avvikelser sedan start.
- **Deriverande (D):** hur snabbt avvikelsen ändras.

## Programmera EV3:an

Först går vi igenom programmets delar och hur de fungerar. Hela programmet finns i 💻 [`LineFollowingEV3.java`](kod/line-following/LineFollowingEV3.java).[^lejos]

Skapa en klass med namnet `LineFollowingEV3`.

### Instansvariabler

Klassen har två motorer, en färgsensor och en `SampleProvider`, som läser mätvärden från sensorn.

`offset` ska lagra sensorns idealvärde, alltså värdet när sensorn står precis på linjens kant och ser hälften vitt och hälften svart.

```java
private final EV3ColorSensor lightSensor = new EV3ColorSensor(SensorPort.S1);
private final SampleProvider light = lightSensor.getRedMode();
private final UnregulatedMotor motorLeft = new UnregulatedMotor(MotorPort.B);
private final UnregulatedMotor motorRight = new UnregulatedMotor(MotorPort.C);
private float offset;
```

Regulatorns konstanter och motorernas grundeffekt är också instansvariabler:

| Variabel | Lagrar |
| --- | --- |
| `kp`, `ki`, `kd` | Hur mycket P-, I- och D-delen ska påverka. Värdena måste trimmas in. |
| `motorPower` | Motorernas grundeffekt i procent (0–100). |

```java
private final float kp = 1f;
private final float ki = 0f;
private final float kd = 0f;
private final float motorPower = 25f;
```

### Metoder

**run()**

Först tänds sensorns röda lampa. Sensorn mäter sedan hur mycket av ljuset som reflekteras. Metoden `calibrate()` mäter svart och vitt underlag, och sedan startar `drive()` roboten. När roboten har stannat frigör `close()` motorerna och sensorn. Blocket `finally` gör att `close()` körs även om programmet avbryts av ett fel.[^konstruktor]

```java
public void run() {
    lightSensor.setFloodlight(Color.RED); // Tänder lampan
    try {
        calibrate();
        drive();
    } finally {
        close();
    }
}
```

**calibrate()**

Mäter underlagets reflektion när sensorn står över vitt och sedan över svart underlag. Idealvärdet `offset` beräknas som medelvärdet av vitt och svart. Metoden använder `getAvgLightValue()` och `waitForUser()`.

```java
private void calibrate() {
    waitForUser("Calibrate WHITE!");
    float white = getAvgLightValue();
    LCD.drawString("White: " + white, 0, 2);

    waitForUser("Calibrate BLACK!");
    float black = getAvgLightValue();
    LCD.drawString("Black: " + black, 0, 3);

    offset = (white + black) / 2; // Idealvärdet, används för att beräkna felet
}
```

**getAvgLightValue()**

Läser fem värden från sensorn och returnerar medelvärdet. Det minskar påverkan av enstaka felavläsningar. Antalet mätningar lagras i konstanten `NUMBER_OF_SAMPLES`.

```java
private float getAvgLightValue() {
    float[] sample = new float[light.sampleSize()];
    float sum = 0f;
    for (int i = 0; i < NUMBER_OF_SAMPLES; i++) {
        light.fetchSample(sample, 0);
        sum += sample[0];
    }
    return sum / NUMBER_OF_SAMPLES;
}
```

**waitForUser(String message)**

Skriver ut meddelandet på skärmen, piper och väntar tills användaren trycker på Enter-knappen.

```java
private void waitForUser(String message) {
    if (message != null) {
        LCD.clear(1);
        LCD.drawString(message, 0, 1);
    }
    Sound.twoBeeps();
    Button.ENTER.waitForPressAndRelease();
}
```

**drive()**

Metoden kör roboten. Den använder följande variabler:

| Variabel | Lagrar |
| --- | --- |
| `error` | Den senaste avvikelsen från idealvärdet. |
| `integral` | Summan av alla avvikelser, `integral += error`. |
| `derivative` | Skillnaden mellan den senaste och den föregående avvikelsen. |
| `lastError` | Den föregående avvikelsen. |

Slingan körs tills du håller in Escape-knappen. I varje varv beräknas en korrigering. Den läggs till den vänstra motorns effekt och dras från den högra, så att roboten svänger tillbaka mot linjen.

Tänk på att `kp`, `ki` och `kd` måste trimmas in. Hur det går till står i nästa avsnitt.

```java
private void drive() {
    float integral = 0;
    float lastError = 0;

    waitForUser("START/STOP ESC");

    while (!Button.ESCAPE.isDown()) {
        float error = 100f * (offset - getAvgLightValue());
        integral += error;
        float derivative = error - lastError;

        float correction = kp * error + ki * integral + kd * derivative;

        setPower(motorLeft, motorPower + correction);
        setPower(motorRight, motorPower - correction);

        lastError = error;
    }
}
```

**setPower()**

Korrigeringen kan ge en effekt som är större än 100 eller negativ. Metoden begränsar effekten till intervallet −100 till 100 och låter motorn backa när effekten är negativ.[^effekt]

```java
private static void setPower(UnregulatedMotor motor, float power) {
    int limited = (int) Math.max(-100, Math.min(100, power));
    motor.setPower(Math.abs(limited));
    if (limited >= 0) {
        motor.forward();
    } else {
        motor.backward();
    }
}
```

**close() och main()**

`close()` stoppar motorerna och frigör portarna, så att nästa program kan använda dem. `main()` skapar ett objekt av klassen och anropar `run()`.

```java
private void close() {
    motorLeft.stop();
    motorRight.stop();
    motorLeft.close();
    motorRight.close();
    lightSensor.close();
}

public static void main(String[] args) {
    new LineFollowingEV3().run();
}
```

## Trimma kp, ki och kd

1. Sätt alla värden till 0.
2. Öka `kp` tills roboten börjar svänga fram och tillbaka när den kör rakt fram.
3. Öka `kd` tills svängningarna upphör.
4. Upprepa steg 2 och 3 tills en ökning av `kd` inte längre stoppar svängningarna.
5. Sätt `kp` och `kd` till de senaste stabila värdena.
6. Öka `ki` tills roboten kör helt utan svängningar.

Originalets kommentar föreslår att börja kring `kp = 2.2`, `ki = 0.07` och `kd = 5`, men värdena beror på robot, sensor och underlag.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [line-following](kod/line-following/) innehåller hela programmet och instruktioner för att köra det.

### Externa resurser

- 🌐 [A PID Controller For Lego Mindstorms Robots](http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html): J. Slukas förklaring av PID-reglering för LEGO-robotar, som programmet bygger på.
- 🌐 [How to create a line following robot using Mindstorms](http://thetechnicgear.com/2014/03/howto-create-line-following-robot-using-mindstorms/): en guide till linjeföljning med LEGO Mindstorms.

[^konstruktor]: Originalet gjorde detta i konstruktorn. Det fungerar, men en konstruktor bör bara göra objektet klart att använda. Se [Klasser och objekt](klasser-och-objekt.md#varför-kan-ett-program-startas-från-en-klass).

[^effekt]: `setPower` tar en effekt mellan 0 och 100 procent, och riktningen styrs med `forward()` och `backward()`. Se 📖 [API-dokumentationen för BasicMotor i leJOS](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/motor/BasicMotor.html). Originalet skickade korrigerade värden utan begränsning, och då kunde de hamna utanför intervallet.

[^lejos]: Programmet kräver leJOS-biblioteket och kan bara köras på en EV3. Det har kompilerats mot leJOS EV3 0.9.1-beta men inte provkörts på en EV3 i samband med revisionen. I originalet stod hela programmet sist i dokumentet. Klassen hette `LineFollowigEV3`, och programmet stannade inte motorerna när slingan avbröts.

[^pio]: Kraschen 1989 orsakades av pilotinducerade svängningar: styrsystemet och pilotens korrigeringar förstärkte varandra i stället för att dämpa rörelsen. 🌐 [Saab JAS 39 Gripen på Wikipedia](https://sv.wikipedia.org/wiki/Saab_39_Gripen).
