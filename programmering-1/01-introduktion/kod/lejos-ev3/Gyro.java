import lejos.hardware.Button;
import lejos.hardware.lcd.LCD;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3GyroSensor;
import lejos.robotics.SampleProvider;
import lejos.utility.Delay;

public class Gyro {
    public static void main(String[] args) {
        try (EV3GyroSensor gyro = new EV3GyroSensor(SensorPort.S2)) {
            SampleProvider angleMode = gyro.getAngleMode();
            float[] angle = new float[angleMode.sampleSize()];
            gyro.reset();

            while (Button.ENTER.isUp()) {
                angleMode.fetchSample(angle, 0);
                LCD.clear();
                LCD.drawString("Vinkel: " + angle[0], 0, 0);
                Delay.msDelay(100);
            }
        }
    }
}
