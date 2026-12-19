/**
 * Statistik över poängen i ett spel.
 * Klassen innehåller fel som du ska hitta och rätta i uppgift 8.
 */
public final class ScoreStatistics {
    private ScoreStatistics() {
    }

    /**
     * Räknar ut medelpoängen.
     *
     * @param scores poängen, minst ett värde
     * @return medelvärdet med decimaler
     */
    public static double getAverage(int[] scores) {
        long sum = 0;
        for (int score : scores) {
            sum += score;
        }
        return sum / scores.length;
    }

    /**
     * Hittar den högsta poängen.
     *
     * @param scores poängen, minst ett värde
     * @return den högsta poängen
     */
    public static int getHighest(int[] scores) {
        int highest = scores[0];
        for (int i = 1; i <= scores.length; i++) {
            if (scores[i] > highest) {
                highest = scores[i];
            }
        }
        return highest;
    }

    public static void main(String[] args) {
        int[] scores = {7, 10, 4, 9};
        System.out.println("Medel: " + getAverage(scores));
        System.out.println("Högst: " + getHighest(scores));
    }
}
