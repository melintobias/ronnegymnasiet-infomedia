import lejos.hardware.BrickFinder;
import lejos.hardware.Button;
import lejos.hardware.Key;
import lejos.hardware.Sound;
import lejos.hardware.motor.EV3LargeRegulatedMotor;
import lejos.hardware.port.MotorPort;
import lejos.hardware.port.SensorPort;
import lejos.hardware.sensor.EV3ColorSensor;
import lejos.hardware.sensor.EV3TouchSensor;
import lejos.hardware.sensor.EV3UltrasonicSensor;
import lejos.robotics.RegulatedMotor;
import lejos.robotics.SampleProvider;
import lejos.utility.Delay;

public class LeJosTest {
    public static void main(String[] args) {
        // Läser in en ljudfil
        // final File soundFile = new File("gab_sound.wav");

        // Motorerna till hjulen
        RegulatedMotor leftWheel = new EV3LargeRegulatedMotor(MotorPort.B);
        RegulatedMotor rightWheel = new EV3LargeRegulatedMotor(MotorPort.C);

        // Färgsensorn har flera lägen. Ambient är enkelt med ett mätvärde.
        EV3ColorSensor colorSensor = new EV3ColorSensor(SensorPort.S3);
        SampleProvider ambient = colorSensor.getAmbientMode();

        // Ultraljudssensorn mäter avståndet i meter
        EV3UltrasonicSensor distanceSensor = new EV3UltrasonicSensor(SensorPort.S2);
        SampleProvider distance = distanceSensor.getDistanceMode();

        // Trycksensorn ger 0 eller 1
        EV3TouchSensor touchSensor = new EV3TouchSensor(SensorPort.S1);
        SampleProvider touch = touchSensor.getTouchMode();

        // Här lagras mätvärden från sensorerna
        float[] colorSample = new float[ambient.sampleSize()];
        float[] distanceSample = new float[distance.sampleSize()];
        float[] touchSample = new float[touch.sampleSize()];

        // Läser in underlaget för att kunna jämföra med det
        ambient.fetchSample(colorSample, 0);
        float lastCol = colorSample[0];

        // Mittenknappen avbryter körningen i while-loopen
        Key centerKey = BrickFinder.getLocal().getKey("Enter");

        // Kör framåt
        leftWheel.forward();
        rightWheel.forward();

        // Huvudloopen pågår tills mittenknappen trycks ned
        while (centerKey.isUp()) {
            // Läser av avståndet till eventuella hinder
            distance.fetchSample(distanceSample, 0);
            if (distanceSample[0] < 0.2) {
                Sound.buzz();
                Button.LEDPattern(1);
                rightWheel.stop();
                leftWheel.stop();
                leftWheel.rotate(360);
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0);
            }

            // Kontrollerar att roboten inte har lämnat området, alltså bytt underlag
            ambient.fetchSample(colorSample, 0);
            if (Math.abs(lastCol - colorSample[0]) >= 0.02) {
                Sound.buzz();
                Button.LEDPattern(2);
                rightWheel.stop();
                leftWheel.stop();
                leftWheel.backward();
                rightWheel.backward();
                Delay.msDelay(800);
                leftWheel.flt();
                rightWheel.flt();
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0);
            }

            // Kontrollerar om roboten har krockat
            touch.fetchSample(touchSample, 0);
            if (touchSample[0] == 1) {
                // Spelar upp ljudfilen
                // Sound.playSample(soundFile, 100);
                Sound.buzz();
                rightWheel.stop();
                leftWheel.stop();
                rightWheel.rotate(360);
                leftWheel.forward();
                rightWheel.forward();
                Button.LEDPattern(0);
            }
        }

        leftWheel.close();
        rightWheel.close();
        colorSensor.close();
        distanceSensor.close();
        touchSensor.close();
    }
}
