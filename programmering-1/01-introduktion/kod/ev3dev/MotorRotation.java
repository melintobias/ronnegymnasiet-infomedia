public class MotorRotation {
    public static void main(String[] args) {
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            // När motorobjekten skapas nollställs räknarna.

            left.forward();
            right.forward();
            Ev3.pause(2000);
            left.stop();
            right.stop();

            int difference = right.position() - left.position();
            left.rotate(difference);
        }
    }
}
