import lejos.hardware.Button;
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3IRSensor;
import lejos.robotics.SampleProvider;
import lejos.utility.Delay;

public class UndvikHinder {
    public static void main(String[] args) {
        try (EV3LargeRegulatedMotor left = new EV3LargeRegulatedMotor(MotorPort.B);
                EV3LargeRegulatedMotor right = new EV3LargeRegulatedMotor(MotorPort.C);
                EV3IRSensor sensor = new EV3IRSensor(SensorPort.S1)) {
            SampleProvider distance = sensor.getDistanceMode();
            float[] sample = new float[distance.sampleSize()];

            try {
                while (Button.ENTER.isUp()) {
                    distance.fetchSample(sample, 0);
                    if (sample[0] < 20) {
                        left.stop(true);
                        right.stop();
                        left.rotate(-720, true);
                        while (left.isMoving() && Button.ENTER.isUp()) {
                            Delay.msDelay(20);
                        }
                    } else {
                        left.forward();
                        right.forward();
                    }
                    Delay.msDelay(50);
                }
            } finally {
                left.stop(true);
                right.stop();
            }
        }
    }
}
