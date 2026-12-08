import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.utility.Delay;

public class MotorTest {
    public static void main(String[] args) {
        try (EV3LargeRegulatedMotor left = new EV3LargeRegulatedMotor(MotorPort.B);
                EV3LargeRegulatedMotor right = new EV3LargeRegulatedMotor(MotorPort.C)) {
            left.forward();
            right.forward();
            Delay.msDelay(4000);
            left.stop(true);
            right.stop();

            right.rotate(360);

            left.backward();
            right.backward();
            Delay.msDelay(2000);
            left.stop(true);
            right.stop();
        }
    }
}
