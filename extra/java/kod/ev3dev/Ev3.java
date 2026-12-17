import java.io.DataInputStream;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;

public final class Ev3 {
    private static final Path SYS = Paths.get(System.getProperty("ev3.sys", "/sys/class"));

    private static String read(Path file) {
        try {
            return Files.readAllLines(file).get(0).trim();
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    private static void write(Path file, Object value) {
        try {
            Files.write(file, value.toString().getBytes(java.nio.charset.StandardCharsets.US_ASCII),
                    StandardOpenOption.WRITE, StandardOpenOption.TRUNCATE_EXISTING);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    // Numret i motor0 eller sensor0 beror på i vilken ordning enheterna upptäcktes.
    private static Path find(String group, String port, String driver) {
        try (java.nio.file.DirectoryStream<Path> devices = Files.newDirectoryStream(SYS.resolve(group))) {
            for (Path device : devices) {
                if (read(device.resolve("address")).equals("ev3-ports:" + port)
                        && read(device.resolve("driver_name")).equals("lego-ev3-" + driver)) {
                    return device;
                }
            }
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
        throw new IllegalStateException("Hittar inte " + driver + " på " + port);
    }

    public static final class Sensor {
        private final Path device;

        public Sensor(int port, String driver, String mode) {
            device = find("lego-sensor", "in" + port, driver);
            if (!read(device.resolve("mode")).equals(mode)) {
                write(device.resolve("mode"), mode);
                pause(250);
            }
        }

        public int value() {
            return Integer.parseInt(read(device.resolve("value0")));
        }
    }

    public static final class Motor implements AutoCloseable {
        private final Path device;
        private int speed = 360;
        private boolean direct;
        private boolean closed;

        public Motor(String port) {
            device = find("tacho-motor", "out" + port, "l-motor");
            command("reset");
            write(device.resolve("stop_action"), "brake");
            Runtime.getRuntime().addShutdownHook(new Thread(this::close));
        }

        private synchronized void command(String name) {
            if (closed) throw new IllegalStateException("Motorn är stängd");
            write(device.resolve("command"), name);
            direct = name.equals("run-direct");
        }

        public void setSpeed(int degreesPerSecond) {
            int max = Integer.parseInt(read(device.resolve("max_speed")));
            if (degreesPerSecond < 1 || degreesPerSecond > max) {
                throw new IllegalArgumentException("Välj 1–" + max + " grader per sekund");
            }
            speed = degreesPerSecond;
        }

        public void forward() {
            write(device.resolve("speed_sp"), speed);
            command("run-forever");
        }

        public void backward() {
            write(device.resolve("speed_sp"), -speed);
            command("run-forever");
        }

        public int position() {
            return Integer.parseInt(read(device.resolve("position")));
        }

        public void rotate(int degrees) {
            rotate(degrees, false);
        }

        public void rotate(int degrees, boolean immediateReturn) {
            if (degrees == 0) return;
            write(device.resolve("speed_sp"), speed);
            write(device.resolve("position_sp"), degrees);
            command("run-to-rel-pos");
            if (!immediateReturn) waitComplete();
        }

        public void waitComplete() {
            long lastFree = System.nanoTime();
            while (true) {
                String state = read(device.resolve("state"));
                if (!state.contains("running")) return;
                if (Ev3.stopped()) {
                    stop();
                    return;
                }
                // Tillåt en kort belastningstopp, men avbryt om motorn sitter fast.
                if (!state.contains("stalled")) {
                    lastFree = System.nanoTime();
                } else if (System.nanoTime() - lastFree >= 500_000_000L) {
                    stop();
                    throw new IllegalStateException("Motorn sitter fast");
                }
                pause(10);
            }
        }

        public synchronized void power(int percent) {
            if (closed) throw new IllegalStateException("Motorn är stängd");
            write(device.resolve("duty_cycle_sp"), percent);
            if (!direct) command("run-direct");
        }

        public void stop() {
            command("stop");
        }

        // Bromsa båda hjulen innan du väntar på att axlarna står stilla.
        public void waitUntilStopped() {
            long start = System.nanoTime();
            while (Integer.parseInt(read(device.resolve("speed"))) != 0) {
                if (System.nanoTime() - start >= 2_000_000_000L) {
                    throw new IllegalStateException("Motorn roterar fortfarande");
                }
                pause(10);
            }
        }

        @Override
        public synchronized void close() {
            if (closed) return;
            stop();
            closed = true;
        }
    }

    public static void pause(long millis) {
        try {
            Thread.sleep(millis);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException(e);
        }
    }

    public static void light(boolean red, boolean green) {
        for (String led : new String[]{"led0", "led1"}) {
            write(SYS.resolve("leds/" + led + ":red:brick-status/brightness"), red ? 255 : 0);
            write(SYS.resolve("leds/" + led + ":green:brick-status/brightness"), green ? 255 : 0);
        }
    }

    public static void beep() throws IOException, InterruptedException {
        new ProcessBuilder("beep").start().waitFor();
    }

    // EV3 har 32-bitars Linux. En input_event är 16 byte i little-endian-format.
    public static void waitForEnter() throws IOException {
        try (DataInputStream keys = new DataInputStream(new FileInputStream(
                "/dev/input/by-path/platform-gpio_keys-event"))) {
            byte[] event = new byte[16];
            do {
                keys.readFully(event);
            } while (event[8] != 1 || event[10] != 28 || event[12] != 0);
        }
    }

    private static volatile boolean stopped;

    public static void stopOnEnter() {
        Thread listener = new Thread(() -> {
            try {
                waitForEnter();
            } catch (IOException e) {
                e.printStackTrace();
            } finally {
                stopped = true;
            }
        });
        listener.setDaemon(true);
        listener.start();
    }

    public static boolean stopped() {
        return stopped;
    }
}
