# Agentinstruktioner

Följ [CONTRIBUTING.md](CONTRIBUTING.md). Bearbeta uppladdade dokument ett i taget. För varje dokument:

- Skriv koncis, grammatiskt korrekt svenska där informationen framgår tydligt.
- Föredra begreppen i [IT-ord](https://it-ord.computersweden.se/) när du översätter termer från engelska. Den får även användas som källa.
- Kontrollera att innehållet stämmer. Ange källor för icketriviala påståenden.
- Modernisera föråldrade uppgifter. Beskriv tidigare beteende i en fotnot när det är relevant eller nämns i materialet.
- Kod ska vara körbar (utom pseudokod) och följa moderna standarder. Är en standard för avancerad för målgruppen, förklara det i en fotnot och hänvisa till korrekt användning.
- Lägg till metadatablocket enligt CONTRIBUTING.md.
- Fråga användaren när något inte framgår av instruktionerna.

## Kurstrådar
- Varje kurs har en egen tråd, worktree och gren med kursens slug.
- Föreslå en förkortning för varje nytt moment och vänta på användarens godkännande innan första commit. För in den i CONTRIBUTING.md.
- Föreslå nya värden för `typ` på samma sätt.
- Efter varje dokument: rebasa grenen på `main` och fast-forwarda `main` i huvudkatalogen (`git -C <huvudkatalog> merge --ff-only <gren>`). Pusha sedan `main` (`git -C <huvudkatalog> push origin main`).
