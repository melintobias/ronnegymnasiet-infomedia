# wu-1-calculator-app – startmall

Startmall till kalkylatorn i [Miniprojekt 3](../../miniprojekt-3.md). Mallen bygger på 💻 [Henrik Bygrens wu-1-calculator-app](https://github.com/ByHe/wu-1-calculator-app/tree/923b00889e8b648e9ea44472fd94e8b856b42054).

Du skriver din kod i `js/script.js` och `css/style.css`. Ändra inte `index.html`. Övriga filer behövs när kalkylatorn ska bli en installerbar webbapp (PWA).

## Kör mallen

Öppna mappen i VS Code och starta en lokal webbserver, till exempel med tillägget Live Server. Du kan också öppna `index.html` direkt i webbläsaren, men då fungerar inte service workern. Den kräver HTTPS eller `localhost`. 📖 [MDN om service workers](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API).

## Filer

- `index.html` innehåller displayen (`<output id="lcd">`) och tangentbordet (`<section id="keyBoard">`). Varje knapp har ett `id`, till exempel `b7` för siffran 7 och `add` för plus.
- `js/script.js` innehåller variabler och tomma funktioner att utgå från. Det är fritt att ändra och ta bort kod.
- `css/style.css` innehåller displayens stil och tomma regler att fylla i, till exempel med CSS Grid för tangentbordet.
- `manifest.json` beskriver appen för webbläsaren: namn, ikoner, färger och startadress.
- `sw.js` är en service worker som sparar appens filer i webbläsarens cache, så att appen fungerar utan nätverk. Den hämtar i första hand filerna från servern, så dina ändringar syns direkt när du laddar om sidan. Byt värdet på `cacheKey` när du lägger till eller tar bort filer i listan.
- `icons/` och `favicon.ico` är appens ikoner. `img/screenShot-1.png` visar appen i installationsdialogen.
- `font/` innehåller punktmatristypsnittet 🌐 [Doto](https://fonts.google.com/specimen/Doto) av Óliver Lalan. Det har licensen SIL Open Font License 1.1, som tillåter att typsnittet används, ändras och delas vidare; se `font/OFL.txt`.

## Publicera som PWA

1. Lägg upp projektet i ett repo på GitHub.
2. Aktivera GitHub Pages för repot. Sidan får adressen `https://<användarnamn>.github.io/<repo>/`, eller `https://<användarnamn>.github.io/` om repot heter `<användarnamn>.github.io`. 📖 [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site).
3. Öppna sidan i mobilen och välj att installera appen eller lägga till den på hemskärmen.

Sökvägarna i mallen är relativa, så appen fungerar med båda adresserna.

## Ändringar från originalet

- `index.html` har `lang="sv"` och läser in skriptet med `defer` i stället för att vänta på `window.onload`.
- Displayen är ett `output`-element i stället för ett inaktiverat `input`-element. `output` är avsett för resultat av beräkningar, och iOS-specifik CSS för inaktiverade fält behövs inte längre.
- Knapparna har `type="button"`, och stilen för CLEAR-knappen ligger i `style.css` i stället för i ett `style`-attribut.
- Skriptet använder `const`, `addEventListener()` och `closest("button")`, så att ett klick mellan knapparna inte tolkas som en knapptryckning. Variabeln `isComma` är deklarerad. Tidigare skapades den som en global variabel när `clearLCD()` kördes.
- Service workern registreras i `head` med en relativ sökväg. Tidigare låg registreringen efter `</body>`, där inget innehåll får stå.
- `sw.js` och `manifest.json` använder relativa sökvägar, så att appen även fungerar på `https://<användarnamn>.github.io/<repo>/`. Typsnittet och alla ikoner ligger i cachen, och svar från nätverket sparas bara när de lyckas. Originalet svarade först med den cachade filen och uppdaterade cachen i bakgrunden. Då visade sidan förra versionen av koden efter varje ändring. Nu hämtas filerna i första hand från servern, och cachen används bara utan nätverk.
- Originalets typsnitt Subway Ticker (K-Type) är ersatt av Doto. Subway Ticker är bara fritt för personligt bruk, och licensen säger inget om att dela filen vidare. Doto har en öppen licens och liknar en LED-display på samma sätt.
- Frågesträngar som `?v=1.1` är borttagna. Uppdateringar styrs i stället av `cacheKey` i `sw.js`.
- `apple-touch-icon-precomposed` är ersatt av `apple-touch-icon`. Startbilden för iOS och skriptet som hindrade länkar från att öppnas i Safari är borttagna, eftersom appen inte har några länkar.
- `manifest.json` har `id`, `lang` och `form_factor` för skärmbilden.
- Originalets README med tips om GitHub Pages, typsnitt och ikoner är ersatt av den här filen. `.gitignore`, som bara undantog mappen `.qodo`, är borttagen.
