public class SensorTest {
    public static void main(String[] args) {
        // Välj IR-sensorns närhetsläge på port 1.
        Ev3.Sensor distance = new Ev3.Sensor(1, "ir", "IR-PROX");
        Ev3.stopOnEnter();
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            Ev3.light(false, false);
            // Läs ett nytt värde varje varv tills mittknappen har släppts.
            while (!Ev3.stopped()) {
                if (distance.value() < 20) {
                    // Stanna, tänd grönt och sväng undan från hindret.
                    left.stop();
                    right.stop();
                    Ev3.light(false, true);
                    left.rotate(-720);
                    Ev3.light(false, false);
                } else {
                    // Vägen är fri.
                    left.forward();
                    right.forward();
                }
                Ev3.pause(50);
            }
        } finally {
            Ev3.light(false, false);
        }
    }
}
