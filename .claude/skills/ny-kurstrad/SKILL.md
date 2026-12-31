---
name: ny-kurstrad
description: Starta en kurstråd i T3 Code för en ny kurs i ronnegymnasiet-infomedia. Använd när användaren vill börja arbeta med en ny kurs eller be om en tråd per kurs.
---

# Ny kurstråd

Varje kurs har en egen T3-tråd i en egen worktree. Upprepa stegen för varje kurs.

1. **Kurs.** Bestäm kursens slug (`webbutveckling-2`) och scope (`webutv2`) enligt [CONTRIBUTING.md](../../../CONTRIBUTING.md). Saknas kursen i förkortningstabellen: föreslå en förkortning, vänta på användarens godkännande och för in den i tabellen med en `docs`-commit via en pull request. Finns redan en tråd för kursen: hänvisa till den och avsluta. Klart när slug och scope är fastställda och en eventuell ny förkortning finns på `origin/main`.
2. **Tråd.** Starta tråden med `t3_thread_launch`:
   - `title`: kursens namn, t.ex. `Webbutveckling 2`.
   - `workspaceStrategy`: `{"type": "worktree", "branch": "<slug>", "baseRef": "origin/main", "startFromOrigin": true}`. Tråden arbetar bara i sin worktree och pushar därifrån.
   - `message`: mallen nedan.
3. **Rapport.** Ge användaren trådens `link`.

## Mall

```markdown
Du är kurstråden för **<Kursnamn>** i repot ronnegymnasiet-infomedia.

- Kursmapp: `<slug>/`. Commit-scope: `<scope>,<moment>`.
- Grenen `<slug>` i en egen worktree. Arbeta bara där och pusha därifrån enligt `AGENTS.md`. Rör aldrig huvudkatalogen.
- Följ `AGENTS.md` och `CONTRIBUTING.md`.
- Jag matar dig successivt med material och anger momentet. Hantera det självständigt. Du får starta subagenter, t.ex. för att testa och granska kod, men bearbeta dokumenten ett i taget.

Inget material ännu. Läs instruktionerna, bekräfta kort att du är redo och vänta på material.
```
