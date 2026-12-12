public class MotorProv {
    public static void main(String[] args) {
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor left = new Ev3.Motor("B");
                Ev3.Motor right = new Ev3.Motor("C")) {
            // Kör framåt i fyra sekunder och bromsa båda hjulen.
            left.forward();
            right.forward();
            Ev3.pause(4000);
            left.stop();
            right.stop();

            // Vänta tills höger hjul har roterat ett helt varv.
            right.rotate(360);

            // Backa i två sekunder och stanna.
            left.backward();
            right.backward();
            Ev3.pause(2000);
            left.stop();
            right.stop();
        }
    }
}
