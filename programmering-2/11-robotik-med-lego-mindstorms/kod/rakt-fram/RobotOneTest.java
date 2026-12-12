public class RobotOneTest {
    public static void main(String[] args) {
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            left.setSpeed(700);
            right.setSpeed(700);

            // Starta höger motor och låt vänster börja direkt efter.
            right.rotate(3600, true);
            left.rotate(3600);
            right.waitComplete();

            right.rotate(-820);

            right.rotate(1500, true);
            left.rotate(1500);
            right.waitComplete();
        }
    }
}
