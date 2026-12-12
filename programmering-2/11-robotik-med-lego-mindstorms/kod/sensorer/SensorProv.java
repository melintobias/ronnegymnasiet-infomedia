public class SensorProv {
    public static void main(String[] args) throws Exception {
        Ev3.Sensor touch = new Ev3.Sensor(1, "touch", "TOUCH");
        Ev3.Sensor color = new Ev3.Sensor(3, "color", "COL-AMBIENT");
        Ev3.Sensor distance = new Ev3.Sensor(2, "us", "US-DIST-CM");
        int initialLight = color.value();
        Ev3.stopOnEnter();

        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            while (!Ev3.stopped()) {
                if (touch.value() == 1) {
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    // Du kan även spela upp en överförd ljudfil:
                    // new ProcessBuilder("aplay", "gab_sound.wav").start().waitFor();
                    right.rotate(360);
                } else if (distance.value() < 200) {
                    left.stop();
                    right.stop();
                    Ev3.beep();
                    Ev3.light(false, true);
                    left.rotate(360);
                } else if (Math.abs(initialLight - color.value()) >= 2) {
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
