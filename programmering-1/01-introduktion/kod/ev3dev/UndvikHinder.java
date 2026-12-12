public class UndvikHinder {
    public static void main(String[] args) {
        Ev3.Sensor distance = new Ev3.Sensor(1, "ir", "IR-PROX");
        Ev3.stopOnEnter();
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            while (!Ev3.stopped()) {
                if (distance.value() < 20) {
                    left.stop();
                    right.stop();
                    left.rotate(-720);
                } else {
                    left.forward();
                    right.forward();
                }
                Ev3.pause(50);
            }
        }
    }
}
