import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.robotics.RegulatedMotor;
import lejos.utility.Delay;

public class LeJosMotorTest {
    public static void main(String[] args) {
        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Kör framåt i 4 sekunder
        leftWheel.forward();
        rightWheel.forward();
        Delay.msDelay(4000);

        // Stoppar båda motorerna
        leftWheel.stop();
        rightWheel.stop();

        // Roterar höger hjul 360°
        rightWheel.rotate(360);
        rightWheel.waitComplete(); // Så att roboten inte backar innan rotationen är klar

        // Backar i 2 sekunder
        leftWheel.backward();
        rightWheel.backward();
        Delay.msDelay(2000);

        // Stoppar båda motorerna
        leftWheel.stop();
        rightWheel.stop();

        leftWheel.close();
        rightWheel.close();
    }
}
