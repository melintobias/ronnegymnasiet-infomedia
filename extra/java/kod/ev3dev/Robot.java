public class Robot {
    public static void main(String[] args) {
        Ev3.Sensor touch = new Ev3.Sensor(1, "touch", "TOUCH");
        try (Ev3.Motor motor = new Ev3.Motor("B")) {
            System.out.println("Tryck på sensorn.");
            while (touch.value() == 0) {
                Ev3.pause(20);
            }
            motor.rotate(90);
        }
    }
}
