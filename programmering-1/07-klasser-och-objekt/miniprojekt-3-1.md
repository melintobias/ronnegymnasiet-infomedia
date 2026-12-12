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
taggar: [java, ev3dev, ev3, robotprogrammering, pid, linjeföljning]
---

# Miniprojekt 3.1

_Programmering 1 · Moment 7 · Klasser och objekt · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**Linjeföljning (line following) är ett klassiskt robotproblem och aktuellt med tanke på all forskning om självkörande fordon. Målet är att roboten ska följa en svart linje så mjukt som möjligt.**

Projektet kräver en LEGO Mindstorms EV3 med ev3dev och en färgsensor. Se [ev3dev med LEGO Mindstorms EV3](../01-introduktion/ev3dev-med-lego-mindstorms-ev3.md). Projektet har en koppling till derivator och integraler i Matematik 3.

## Vad är PID?

Robotens två motorer styrs av en så kallad PID-regulator, så att roboten följer linjen mjukt utan störande svängningar.

PID-regulatorn får värden från färgsensorn. Ju längre från linjens kant sensorn är, desto mer vitt eller svart ser den. Avvikelsen kompenseras genom att den ena motorn får mer kraft och den andra mindre. En dålig reglering kan få systemet att självsvänga, alltså svänga fram och tillbaka allt kraftigare. Ett exempel är när ett 🎞️ [JAS 39 Gripen kraschade 1989](https://www.youtube.com/watch?v=k6yVU_yYtEc).[^pio]

En PID-regulator kompenserar för tre sorters avvikelse:

- **Proportionell (P):** avvikelsen just nu.
- **Integrerande (I):** summan av alla avvikelser sedan start.
- **Deriverande (D):** hur snabbt avvikelsen ändras.

## Programmera EV3:an

Först går vi igenom programmets delar och hur de fungerar. Hela programmet finns i 💻 [`LineFollowingEV3.java`](kod/line-following/LineFollowingEV3.java).[^lejos]

Skapa klassen `LineFollowingEV3` bredvid `Ev3.java` enligt ⭐ [Java på EV3 med ev3dev](../../extra/java/ev3dev.md).

### Instansvariabler

Klassen har två motorer och en färgsensor. I läget `COL-REFLECT` mäter sensorn reflekterat rött ljus i procent.

`offset` ska lagra sensorns idealvärde, alltså värdet när sensorn står precis på linjens kant och ser hälften vitt och hälften svart.

```java
private final Ev3.Sensor light = new Ev3.Sensor(1, "color", "COL-REFLECT");
private final Ev3.Motor motorLeft = new Ev3.Motor("B");
private final Ev3.Motor motorRight = new Ev3.Motor("C");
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

När sensorobjektet skapas tänds sensorns röda lampa. Sensorn mäter sedan hur mycket av ljuset som reflekteras. Metoden `calibrate()` mäter svart och vitt underlag, och sedan startar `drive()` roboten. När `drive()` avslutas anropar `finally` metoden `close()` som stoppar båda motorerna. Det gäller även om ett undantag avbryter slingan.[^konstruktor]

```java
public void run() throws Exception {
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
private void calibrate() throws Exception {
    waitForUser("Calibrate WHITE!");
    float white = getAvgLightValue();
    System.out.println("White: " + white);

    waitForUser("Calibrate BLACK!");
    float black = getAvgLightValue();
    System.out.println("Black: " + black);

    offset = (white + black) / 2; // Idealvärdet, används för att beräkna felet
}
```

**getAvgLightValue()**

Läser fem värden från sensorn och returnerar medelvärdet. Det minskar påverkan av enstaka felavläsningar. Antalet mätningar lagras i konstanten `NUMBER_OF_SAMPLES`.

```java
private float getAvgLightValue() {
    float sum = 0f;
    for (int i = 0; i < NUMBER_OF_SAMPLES; i++) {
        sum += light.value();
    }
    return sum / NUMBER_OF_SAMPLES;
}
```

**waitForUser(String message)**

Skriver ut meddelandet på skärmen, piper och väntar tills användaren trycker på mittknappen och släpper den.

```java
private void waitForUser(String message) throws Exception {
    System.out.println(message);
    Ev3.beep();
    Ev3.beep();
    Ev3.waitForEnter();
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

Tryck på mittknappen och släpp den för att starta. Gör samma sak igen för att lämna slingan och stoppa motorerna. Med bakåtknappen kan du avbryta direkt. Då avslutar 💻 [`brickrun`](https://github.com/ev3dev/brickrun/blob/ev3dev-stretch/src/brickrun.vala) processen utan att Java kör `finally`. I varje varv beräknas en korrigering. Den läggs till den vänstra motorns effekt och dras från den högra, så att roboten svänger tillbaka mot linjen.

Tänk på att `kp`, `ki` och `kd` måste trimmas in. Hur det går till står i nästa avsnitt.

```java
private void drive() throws Exception {
    float integral = 0;
    float lastError = 0;

    waitForUser("Start: mittknappen");
    Ev3.stopOnEnter();

    while (!Ev3.stopped()) {
        float error = offset - getAvgLightValue();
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
private static void setPower(Ev3.Motor motor, float power) {
    int limited = (int) Math.max(-100, Math.min(100, power));
    motor.power(limited);
}
```

**close() och main()**

`close()` försöker stoppa båda motorerna även om ett fel inträffar. `main()` skapar ett objekt av klassen och anropar `run()`.

```java
private void close() {
    try {
        motorLeft.close();
    } finally {
        motorRight.close();
    }
}

public static void main(String[] args) throws Exception {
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

I leJOS-versionen föreslogs `kp = 2.2`, `ki = 0.07` och `kd = 5`. Värdena är oprövade med ev3dev. Trimma om dem för din robot, sensor och bana. Programmet summerar felet och beräknar skillnaden per varv i slingan. Därför påverkar tiden för ett varv hur mycket I- och D-delen bidrar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [line-following](kod/line-following/) innehåller hela programmet och instruktioner för att köra det.

### Externa resurser

- 🌐 [A PID Controller For Lego Mindstorms Robots](http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html): J. Slukas förklaring av PID-reglering för LEGO-robotar, som programmet bygger på.
- 🌐 [How to create a line following robot using Mindstorms](http://thetechnicgear.com/2014/03/howto-create-line-following-robot-using-mindstorms/): en guide till linjeföljning med LEGO Mindstorms.

[^konstruktor]: Originalet gjorde detta i konstruktorn. Det fungerar, men en konstruktor bör bara göra objektet klart att använda. Se [Klasser och objekt](klasser-och-objekt.md#varför-kan-ett-program-startas-från-en-klass).

[^effekt]: I leJOS tog `setPower` en effekt mellan 0 och 100 procent, och riktningen styrdes med `forward()` och `backward()`. Se 📖 [API-dokumentationen för BasicMotor i leJOS](https://lejos.sourceforge.io/ev3/docs/lejos/hardware/motor/BasicMotor.html). Originalet skickade korrigerade värden utan begränsning, och då kunde de hamna utanför intervallet.

[^lejos]: Programmet har inte provkörts på en fysisk EV3 i samband med revisionen. I leJOS gav `getRedMode()` värden mellan 0 och 1. Med ev3dev får du redan procent och tar därför bort faktorn 100 i beräkningen av `error`. Se 📖 [mätlägen för EV3](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-stretch/sensor_data.html). I originalet stod hela programmet sist i dokumentet. Klassen hette `LineFollowigEV3`, och programmet stannade inte motorerna när slingan avbröts.

[^pio]: Kraschen 1989 orsakades av pilotinducerade svängningar: styrsystemet och pilotens korrigeringar förstärkte varandra i stället för att dämpa rörelsen. 🌐 [Saab JAS 39 Gripen på Wikipedia](https://sv.wikipedia.org/wiki/Saab_39_Gripen).
