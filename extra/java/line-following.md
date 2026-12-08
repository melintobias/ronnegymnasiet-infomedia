---
titel: Line following med Lego Mindstorms
kurs: extra
moment: java
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, lejos, ev3, lego-mindstorms, pid, robotik]
---

# Line following med Lego Mindstorms

_Extra · Java · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Line following är ett klassiskt robotproblem, och det är aktuellt med tanke på forskningen kring självkörande fordon. Målet är att få en Lego Mindstorms EV3-robot att följa en svart linje så mjukt som möjligt.

Genomgången förutsätter att du kan programmera EV3 med leJOS i Eclipse; se [Robotik med Lego MindStorms](https://docs.google.com/document/d/1152JdrwcKbyQBgnITLdvxkyWwrIz7salt4gx9b5ba4A/edit?usp=sharing).[^lejos]

## Vad är PID?

Robotens två motorer styrs med en PID-regulator, så att roboten följer linjen utan störande svängningar.

Regulatorn utgår från ljussensorns värden. Ju längre sensorn kommer från linjens kant, desto mer vitt eller svart ser den, och desto större är avvikelsen. Avvikelsen kompenseras genom att öka eller minska motorernas hastighet. En dåligt inställd regulator kan få systemet att självsvänga. Ett exempel är filmen där [ett JAS 39 Gripen kraschar](https://www.youtube.com/watch?v=k6yVU_yYtEc).[^pio]

Regulatorn kompenserar för tre typer av avvikelse:

- **Proportionell (P):** den aktuella avvikelsen.
- **Integrerande (I):** summan av alla avvikelser sedan start.
- **Deriverande (D):** hur snabbt avvikelsen ändras.

## Programmet

Genomgången går igenom programmets delar en i taget. Hela programmet finns i [`LineFollowingEV3.java`](kod/line-following/LineFollowingEV3.java).

### Medlemmar

Klassen `LineFollowingEV3` har två motorer, en ljussensor och en `SampleProvider`, som läser in data från ljussensorn.

`offset` lagrar sensorns idealvärde. Det är värdet när sensorn ligger precis på linjens kant, så att hälften av underlaget är vitt och hälften svart.

```java
private final EV3ColorSensor lightSensor = new EV3ColorSensor(SensorPort.S1);
private final SampleProvider light = lightSensor.getRedMode();
private final UnregulatedMotor motorLeft = new UnregulatedMotor(MotorPort.B);
private final UnregulatedMotor motorRight = new UnregulatedMotor(MotorPort.C);
private float offset;
```

Konstanterna för regulatorn och motorernas grundhastighet är också medlemmar:

| Variabel | Lagrar |
|---|---|
| `kp`, `ki`, `kd` | Hur mycket de olika delarna i PID-regulatorn påverkar. Värdena måste trimmas in. |
| `motorPower` | Motorernas grundeffekt (0–100). |

```java
private final float kp = 1f;
private final float ki = 0f;
private final float kd = 0f;
private final float motorPower = 25f;
```

### Konstruktorn

Konstruktorn tänder sensorns lampa, så att sensorn kan mäta det reflekterade ljuset. Metoden `calibrate()` kalibrerar sensorn för svart och vitt underlag, och `drive()` startar roboten. När roboten har stannat frigör `close()` motorerna och sensorn.

```java
public LineFollowingEV3() {
    lightSensor.setFloodlight(Color.RED); // Tänder lampan
    calibrate();
    drive();
    close();
}
```

### calibrate()

Metoden läser in det reflekterade ljuset när sensorn är placerad över vitt och sedan svart underlag. Idealvärdet `offset` beräknas som medelvärdet av vitt och svart.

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

### getAvgLightValue()

Metoden läser in fem värden från ljussensorn och returnerar medelvärdet. Det minskar påverkan av enstaka felavläsningar.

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

### waitForUser()

Metoden visar ett meddelande på skärmen, piper och väntar tills användaren trycker på Enter.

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

### drive()

Metoden kör roboten. Den använder följande variabler:

| Variabel | Lagrar |
|---|---|
| `error` | Den senaste avvikelsen från idealvärdet. |
| `integral` | Summan av alla avvikelser. |
| `derivative` | Skillnaden mellan den aktuella och den föregående avvikelsen. |
| `lastError` | Den föregående avvikelsen. |

Loopen körs tills användaren trycker på Escape. I varje varv beräknas en korrigering. Den läggs till den vänstra motorns effekt och dras från den högra, så att roboten svänger tillbaka mot linjen.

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

### setPower()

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

### close() och main()

`close()` stoppar motorerna och frigör portarna, så att nästa program kan använda dem. `main()` skapar ett objekt av klassen, vilket startar roboten.

```java
private void close() {
    motorLeft.stop();
    motorRight.stop();
    motorLeft.close();
    motorRight.close();
    lightSensor.close();
}

public static void main(String[] args) {
    new LineFollowingEV3();
}
```

## Trimma regulatorn

Värdena för `kp`, `ki` och `kd` måste trimmas för varje robot och bana:

1. Sätt alla värden till 0.
2. Öka `kp` tills roboten börjar svänga fram och tillbaka när den kör rakt fram.
3. Öka `kd` tills svängningarna upphör.
4. Upprepa steg 2 och 3 tills en ökning av `kd` inte längre häver svängningarna.
5. Sätt `kp` och `kd` till de sista stabila värdena.
6. Öka `ki` tills roboten kör helt utan svängningar.

Exempel på färdiga värden är `kp = 2.2`, `ki = 0.07` och `kd = 5`.

## Läs mer

Fler resurser för Java finns i [gruppens README](README.md#läs-mer).

### Externa resurser

- [A PID Controller For Lego Mindstorms Robots](http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html): Utförlig förklaring av PID-regulatorn för Lego Mindstorms, som programmet bygger på.
- [HOWTO create a Line Following Robot using Mindstorms](http://thetechnicgear.com/2014/03/howto-create-line-following-robot-using-mindstorms/): Bygge och programmering av en robot som följer en linje.

[^lejos]: leJOS EV3 utvecklas inte längre. Den senaste versionen, 0.9.1-beta från 2015, kör Java 7 eller 8 på roboten, så koden använder inga senare språkfunktioner. [leJOS på SourceForge](https://sourceforge.net/projects/ev3.lejos.p/files/).

[^pio]: Kraschen 1989 orsakades av pilotinducerade svängningar: styrsystemet och pilotens korrigeringar förstärkte varandra i stället för att dämpa rörelsen. [Saab JAS 39 Gripen på Wikipedia](https://sv.wikipedia.org/wiki/Saab_39_Gripen).

[^effekt]: I originalet skickades korrigerad effekt direkt till `setPower()`. leJOS kontrollerar inte att värdet ligger mellan 0 och 100, så stora korrigeringar kunde ge oväntat beteende.
