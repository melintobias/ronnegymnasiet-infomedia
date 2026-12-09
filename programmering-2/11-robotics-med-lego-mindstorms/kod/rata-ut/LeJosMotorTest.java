import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.robotics.RegulatedMotor;
import lejos.utility.Delay;

public class LeJosMotorTest {
    public static void main(String[] args) {
        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Nollställer räknarna för hjulen (grader)
        rightWheel.resetTachoCount();
        leftWheel.resetTachoCount();

        // Kör framåt
        rightWheel.forward();
        leftWheel.forward();
        Delay.msDelay(2000);
        leftWheel.stop();
        rightWheel.stop();

        // Rätar ut roboten, eftersom vänster hjul stoppas före höger.
        // getTachoCount() ger antalet grader som hjulet har roterat, negativt vid backning.
        int diff = rightWheel.getTachoCount() - leftWheel.getTachoCount();
        leftWheel.rotate(diff);
        leftWheel.waitComplete();

        leftWheel.close();
        rightWheel.close();
    }
}
