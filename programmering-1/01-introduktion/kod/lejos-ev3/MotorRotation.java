import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.utility.Delay;

public class MotorRotation {
    public static void main(String[] args) {
        try (EV3LargeRegulatedMotor left = new EV3LargeRegulatedMotor(MotorPort.B);
                EV3LargeRegulatedMotor right = new EV3LargeRegulatedMotor(MotorPort.C)) {
            left.resetTachoCount();
            right.resetTachoCount();

            left.forward();
            right.forward();
            Delay.msDelay(2000);
            left.stop();
            right.stop();

            int difference = right.getTachoCount() - left.getTachoCount();
            left.rotate(difference);
        }
    }
}
