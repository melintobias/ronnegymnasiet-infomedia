public class Gyro {
    public static void main(String[] args) {
        Ev3.Sensor gyro = new Ev3.Sensor(2, "gyro", "GYRO-ANG");
        int start = gyro.value();
        Ev3.stopOnEnter();
        while (!Ev3.stopped()) {
            System.out.print("\rVinkel: " + (gyro.value() - start) + "     ");
            System.out.flush();
            Ev3.pause(100);
        }
    }
}
