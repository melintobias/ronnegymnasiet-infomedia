---
titel: VPN-åtkomst till EDT-nätet
kurs: webbserverprogrammering-1
moment: 00-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [vpn, openvpn, nätverk, te3inf]
licens: CC-BY-NC-SA-4.0
---
# VPN-åtkomst till EDT-nätet
_Webbserverprogrammering 1 · Moment 0 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

För att nå skolans EDT-nät hemifrån behöver du ett VPN-konto. Du får inloggningsuppgifter och en OpenVPN-profil som slutar på `.ovpn`. Certifikat och nycklar kan ligga i filen eller i separata filer som profilen hänvisar till.[^ovpn]

## Inloggningsuppgifter
- **Användarnamn:** `08XXXX`
- **Lösenord:** skickas av läraren
- **Din server:** `172.17.50.1xx`

Spara `.ovpn`-filen på ett säkert ställe på datorn. Du behöver den när du skapar anslutningen.

## Manjaro

Stegen följer skrivbordsmiljön i skärmbilden. Andra skrivbordsmiljöer kan ha andra menyer för NetworkManager.

1. Öppna **Systeminställningar** och välj **Nätverk → Anslutningar**.
2. Klicka på **+** längst ned till höger för att lägga till en ny anslutning.
3. Välj **Importera VPN-anslutning…** längst ned i listan och klicka på **Skapa**. Välj sedan din `.ovpn`-fil.

   ![Dialogrutan Välj en anslutningstyp med alternativet Importera VPN-anslutning markerat längst ned.](../../.img/00-introduktion/vpn-klient-importera.png)

   Saknas OpenVPN bland anslutningstyperna installerar du stödet för NetworkManager:[^nm-openvpn]

   ```sh
   sudo pacman -S networkmanager-openvpn
   ```

4. Klicka på den nya anslutningen och skriv in ditt användarnamn och lösenord.
5. Aktivera VPN-anslutningen i nätverksmenyn i aktivitetsfältet.

## Windows
1. Installera 🌐 [OpenVPN Connect](https://openvpn.net/client/).
2. Starta OpenVPN Connect från Start-menyn. Stäng introduktionen om den visas.
3. Välj **Upload File** under **Import Profile** och välj din `.ovpn`-fil.[^macos]
4. Bekräfta importen om klienten ber dig om det.
5. Skriv in användarnamn och lösenord och klicka på **Connect**. På din egen dator kan du välja **Save password** om du vill spara lösenordet.

## Testa anslutningen
Anslut till din server med ssh; se [Anslut till webbservern med ssh](webbserver-konfiguration.md#anslut-till-webbservern-med-ssh).[^fjarrskrivbord]

För att testa hemifrån-anslutningen i skolan måste du vara uppkopplad mot ett annat nät än EDT, till exempel genom att dela internet från mobilen. Tänk på att det drar mobildata.

[^ovpn]: Vilka profiler en klient kan använda beror på klienten och profilens inställningar. 🌐 [OpenVPN Connect om profilimport](https://openvpn.net/connect-docs/import-profile/).

[^nm-openvpn]: Se paketet 🌐 [networkmanager-openvpn](https://archlinux.org/packages/extra/x86_64/networkmanager-openvpn/). Frivillig fördjupning: pacman är pakethanteraren i Manjaro och Arch Linux och installerar program för hela systemet. Manjaros grafiska programhanterare Pamac använder samma paketkällor och kan även hämta program från 📖⭐ [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), där användare delar byggskript. Andra system har egna pakethanterare, till exempel apt i Debian och Ubuntu, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. 🌐⭐ [Flatpak](https://flatpak.org/) installerar program som fungerar i de flesta Linuxdistributioner. Se 📖⭐ [pacman i Arch-wikin](https://wiki.archlinux.org/title/Pacman).

[^macos]: OpenVPN Connect finns även för macOS och fungerar på samma sätt. Programmets knappar kan ha andra namn i olika versioner.

[^fjarrskrivbord]: Tidigare testades anslutningen med appen Microsoft Remote Desktop, som ersatts av 📖 [Windows App](https://learn.microsoft.com/en-us/windows-app/overview).
