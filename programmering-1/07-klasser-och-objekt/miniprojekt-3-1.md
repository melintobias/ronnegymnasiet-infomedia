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

PID-regulatorn får värden från färgsensorn. Ju längre från linjens kant sensorn är, desto mer vitt eller svart ser den. Avvikelsen kompenseras genom att den ena motorn får mer kraft och den andra mindre. En dålig reglering kan få systemet att självsvänga, alltså svänga fram och tillbaka allt kraftigare. Ett exempel är när ett [JAS 39 Gripen kraschade 1989](https://www.youtube.com/watch?v=k6yVU_yYtEc).

En PID-regulator kompenserar för tre sorters avvikelse:

- **Proportionell (P):** avvikelsen just nu.
- **Integrerande (I):** summan av alla avvikelser sedan start.
- **Deriverande (D):** hur snabbt avvikelsen ändras.

## Programmera EV3:an

Först går vi igenom programmets delar och hur de fungerar. [Hela programmet](#hela-programmet) finns sist.

Skapa en klass med namnet `LineFollowingEV3`.

### Instansvariabler

Klassen har två motorer, en färgsensor och en `SampleProvider`, som läser mätvärden från sensorn.

`offset` ska lagra sensorns idealvärde, alltså värdet när sensorn står precis på linjens kant och ser hälften vitt och hälften svart.

```text
private final EV3ColorSensor lightSensor = new EV3ColorSensor(SensorPort.S1);
private final SampleProvider light = lightSensor.getRedMode();
private final UnregulatedMotor motorLeft = new UnregulatedMotor(MotorPort.B);
private final UnregulatedMotor motorRight = new UnregulatedMotor(MotorPort.C);
private float offset;
```

### Metoder

**run()**

Först tänds sensorns röda lampa. Sensorn mäter sedan hur mycket av ljuset som reflekteras. Metoden `calibrate()` mäter svart och vitt underlag, och sist startar `drive()` roboten.[^konstruktor]

```text
public void run() {
    lightSensor.setFloodlight(Color.RED); // Tänder lampan
    calibrate();
    drive();
}
```

**calibrate()**

Mäter underlagets reflektion när sensorn står över vitt och sedan över svart underlag. Idealvärdet `offset` beräknas som medelvärdet av vitt och svart. Metoden använder `getAvgLightValue()` och `waitForUser()`.

```text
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

Läser fem värden från sensorn och returnerar medelvärdet. Det minskar påverkan av enstaka felavläsningar.

```text
private float getAvgLightValue() {
    final int NUMBER_OF_SAMPLES = 5;
    float[] sample = new float[light.sampleSize()];
    float sum = 0;

    for (int i = 0; i < NUMBER_OF_SAMPLES; i++) {
        light.fetchSample(sample, 0);
        sum += sample[0];
    }
    return sum / NUMBER_OF_SAMPLES;
}
```

**waitForUser(String message)**

Skriver ut meddelandet på skärmen, piper och väntar tills användaren trycker på Enter-knappen.

```text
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

Metoden kör roboten. Först deklareras några variabler:

| Variabel | Lagrar |
| --- | --- |
| `kp`, `ki`, `kd` | Hur mycket P-, I- och D-delen ska påverka. Värdena måste trimmas in. |
| `motorPower` | Motorernas grundeffekt i procent (0–100). |
| `error` | Den senaste avvikelsen från idealvärdet. |
| `integral` | Summan av alla avvikelser, `integral += error`. |
| `derivative` | Skillnaden mellan den senaste och den föregående avvikelsen. |
| `lastError` | Den föregående avvikelsen. |

Sedan startar slingan, som avbryts när du håller in Escape-knappen. Effekten begränsas till 0–100 procent, som motorerna kräver.[^effekt]

Tänk på att `kp`, `ki` och `kd` måste trimmas in. Hur det går till står i nästa avsnitt.

```text
private void drive() {
    // Trimma de här värdena!
    float kp = 1f;
    float ki = 0f;
    float kd = 0f;

    float motorPower = 25f;
    float integral = 0;
    float lastError = 0;

    waitForUser("START, STOP ESC");
    while (!Button.ESCAPE.isDown()) {
        float lightValue = getAvgLightValue();

        float error = 100f * (offset - lightValue);
        integral += error;
        float derivative = error - lastError;

        float correction = kp * error + ki * integral + kd * derivative;

        motorLeft.setPower(limit(motorPower + correction));
        motorLeft.forward();
        motorRight.setPower(limit(motorPower - correction));
        motorRight.forward();

        lastError = error;
    }
    motorLeft.stop();
    motorRight.stop();
}

/** Begränsar effekten till 0–100 procent. */
private static int limit(float power) {
    return (int) Math.max(0, Math.min(100, power));
}
```

**main()**

```text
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

## Hela programmet

Programmet kräver leJOS-biblioteket och kan bara köras på en EV3.[^lejos]

```text
import lejos.hardware.Button;
import lejos.hardware.Sound;
import lejos.hardware.lcd.LCD;
import lejos.hardware.motor.UnregulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3ColorSensor;
import lejos.robotics.Color;
import lejos.robotics.SampleProvider;

/**
 * Linjeföljning med PID.
 *
 * Fakta och kod från:
 * http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html
 * http://legomindstormsnxtprograms.blogspot.se/2012/11/line-follower.html
 *
 * @author Henrik Bygren
 */
public class LineFollowingEV3 {
    private final EV3ColorSensor lightSensor = new EV3ColorSensor(SensorPort.S1);
    private final SampleProvider light = lightSensor.getRedMode();
    private final UnregulatedMotor motorLeft = new UnregulatedMotor(MotorPort.B);
    private final UnregulatedMotor motorRight = new UnregulatedMotor(MotorPort.C);
    private float offset;

    /**
     * Kalibrerar sensorn och kör roboten.
     */
    public void run() {
        lightSensor.setFloodlight(Color.RED); // Tänder lampan
        calibrate();
        drive();
    }

    /**
     * Beräknar medelvärdet av det reflekterade ljuset.
     *
     * @return reflekterat ljus mellan 0 och 1
     */
    private float getAvgLightValue() {
        final int NUMBER_OF_SAMPLES = 5;
        float[] sample = new float[light.sampleSize()];
        float sum = 0;

        for (int i = 0; i < NUMBER_OF_SAMPLES; i++) {
            light.fetchSample(sample, 0);
            sum += sample[0];
        }
        return sum / NUMBER_OF_SAMPLES;
    }

    /**
     * Kalibrerar. Mäter värdet för vitt och svart underlag.
     */
    private void calibrate() {
        waitForUser("Calibrate WHITE!");
        float white = getAvgLightValue();
        LCD.drawString("White: " + white, 0, 2);

        waitForUser("Calibrate BLACK!");
        float black = getAvgLightValue();
        LCD.drawString("Black: " + black, 0, 3);

        offset = (white + black) / 2; // Idealvärdet, används för att beräkna felet
    }

    /**
     * Visar ett meddelande och väntar på att Enter trycks ned.
     *
     * @param message meddelandet som ska visas
     */
    private void waitForUser(String message) {
        if (message != null) {
            LCD.clear(1);
            LCD.drawString(message, 0, 1);
        }
        Sound.twoBeeps();
        Button.ENTER.waitForPressAndRelease();
    }

    /**
     * Slingan. Roboten kör längs den svarta linjen
     * tills Escape trycks ned.
     */
    private void drive() {
        // Trimma de här värdena, till exempel 2.2, 0.07 och 5
        float kp = 1f;
        float ki = 0f;
        float kd = 0f;

        float motorPower = 25f;
        float integral = 0;
        float lastError = 0;

        waitForUser("START, STOP ESC");
        while (!Button.ESCAPE.isDown()) {
            float lightValue = getAvgLightValue();

            float error = 100f * (offset - lightValue);
            integral += error;
            float derivative = error - lastError;

            float correction = kp * error + ki * integral + kd * derivative;

            motorLeft.setPower(limit(motorPower + correction));
            motorLeft.forward();
            motorRight.setPower(limit(motorPower - correction));
            motorRight.forward();

            lastError = error;
        }
        motorLeft.stop();
        motorRight.stop();
    }

    /**
     * Begränsar effekten till 0–100 procent.
     *
     * @param power önskad effekt
     * @return effekten mellan 0 och 100
     */
    private static int limit(float power) {
        return (int) Math.max(0, Math.min(100, power));
    }

    public static void main(String[] args) {
        new LineFollowingEV3().run();
    }
}
```

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Externa resurser

- [A PID Controller For Lego Mindstorms Robots](http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html): J. Slukas förklaring av PID-reglering för LEGO-robotar, som programmet bygger på.
- [How to create a line following robot using Mindstorms](http://thetechnicgear.com/2014/03/howto-create-line-following-robot-using-mindstorms/): en guide till linjeföljning med LEGO Mindstorms.

[^konstruktor]: Originalet gjorde detta i konstruktorn. Det fungerar, men en konstruktor bör bara göra objektet klart att använda. Se [Klasser och objekt](klasser-och-objekt.md#varför-kan-ett-program-startas-från-en-klass).

[^effekt]: `setPower` tar en effekt mellan 0 och 100 procent. Originalet skickade korrigerade värden utan begränsning, och då kunde de hamna utanför intervallet. [API-dokumentationen för BasicMotor i leJOS](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/motor/BasicMotor.html).

[^lejos]: Programmet har kompilerats mot leJOS EV3 0.9.1-beta men inte provkörts på en EV3 i samband med revisionen. Originalet hette `LineFollowigEV3` och stannade inte motorerna när slingan avbröts.
