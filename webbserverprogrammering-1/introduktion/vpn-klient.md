**VPN åtkomst hemifrån till nätverket på EDT**

För att få åtkomst till EDT nätverket i skolan så behöver du ett VPN konto.\
Du kommer att få inloggningsuppgifter och ett certifikat (en speciell fil).

**Inloggningsuppgifter till VPN**

Användarnamn: 08XXXX

Lösen: skickas av lärare

IP-server: 172.17.50.1xx

**Manjaro**

- Spara ditt vpn-certifikat på ett säkert ställe på datorn. Du skall senare länka certifikatet till vpn-anslutningen.

- Öppna Systeminställningar och välj till vänster "*Nätverk/Anslutningar*" och klicka på **+** knappen ner till höger, "Lägg till ny anslutning".\
  ![](../img/introduktion/vpn-klient-1.png)

- Välj "Importera VPN-anslutning…", markerat i bilden nedan.

  Klicka på "Skapa". Leta därefter upp vpn-certifikatet och godkänn.\
  ![](../img/introduktion/vpn-klient-2.png)

- Klicka på den nya anslutningen och skriv in användarnamn och lösenord som bilden visar.\
  ![](../img/introduktion/vpn-klient-3.png)

- VPN-anslutningen aktiveras via fönstret för nätverk. Markerad i bilden nedan.\
  ![](../img/introduktion/vpn-klient-3.png)

**Windows**

Installera openvpn, länken nedan**.**

[<u>https://openvpn.net/client-connect-vpn-for-windows/</u>](https://openvpn.net/client-connect-vpn-for-windows/)

Efter installationen så hittar du en mapp i Finder under Program som heter OpenVPN Connect.\
Inne i den mappen så startar du OpenVPN Connect.

Då startar Onboard Tour.

Du kan stänga den.

När du sen får upp Import Profile så väljer du FILE (uppe till höger)\
Droppa den filen som du fick skickat till dig av mig här som slutar på OVPN (Viscosity fil) Samma fil används till både Mac och Windows om du väljer detta program som VPN klient..

Skriv in ditt användarnamn som du fick

Kryssa för rutan Save Password och skriv i lösenordet du fick

Klicka sen på Add längst uppe till höger

Prova sen att ansluta

För att se så allt fungerar så ska du nu kunna komma åt din server via Microsoft Remote Desktop Appen.\
\
Om du sitter i skolan så kan du testa genom att inte vara ansluten med WiFi till EDT utan ett annat nät. Har du inte åtkomst till något annat WiFi så kan du kanske dela din mobiltelefon och ansluta via det mobila nätverket. Tänk då på att du gör av med Data från ditt mobilabonnemang så håll inte på för länge.
