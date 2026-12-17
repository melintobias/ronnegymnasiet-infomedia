public class RataUt {
    public static void main(String[] args) {
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            // När motorobjekten skapas nollställs räknarna.

            // Kör i två sekunder och stoppa vänster motor först.
            left.forward();
            right.forward();
            Ev3.pause(2000);
            left.stop();
            right.stop();

            // Bromsarna verkar direkt, men hjulen kan fortsätta rulla en stund.
            left.waitUntilStopped();
            right.waitUntilStopped();

            // Låt vänster hjul ta igen skillnaden i grader.
            int difference = right.position() - left.position();
            left.rotate(difference);
        }
    }
}
