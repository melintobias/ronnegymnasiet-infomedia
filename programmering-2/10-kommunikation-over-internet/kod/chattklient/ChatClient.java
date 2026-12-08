import java.awt.BorderLayout;
import java.awt.FlowLayout;

import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTextArea;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;
import javax.swing.border.EmptyBorder;

public final class ChatClient extends JFrame {
    private JTextField txtFieldMsg;
    private JTextArea txtAreaMsgLog;

    public ChatClient() {
        setTitle("Chatt");
        setResizable(false);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setBounds(100, 100, 450, 300);

        JPanel contentPane = new JPanel(new BorderLayout());
        contentPane.setBorder(new EmptyBorder(5, 5, 5, 5));
        setContentPane(contentPane);

        JPanel panelMsg = new JPanel(new FlowLayout(FlowLayout.LEFT));
        contentPane.add(panelMsg, BorderLayout.SOUTH);

        panelMsg.add(new JLabel("Meddelande"));

        txtFieldMsg = new JTextField(20);
        panelMsg.add(txtFieldMsg);

        JButton btnSend = new JButton("Skicka");
        btnSend.addActionListener(e -> {
            // Här skriver du koden för knappen
        });
        panelMsg.add(btnSend);

        txtAreaMsgLog = new JTextArea();
        txtAreaMsgLog.setEditable(false);
        contentPane.add(new JScrollPane(txtAreaMsgLog), BorderLayout.CENTER);
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new ChatClient().setVisible(true));
    }
}
