public class Sensorer {
    public static void main(String[] args) throws Exception {
        Ev3.Sensor touch = new Ev3.Sensor(1, "touch", "TOUCH");
        Ev3.Sensor color = new Ev3.Sensor(3, "color", "COL-REFLECT");
        Ev3.Sensor distance = new Ev3.Sensor(4, "us", "US-DIST-CM");
        int initialReflection = color.value();
        Ev3.stopOnEnter();

        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            Ev3.light(false, false);
            while (!Ev3.stopped()) {
                if (touch.value() == 1) {
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    right.rotate(360);
                } else if (distance.value() < 200) {
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    Ev3.light(false, true);
                    left.rotate(360);
                } else if (Math.abs(initialReflection - color.value()) >= 5) {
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
