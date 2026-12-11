# Kommunikation över internet

_Programmering 2 · Moment 10 · Kommunikation över internet_

Du skapar program som kommunicerar över nätverk med socketar, trådar och synkronisering. Momentet avslutas med ett enkelt multiplayerspel med en spelserver och flera klienter.

## Innehåll

- [Kommunikation över internet](kommunikation-over-internet.md) (genomgång)
- [Uppgifter i kommunikation över internet](uppgifter.md) (uppgift)
- [Förmågor och innehåll i kommunikation över internet](formagor-och-innehall.md) (bedömningsstöd)

## Läs mer

### Filmer

Filmerna visar originalets kod. Den reviderade koden i genomgången skiljer sig på några punkter, som genomgångens fotnoter beskriver.[^moment7]

- 🎞️ [Introduktion](https://youtu.be/5cSsYsjicGw) ger en översikt över momentet.
- 🎞️ [Socket del 1](https://youtu.be/-1K7J9m76V4) går igenom en enkel server och klient.
- 🎞️ [Socket del 2 och trådar](https://youtu.be/uIv3k2zY0xg) visar hur servern hanterar flera klienter med trådar.
- 🎞️ [Enkel chatt och synchronized](https://youtu.be/j217TWKA-mQ) bygger chattservern och förklarar synkronisering.
- 🎞️ [Synchronized i praktiken och volatile](https://youtu.be/Pz9n1gTb9P8) visar synkronisering i chattservern och nyckelordet `volatile`.
- 🎞️ [Undantag](https://youtu.be/D7yKw9MQjRM) går igenom undantag, `throw`, `throws` och `finally`.

#### Multiplayerspel med spelserver och klient

- 🎞️ [Introduktion till spelservern](https://youtu.be/nnasz83WEM4) beskriver vad servern ska kunna och protokollet.
- 🎞️ [Klasserna GameServer och Player](https://youtu.be/ln_z_LuPH2Y) går igenom serverns startklass och spelarmodellen.
- 🎞️ [Klassen PlayerThread](https://youtu.be/oDs6HBztPCM) visar tråden som kommunicerar med en klient.
- 🎞️ [Introduktion till spelet och klienten](https://youtu.be/gobSTimcuRE) beskriver klientens struktur.
- 🎞️ [GameFrame, vy](https://youtu.be/Hkx75Tb39xE) går igenom spelfönstret.
- 🎞️ [Player och Communicator, modell](https://youtu.be/GlodCfWpJK0) går igenom spelarna och kommunikationen med servern.
- 🎞️ [GameController, styrenhet](https://youtu.be/mp1feRN_j58) går igenom spelloopen och kommandona från servern.

### Kod och filer

- 💻 [Ekoserver och klient](kod/eko/) är den första enkla servern och klienten.
- 💻 [Chatt](kod/chatt/) innehåller den flertrådade chattservern och chattklienten.
- 💻 [Spelserver](kod/spelserver/) och 💻 [spelklient](kod/spelklient/) innehåller multiplayerspelet.[^jar]
- 💻 [Stomme till en grafisk chattklient](kod/chattklient/ChatClient.java) hör till uppgift 4.

### Externa resurser

- 📖 [Oracles handledning om socketar](https://docs.oracle.com/javase/tutorial/networking/sockets/index.html) beskriver klient och server med `Socket` och `ServerSocket`.
- 📖 [Oracles handledning om trådar och samtidighet](https://docs.oracle.com/javase/tutorial/essential/concurrency/index.html) går igenom trådar, `synchronized` och `volatile`.

[^moment7]: Filmerna om socketar, trådar och undantag spelades in när innehållet var moment 7 i kursen.

[^jar]: Originalet hade en kompilerad klient, `GameClient.jar`, att testa servern med. Kompilera och kör i stället klienten i 💻 [`kod/spelklient`](kod/spelklient/).
