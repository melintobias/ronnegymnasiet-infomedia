Uppgifterna ska skrivas i Java med Eclipse eller liknande IDE. Använd korrekta namnkonventioner (camelCase för variabler, PascalCase för klasser), importera nödvändiga bibliotek, och kommentera din kod enligt avsnitt 7. Testa programmen med olika indata för att verifiera.

#### **Uppgift 1: Hello World med utskrift (Baseras på avsnitt 3.1)**

Skapa en klass som heter HelloWorld. Programmet ska skriva ut texten "Hej Världen!" på skärmen med System.out.println(). Lägg till en kommentar högst upp i klassen som beskriver programmet (enligt avsnitt 7.1).

**Exempel på utskrift:**

Hej Världen!

**Tips:** Kom ihåg att avsluta instruktioner med semikolon och använd klamrar för main-metoden.

#### **Uppgift 2: Inmatning av namn och ålder med Scanner (Baseras på avsnitt 3.2 och 4)**

Skapa en klass som heter Personuppgifter. Använd Scanner för att läsa in användarens namn (som en String) och ålder (som en int). Skriv ut resultatet i formatet: "Namn: \[namn\], Ålder: \[ålder\] år". Importera java.util.Scanner och hantera inmatning med nextLine() och nextInt().

**Exempel på körning:**

Skriv in ditt namn:

Anna

Ange din ålder:

25

Namn: Anna, Ålder: 25 år

**Tips:** Följ exempel 3.2.1. Lägg till "luft" i koden för läsbarhet (avsnitt 7).

#### **Uppgift 3: Beräkna år till pension med dialogrutor (Baseras på avsnitt 3, 4.1 och 5)**

Skapa en klass som heter Pensionskalkyl. Använd JOptionPane för att läsa in användarens ålder som en sträng. Omvandla strängen till en int med Integer.parseInt(). Beräkna antal år kvar till pension (antag 65 år) och visa resultatet i en dialogruta. Importera javax.swing.JOptionPane.

**Exempel på körning:**

(Inmatningsruta: "Ange din ålder")

32

(Meddelanderuta: "Du har 33 år kvar till pension")

**Tips:** Se exempel 5.1.1 för typomvandling. Hantera att inmatning från dialogrutor alltid är strängar.

#### **Uppgift 4: Heltalsdivision och modulus (Baseras på avsnitt 6.1)**

Skapa en klass som heter HeltalsDivision. Läs in två heltal med Scanner. Beräkna kvoten (heltalsdivision) och resten (med modulus %). Skriv ut resultatet som "Kvot: \[kvot\], Rest: \[rest\]". Prova med olika tal för att förstå modulus, som i exempel 6.1.1.

**Exempel på körning:**

Mata in två heltal:

10 3

Kvot: 3, Rest: 1

**Tips:** Kom ihåg att heltalsdivision kapar decimaler. Använd variabler av typ int.

#### **Uppgift 5: Tidsomvandling med modulus (Baseras på avsnitt 6.1 och exempel 6.2.2)**

Skapa en klass som heter SekunderTillTid. Läs in ett antal sekunder (som int) med Scanner. Omvandla det till timmar, minuter och sekunder med hjälp av division och modulus (som i PDF:ens steg-för-steg-exempel). Skriv ut resultatet som "\[timmar\] timmar, \[minuter\] minuter, \[sekunder\] sekunder".

**Exempel på körning:**

Ange sekunder:

3661

1 timmar, 1 minuter, 1 sekunder

**Tips:** Använd 3600 sekunder per timme och 60 per minut. Kommentera varje steg i koden.

#### **Uppgift 6: Jämförpris med typomvandling (Baseras på avsnitt 5 och 6)**

Skapa en klass som heter JamforPris. Använd JOptionPane för att läsa in vikt (kg som sträng) och pris (kr som sträng). Omvandla till double med Double.parseDouble(). Beräkna pris per kg och visa i en dialogruta med två decimaler (tips: använd Math.round() om du vill, men det är valfritt). Hantera decimaler korrekt.

**Exempel på körning:**

Ange vikt (kg): 1.5

Ange pris (kr): 45

Jämförpris: 30.0 kr/kg

**Tips:** Se exempel 5.1.1. Använd double för att undvika heltalsdivision.

#### **Uppgift 7: Tecken och Unicode (Baseras på avsnitt 4.3 och 8)**

Skapa en klass som heter TeckenTest. Deklarera en char-variabel och tilldela den ett värde från Unicode-tabellen (t.ex. kod 65 för 'A'). Skriv ut tecknet. Ändra sedan till ett numeriskt värde (t.ex. 66 för 'B') och skriv ut igen. Lägg till en kommentar som förklarar att char lagrar heltal internt.

**Exempel på utskrift:**

Tecken: A

Tecken: B

**Tips:** Se exempel i avsnitt 4.3. Experimentera med specialtecken som '\n' eller Unicode-koder.

#### **Uppgift 8: Stränghantering och charAt (Baseras på avsnitt 4.4)**

Skapa en klass som heter NamnAnalys. Läs in ett fullständigt namn (t.ex. "Henrik Bygren") med Scanner. Slå ihop för- och efternamn till en ny sträng med formatet "Efternamn, Förnamn". Hämta det tredje tecknet med charAt(2) och skriv ut det. Använd + för att slå ihop strängar.

**Exempel på körning:**

Skriv in namn: Henrik Bygren

Bygren, Henrik

Tredje tecknet: n

**Tips:** Se exempel 4.4.1. Kom ihåg att positioner börjar på 0.

#### **Uppgift 9: Aritmetiska operationer med inkrement (Baseras på avsnitt 6.2)**

Skapa en klass som heter AritmetikTest. Deklarera en int-variabel med värdet 10. Använd operationer som +=, -=, \*=, /= och ++ för att förändra värdet stegvis. Skriv ut värdet efter varje operation. Kommentera vad varje operation gör.

**Exempel på utskrift:**

Startvärde: 10

Efter +=5: 15

Efter \*=2: 30

... (fortsätt tills alla operationer är testade)

**Tips:** Se tabellen i avsnitt 6.2. Använd System.out.println() för varje steg.

#### **Uppgift 10: Kombinerad uppgift – Prisberäkning med struktur (Baseras på alla avsnitt)**

Skapa en klass som heter ButiksKalkyl. Läs in produktnamn (String), vikt (double via Scanner) och pris (double). Beräkna pris per kg med division. Använd modulus för att beräkna hur många hela kg som går i vikten och resten. Visa allt i en strukturerad utskrift med kommentarer, indentering och luft i koden. Lägg till en klasskommentar högst upp.

**Exempel på körning:**

Produktnamn: Äpplen

Vikt (kg): 2.3

Pris (kr): 25

Pris per kg: 10.87 kr/kg

Hela kg: 2, Rest gram: 300

**Tips:** Kombinera typomvandling om behövs. Multiplicera resten med 1000 för gram.
