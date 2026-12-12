public class SensorProv {
    public static void main(String[] args) throws Exception {
        // Välj mätläge för varje sensor innan roboten börjar röra sig.
        Ev3.Sensor touch = new Ev3.Sensor(1, "touch", "TOUCH");
        Ev3.Sensor color = new Ev3.Sensor(3, "color", "COL-AMBIENT");
        Ev3.Sensor distance = new Ev3.Sensor(2, "us", "US-DIST-CM");
        // Spara ljuset vid start för att kunna upptäcka förändringar.
        int initialLight = color.value();
        Ev3.stopOnEnter();

        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            Ev3.light(false, false);
            // Läs sensorerna tills du trycker på mittknappen och släpper den.
            while (!Ev3.stopped()) {
                // En krock har tryckt in sensorn. Vrid höger hjul.
                if (touch.value() == 1) {
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    // Du kan även spela upp en överförd ljudfil:
                    // new ProcessBuilder("aplay", "gab_sound.wav").start().waitFor();
                    right.rotate(360);
                } else if (distance.value() < 200) {
                    // Hindret är närmare än 200 mm. Vrid vänster hjul.
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    Ev3.light(false, true);
                    left.rotate(360);
                } else if (Math.abs(initialLight - color.value()) >= 2) {
                    // Ljuset har ändrats. Backa tillbaka in i området.
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    Ev3.light(true, false);
                    left.backward();
                    right.backward();
                    Ev3.pause(800);
                    left.stop();
                    right.stop();
                } else {
                    left.forward();
                    right.forward();
                }
                Ev3.light(false, false);
                Ev3.pause(50);
            }
        } finally {
            Ev3.light(false, false);
        }
    }
}
