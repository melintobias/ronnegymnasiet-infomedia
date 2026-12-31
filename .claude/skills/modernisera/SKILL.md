---
name: modernisera
description: Granska och modernisera befintligt material och öppna en PR per moment. Argument: kursslugs att begränsa till (standard: alla kurser).
disable-model-invocation: true
---

# Modernisera

Granskar färdigbearbetat material mot projektets regler och samlar ändringarna i en PR per moment.

## Steg

1. **Förutsättningar.** Kör `git fetch origin`. Lokala `main` ska vara lika med `origin/main`. Är den före: fråga användaren om ändringarna ska in via en pull request innan du fortsätter. Klart när `main` och `origin/main` pekar på samma commit.
2. **Omfång.** Lista kurser (argumenten, annars alla kursmappar) och deras moment på `origin/main`. Hoppa över dokument utan YAML-frontmatter; de är under bearbetning i en kurstråd.
3. **Subagenter.** Starta en subagent per kurs, parallellt, med `isolation: "worktree"`. Ge varje subagent kursens slug, scope och avsnittet [Subagent](#subagent) nedan. Klart när varje subagent har rapporterat.
4. **Rapport.** Länka alla skapade eller uppdaterade PR:er och ge användaren en lista: moment, PR-länk, antal ändrade dokument, punkter som kräver användarens bedömning.

## Subagent

För varje moment i kursen, ett i taget:

1. **Gren.** Finns en öppen PR för momentet (`gh pr list --head modernisera/<kurs>/<moment> --state open`): checka ut grenen och rebasa den på `origin/main`. Åtgärda konflikter och olösta granskningskommentarer. Annars: skapa grenen `modernisera/<kurs>/<moment>` från `origin/main`.
2. **Granskning.** Gå igenom momentets dokument ett i taget och tillämpa varje kontroll i [Kontroller](#kontroller). Rätta det som är fel och committa per dokument enligt CONTRIBUTING.md. Klart när varje kontroll är tillämpad på varje dokument.
3. **PR.** Inga nya commits och ingen öppen PR: gå vidare till nästa moment. Annars: pusha (`--force-with-lease` efter rebase) och skapa eller uppdatera PR:en mot `main`.
   - Titel: `docs(<scope>,<moment>): modernisera <moment>`.
   - Beskrivning: ändringar per dokument med källor, och punkter som kräver användarens bedömning.

Rapportera PR-länk och bedömningspunkter per moment.

## Kontroller

- **Instruktioner.** Varje punkt i [AGENTS.md](../../../AGENTS.md): språk, sakriktighet med källor, aktualitet, kod.
- **Kod.** Kör varje körbart kodexempel och formatera med områdets verktyg. Kod som inte går att köra är ett fel.
- **Länkar.** Hämta varje extern länk. Död eller omdirigerad till annat innehåll: ersätt med aktuell källa eller arkiverad version. Kontrollera att källan fortfarande stöder påståendet.
- **Interna referenser.** Varje relativ länk och ankare pekar på en befintlig fil eller rubrik.
- **Metadata.** Blocket följer CONTRIBUTING.md: fälten finns, `kurs` och `moment` motsvarar mapparna, `typ` är ett tillåtet värde, uppgifterna upprepas inte under huvudrubriken.
- **Läs mer.** Avsnittet följer CONTRIBUTING.md. Länkar till material som migrerats till repot görs relativa.
- **Terminologi.** Samma begrepp heter samma sak i hela kursen.
