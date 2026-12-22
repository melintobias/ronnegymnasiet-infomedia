# Agentinstruktioner

Följ [CONTRIBUTING.md](CONTRIBUTING.md). Bearbeta uppladdade dokument ett i taget. För varje dokument:

- Skriv koncis, grammatiskt korrekt svenska där informationen framgår tydligt.
- Följ [skrivreglernas företrädesordning](CONTRIBUTING.md#skrivregler) och kontrollera satsradning.
- Kontrollera att innehållet stämmer. Ange källor för icketriviala påståenden.
- Modernisera föråldrade uppgifter. Beskriv tidigare beteende i en fotnot när det är relevant eller nämns i materialet.
- Kod ska vara körbar (utom pseudokod) och följa moderna standarder. Är en standard för avancerad för målgruppen, förklara det i en fotnot och hänvisa till korrekt användning.
- Lägg till metadatablocket enligt CONTRIBUTING.md.
- Fråga användaren när något inte framgår av instruktionerna.

## Arbetskatalog
- Varje tråd arbetar i en egen worktree med en egen gren, även vid små ändringar. Huvudkatalogen används inte för ändringar.
- Saknar tråden en worktree skapar den en (`git worktree add -b <gren> <sökväg> origin/main`) innan den ändrar något. När ändringen är pushad tar den bort sin worktree och gren.
- Rör aldrig en annan tråds worktree, gren, stash eller ändringar som inte finns i någon commit. Hittar tråden ändringar som den inte själv har gjort arbetar den i fel katalog och ska byta till sin egen worktree, inte fråga om ändringarna.

## Kurstrådar
- Varje kurs har en egen tråd, worktree och gren med kursens slug.
- Föreslå en förkortning för varje nytt moment och vänta på användarens godkännande innan första commit. För in den i CONTRIBUTING.md.
- Föreslå nya värden för `typ` på samma sätt.
- Efter varje dokument: rebasa grenen på `origin/main`, kör kontrollerna och pusha från grenens worktree (`git push origin HEAD:main`).

## Push
- Kör [kontrollerna före push](CONTRIBUTING.md#kontroller-före-push) lokalt före varje push och före varje merge till `main`, även direkt till `main`. Rätta alla CSpell-fel först: felstavningar rättas, och korrekta ord läggs i ordlistan. Pusha aldrig när någon kontroll misslyckas, och kringgå dem aldrig med `--no-verify` eller liknande. Rätta felet eller fråga användaren.
