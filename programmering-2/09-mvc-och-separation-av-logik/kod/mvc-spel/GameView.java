import java.awt.Canvas;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Graphics2D;
import java.awt.event.KeyListener;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.awt.image.BufferStrategy;
import java.util.Collection;
import java.util.List;

import javax.swing.JFrame;

import se.egy.graphics.Drawable;

public class GameView {
    private final JFrame window;
    private final Canvas canvas;
    private final BufferStrategy buffers;
    private volatile boolean closeRequested;

    public GameView(int width, int height, String title) {
        canvas = new Canvas();
        canvas.setPreferredSize(new Dimension(width, height));
        canvas.setIgnoreRepaint(true);

        window = new JFrame(title);
        window.add(canvas);
        window.setResizable(false);
        window.setDefaultCloseOperation(JFrame.DO_NOTHING_ON_CLOSE);
        window.addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent event) {
                closeRequested = true;
            }
        });
        window.pack();
        window.setLocationRelativeTo(null);
        window.setVisible(true);

        canvas.createBufferStrategy(2);
        buffers = canvas.getBufferStrategy();
    }

    public void setKeyListener(KeyListener listener) {
        canvas.addKeyListener(listener);
        canvas.requestFocusInWindow();
    }

    public boolean isCloseRequested() {
        return closeRequested;
    }

    public void close() {
        buffers.dispose();
        window.dispose();
    }

    public void render(Drawable figure) {
        render(List.of(figure));
    }

    public void render(Drawable[] figures) {
        render(List.of(figures));
    }

    public void render(Collection<? extends Drawable> figures) {
        do {
            do {
                Graphics2D graphics = (Graphics2D) buffers.getDrawGraphics();
                try {
                    graphics.setColor(Color.BLACK);
                    graphics.fillRect(0, 0, canvas.getWidth(), canvas.getHeight());
                    for (Drawable figure : figures) {
                        figure.draw(graphics);
                    }
                } finally {
                    graphics.dispose();
                }
            } while (buffers.contentsRestored() && !closeRequested);

            if (!closeRequested) {
                buffers.show();
            }
        } while (buffers.contentsLost() && !closeRequested);
    }
}
