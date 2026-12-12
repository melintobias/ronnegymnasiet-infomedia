/**
 * Följer en svart linje med en PID-regulator.
 *
 * Bygger på J. Sluka, "A PID Controller For Lego Mindstorms Robots",
 * http://www.inpharmix.com/jps/PID_Controller_For_Lego_Mindstorms_Robots.html
 * och http://legomindstormsnxtprograms.blogspot.se/2012/11/line-follower.html
 *
 * @author Henrik Bygren
 */
public class LineFollowingEV3 {

    private static final int NUMBER_OF_SAMPLES = 5;

    // Trimma om för ev3dev. Värdena 2.2, 0.07 och 5 från leJOS är oprövade här.
    private final float kp = 1f;
    private final float ki = 0f;
    private final float kd = 0f;
    private final float motorPower = 25f;

    private final Ev3.Sensor light = new Ev3.Sensor(1, "color", "COL-REFLECT");
    private final Ev3.Motor motorLeft = new Ev3.Motor("B");
    private final Ev3.Motor motorRight = new Ev3.Motor("C");
    private float offset;

    /** Kalibrerar sensorn, kör roboten och stoppar sedan motorerna. */
    public void run() throws Exception {
        try {
            calibrate();
            drive();
        } finally {
            close();
        }
    }

    /**
     * Beräknar medelvärdet av det reflekterade ljuset från sensorn.
     *
     * @return reflekterat ljus i procent
     */
    private float getAvgLightValue() {
        float sum = 0f;
        for (int i = 0; i < NUMBER_OF_SAMPLES; i++) {
            sum += light.value();
        }
        return sum / NUMBER_OF_SAMPLES;
    }

    /** Läser in värdena för vitt och svart underlag och beräknar idealvärdet. */
    private void calibrate() throws Exception {
        waitForUser("Calibrate WHITE!");
        float white = getAvgLightValue();
        System.out.println("White: " + white);

        waitForUser("Calibrate BLACK!");
        float black = getAvgLightValue();
        System.out.println("Black: " + black);

        offset = (white + black) / 2; // Idealvärdet, används för att beräkna felet
    }

    /**
     * Visar ett meddelande och väntar tills användaren trycker på Enter.
     *
     * @param message meddelandet som ska visas
     */
    private void waitForUser(String message) throws Exception {
        System.out.println(message);
        Ev3.beep();
        Ev3.beep();
        Ev3.waitForEnter();
    }

    /** Kör längs linjen tills användaren trycker på mittknappen och släpper den. */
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

    /**
     * Sätter motorns effekt. Negativ effekt får motorn att backa.
     *
     * @param motor motorn
     * @param power effekt mellan -100 och 100; större värden begränsas
     */
    private static void setPower(Ev3.Motor motor, float power) {
        int limited = (int) Math.max(-100, Math.min(100, power));
        motor.power(limited);
    }

    /** Försök stoppa båda motorerna även om den ena inte svarar. */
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
}
