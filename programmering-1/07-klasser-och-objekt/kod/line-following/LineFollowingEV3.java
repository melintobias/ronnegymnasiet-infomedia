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

    // Trimma värdena enligt instruktionerna. Exempel på färdiga värden: 2.2, 0.07, 5.
    private final float kp = 1f;
    private final float ki = 0f;
    private final float kd = 0f;
    private final float motorPower = 25f;

    private final EV3ColorSensor lightSensor = new EV3ColorSensor(SensorPort.S1);
    private final SampleProvider light = lightSensor.getRedMode();
    private final UnregulatedMotor motorLeft = new UnregulatedMotor(MotorPort.B);
    private final UnregulatedMotor motorRight = new UnregulatedMotor(MotorPort.C);
    private float offset;

    /** Kalibrerar sensorn, kör roboten och frigör sedan motorerna och sensorn. */
    public void run() {
        lightSensor.setFloodlight(Color.RED); // Tänder lampan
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
     * @return reflekterat ljus mellan 0 och 1
     */
    private float getAvgLightValue() {
        float[] sample = new float[light.sampleSize()];
        float sum = 0f;
        for (int i = 0; i < NUMBER_OF_SAMPLES; i++) {
            light.fetchSample(sample, 0);
            sum += sample[0];
        }
        return sum / NUMBER_OF_SAMPLES;
    }

    /** Läser in värdena för vitt och svart underlag och beräknar idealvärdet. */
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
     * Visar ett meddelande och väntar tills användaren trycker på Enter.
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

    /** Kör längs linjen tills användaren trycker på Escape. */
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

    /**
     * Sätter motorns effekt. Negativ effekt får motorn att backa.
     *
     * @param motor motorn
     * @param power effekt mellan -100 och 100; större värden begränsas
     */
    private static void setPower(UnregulatedMotor motor, float power) {
        int limited = (int) Math.max(-100, Math.min(100, power));
        motor.setPower(Math.abs(limited));
        if (limited >= 0) {
            motor.forward();
        } else {
            motor.backward();
        }
    }

    /** Stoppar motorerna och frigör portarna. */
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
}
