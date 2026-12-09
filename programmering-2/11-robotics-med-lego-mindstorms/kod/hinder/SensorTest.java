import lejos.hardware.BrickFinder;
import lejos.hardware.Button;
import lejos.hardware.Key;
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3IRSensor;
import lejos.robotics.RegulatedMotor;
import lejos.robotics.SampleProvider;

public class SensorTest {
    public static void main(String[] args) {
        // IR-sensorn bestämmer avståndet till hinder
        EV3IRSensor distanceSensor = new EV3IRSensor(SensorPort.S1);
        SampleProvider distance = distanceSensor.getDistanceMode();

        // Här lagras mätvärden från sensorn
        float[] distanceSample = new float[distance.sampleSize()];

        // Skapar motorobjekt för hjulen. Kontrollera att portarna stämmer med din EV3!
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Mittenknappen avbryter körningen i while-loopen
        Key centerKey = BrickFinder.getLocal().getKey("Enter");

        // Kör framåt
        rightWheel.forward();
        leftWheel.forward();

        // Loopen läser hela tiden nya värden från sensorn.
        // Den avbryts när mittenknappen trycks ned.
        while (centerKey.isUp()) {
            // Läser av avståndet till eventuella hinder
            distance.fetchSample(distanceSample, 0);
            if (distanceSample[0] < 20) {
                Button.LEDPattern(1); // Tänder lampan, prova 1, 2 och 3
                rightWheel.stop();
                leftWheel.stop();
                leftWheel.rotate(-720);
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0); // Släcker lampan
            }
        }

        leftWheel.close();
        rightWheel.close();
        distanceSensor.close();
    }
}
