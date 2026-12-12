public class RobotOneTest {
    public static void main(String[] args) {
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            // Ange hastigheten i grader per sekund före start.
            left.setSpeed(700);
            right.setSpeed(700);

            // Starta höger motor och låt vänster börja direkt efter.
            right.rotate(3600, true);
            left.rotate(3600);
            right.waitComplete();

            // Sväng genom att vrida bara höger hjul bakåt.
            right.rotate(-820);

            // Kör framåt igen och vänta in båda hjulen.
            right.rotate(1500, true);
            left.rotate(1500);
            right.waitComplete();
        }
    }
}
