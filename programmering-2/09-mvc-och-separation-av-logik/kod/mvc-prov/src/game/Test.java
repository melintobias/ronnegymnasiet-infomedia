package game;

import java.awt.Image;
import java.util.ArrayList;

import javax.swing.ImageIcon;

import game.model.Entity;
import se.egy.graphics.GameScreen;

public class Test {
    public static void main(String[] args) throws InterruptedException {
        // Skapar spelfönstret. Använd false vid test!
        GameScreen gs = new GameScreen("TEST", 800, 600, false);

        // Läser in två bilder från resursmappen
        Image imgPlayer = new ImageIcon(Test.class.getResource("/playerImg.png")).getImage();
        Image imgGhost = new ImageIcon(Test.class.getResource("/ghostImg.png")).getImage();

        // Skapar två instanser av klassen Entity
        Entity player = new Entity(imgPlayer, 300, 222, 40);
        Entity ghost = new Entity(imgGhost, 500, 322, 40);

        // Lista med de Entity som ska ritas på skärmen
        ArrayList<Entity> entityList = new ArrayList<>();
        entityList.add(player);
        entityList.add(ghost);

        gs.render(entityList);

        // Kort paus så att du hinner se förflyttningen
        Thread.sleep(2000);

        player.setDirectionX(1);
        ghost.setDirectionY(-1);

        // Flyttar figurerna motsvarande en sekund (deltaTime i nanosekunder)
        player.move(1_000_000_000);
        ghost.move(1_000_000_000);

        gs.render(entityList);
    }
}
