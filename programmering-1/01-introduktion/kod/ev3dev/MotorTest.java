public class MotorTest {
    public static void main(String[] args) {
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            left.forward();
            right.forward();
            Ev3.pause(4000);
            left.stop();
            right.stop();

            right.rotate(360);

            left.backward();
            right.backward();
            Ev3.pause(2000);
            left.stop();
            right.stop();
        }
    }
}
