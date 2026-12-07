---
titel: VPN-åtkomst till EDT-nätet
kurs: webbserverprogrammering-1
moment: introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [vpn, openvpn, nätverk, te3inf]
---

# VPN-åtkomst till EDT-nätet

_Webbserverprogrammering 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

För att nå skolans EDT-nät hemifrån behöver du ett VPN-konto. Du får inloggningsuppgifter och en konfigurationsfil som slutar på `.ovpn`. Filen innehåller certifikatet som anslutningen använder.[^ovpn]

## Inloggningsuppgifter

- **Användarnamn:** `08XXXX`
- **Lösenord:** skickas av läraren
- **Din server:** `172.17.50.1xx`

Spara `.ovpn`-filen på ett säkert ställe på datorn. Du behöver den när du skapar anslutningen.

## Manjaro

1. Öppna **Systeminställningar** och välj **Nätverk → Anslutningar**.
2. Klicka på **+** längst ned till höger för att lägga till en ny anslutning.
3. Välj **Importera VPN-anslutning…** längst ned i listan och klicka på **Skapa**. Välj sedan din `.ovpn`-fil.

   ![Dialogrutan Välj en anslutningstyp med alternativet Importera VPN-anslutning markerat längst ned.](../img/introduktion/vpn-klient-importera.png)

   Saknas OpenVPN bland anslutningstyperna installerar du stödet för NetworkManager:[^nm-openvpn]

   ```sh
   sudo pacman -S networkmanager-openvpn
   ```

4. Klicka på den nya anslutningen och skriv in ditt användarnamn och lösenord.
5. Aktivera VPN-anslutningen i nätverksmenyn i aktivitetsfältet.

## Windows

1. Installera [OpenVPN Connect](https://openvpn.net/client/).
2. Starta OpenVPN Connect från Start-menyn. Stäng introduktionen om den visas.
3. Välj **Upload File** under **Import Profile** och välj din `.ovpn`-fil.[^macos]
4. Skriv in ditt användarnamn. Kryssa i **Save password** och skriv in lösenordet.
5. Klicka på **Connect**.

## Testa anslutningen

Anslut till din server med ssh, se [Anslut till webbservern med ssh](https://docs.google.com/document/d/1FYeMGNACifHVC1H9xRpesCg5G9LpDKxDWwqnt8hnwbk/edit?usp=sharing).[^fjarrskrivbord]

För att testa hemifrån-anslutningen i skolan måste du vara uppkopplad mot ett annat nät än EDT, till exempel genom att dela internet från mobilen. Tänk på att det drar mobildata.

[^ovpn]: En `.ovpn`-fil är en OpenVPN-profil. Samma fil fungerar i både Windows, macOS och Linux. Se [OpenVPN Connect](https://openvpn.net/client/).

[^nm-openvpn]: Se paketet [networkmanager-openvpn](https://archlinux.org/packages/extra/x86_64/networkmanager-openvpn/).

[^macos]: OpenVPN Connect finns även för macOS och fungerar på samma sätt. Programmets knappar kan ha andra namn i olika versioner.

[^fjarrskrivbord]: Tidigare testades anslutningen med appen Microsoft Remote Desktop, som ersatts av [Windows App](https://learn.microsoft.com/en-us/windows-app/overview).
