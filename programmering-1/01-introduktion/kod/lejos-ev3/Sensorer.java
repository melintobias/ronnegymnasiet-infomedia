import lejos.hardware.Button;
import lejos.hardware.Sound;
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3ColorSensor;
import lejos.hardware.sensor.EV3TouchSensor;
import lejos.hardware.sensor.EV3UltrasonicSensor;
import lejos.robotics.SampleProvider;
import lejos.utility.Delay;

public class Sensorer {
    public static void main(String[] args) {
        try (EV3LargeRegulatedMotor left = new EV3LargeRegulatedMotor(MotorPort.B);
                EV3LargeRegulatedMotor right = new EV3LargeRegulatedMotor(MotorPort.C);
                EV3TouchSensor touch = new EV3TouchSensor(SensorPort.S1);
                EV3ColorSensor color = new EV3ColorSensor(SensorPort.S3);
                EV3UltrasonicSensor ultrasonic = new EV3UltrasonicSensor(SensorPort.S4)) {
            SampleProvider touchMode = touch.getTouchMode();
            SampleProvider redMode = color.getRedMode();
            SampleProvider distanceMode = ultrasonic.getDistanceMode();

            float[] touchValue = new float[touchMode.sampleSize()];
            float[] redValue = new float[redMode.sampleSize()];
            float[] distanceValue = new float[distanceMode.sampleSize()];

            redMode.fetchSample(redValue, 0);
            float initialReflection = redValue[0];
            try {
                while (Button.ENTER.isUp()) {
                    left.forward();
                    right.forward();

                    touchMode.fetchSample(touchValue, 0);
                    redMode.fetchSample(redValue, 0);
                    distanceMode.fetchSample(distanceValue, 0);

                    if (touchValue[0] == 1) {
                        stop(left, right);
                        Sound.buzz();
                        right.rotate(360);
                    } else if (distanceValue[0] < 0.20f) {
                        stop(left, right);
                        Sound.buzz();
                        Button.LEDPattern(1);
                        left.rotate(360);
                    } else if (Math.abs(initialReflection - redValue[0]) >= 0.05f) {
                        stop(left, right);
                        Sound.buzz();
                        Button.LEDPattern(2);
                        left.backward();
                        right.backward();
                        Delay.msDelay(800);
                        stop(left, right);
                    }
                    Button.LEDPattern(0);
                    Delay.msDelay(50);
                }
            } finally {
                stop(left, right);
                Button.LEDPattern(0);
            }
        }
    }

    private static void stop(EV3LargeRegulatedMotor left, EV3LargeRegulatedMotor right) {
        left.stop(true);
        right.stop();
    }
}
