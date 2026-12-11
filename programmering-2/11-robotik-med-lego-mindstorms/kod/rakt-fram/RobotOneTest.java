import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.robotics.RegulatedMotor;

public class RobotOneTest {
    public static void main(String[] args) {
        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Ger roboten högre hastighet (grader per sekund). Anropa före start av motorerna.
        rightWheel.setSpeed(700);
        leftWheel.setSpeed(700);

        // true efter vinkeln gör att metoden inte väntar på att rotationen är klar.
        // Utan true roterar höger motor sina 3600° färdigt innan vänster motor startar.
        // Testa utan true!
        rightWheel.rotate(3600, true);
        leftWheel.rotate(3600);

        // Byter riktning
        rightWheel.rotate(-820);

        // Kör framåt igen
        rightWheel.rotate(1500, true);
        leftWheel.rotate(1500);

        leftWheel.close();
        rightWheel.close();
    }
}
