---
titel: GitHub med SSH-nycklar
kurs: extra
moment: git
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [git, github, ssh]
---

# GitHub med SSH-nycklar

_Extra · Git, Gitea och GitHub · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Med en SSH-nyckel kan datorn ansluta till GitHub utan att du loggar in varje gång. Du skapar ett nyckelpar: en privat nyckel som stannar på datorn och en publik nyckel som du lägger in på GitHub. Gör stegen en gång för varje dator du använder. 📖 [GitHub om SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/about-ssh).

Skriv kommandona i Bash: terminalen i Linux och macOS eller Git Bash i Windows. Git Bash följer med Git for Windows.

## Skapa en SSH-nyckel

1. Skapa nyckeln. Byt ut e-postadressen mot din egen:

   ```bash
   ssh-keygen -t ecdsa -b 384 -C "din.adress@example.com"
   ```

2. Tryck på Enter för att spara nyckeln på standardplatsen `~/.ssh/id_ecdsa`. Katalogen `.ssh` i hemkatalogen skapas om den saknas.

3. Ange en lösenfras och upprepa den, eller tryck på Enter två gånger för att hoppa över den. En lösenfras skyddar nyckeln om någon kommer åt din dator.[^agent]

   Utskriften ser ungefär ut så här:

   ```text
   Generating public/private ecdsa key pair.
   Enter file in which to save the key (/home/elev/.ssh/id_ecdsa):
   Enter passphrase (empty for no passphrase):
   Enter same passphrase again:
   Your identification has been saved in /home/elev/.ssh/id_ecdsa
   Your public key has been saved in /home/elev/.ssh/id_ecdsa.pub
   The key fingerprint is:
   SHA256:3qV62QaBDeL7G0EetmYZfLDDfJfsrdSDM4QimUr5EMk din.adress@example.com
   ```

   `id_ecdsa` är den privata nyckeln, som du aldrig delar. `id_ecdsa.pub` är den publika nyckeln, som du lägger in på GitHub.[^rsa]

📖 [GitHub om att skapa en SSH-nyckel](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent).

## Ange vilken nyckel som ska användas

Skapa eller öppna filen `config` i katalogen `.ssh`:

```bash
nano ~/.ssh/config
```

Skriv in raderna nedan. Om din nyckel har ett annat filnamn ändrar du raden `IdentityFile`.

```text
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ecdsa
  IdentitiesOnly yes
```

Spara med Ctrl+O och Enter och stäng nano med Ctrl+X. Inställningarna gör att SSH bara använder den angivna nyckeln mot GitHub. Det behövs särskilt om du har flera nycklar eller har gett nyckeln ett eget namn. 📖 [ssh_config](https://man.openbsd.org/ssh_config).

## Lägg in nyckeln på GitHub

1. Kopiera den publika nyckeln:

   | System | Kommando |
   | --- | --- |
   | Windows (Git Bash) | `clip < ~/.ssh/id_ecdsa.pub` |
   | macOS | `pbcopy < ~/.ssh/id_ecdsa.pub` |
   | Linux | Kör `cat ~/.ssh/id_ecdsa.pub`. Markera raden och kopiera med Ctrl+Shift+C. |

   Nyckeln är en enda rad som börjar med `ecdsa-sha2-nistp384` och slutar med din e-postadress.

2. Gå till GitHub. Klicka på din profilbild uppe till höger och välj **Settings**.
3. Välj **SSH and GPG keys** under **Access** i menyn till vänster och klicka på **New SSH key**.
4. Skriv i **Title** vilken dator nyckeln hör till, till exempel *Bärbar skoldator*. Låt **Key type** vara *Authentication Key* och klistra in nyckeln i **Key**.
5. Klicka på **Add SSH key**. GitHub kan be dig bekräfta med ditt lösenord.

   ![GitHubs formulär Add new SSH Key med titeln Bärbar skoldator, nyckeltypen Authentication Key och en publik ECDSA-nyckel i fältet Key.](../.img/git/github-med-ssh-nycklar-ny-nyckel.png)

📖 [GitHub om att lägga till en SSH-nyckel](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account).

## Testa anslutningen

```bash
ssh -T git@github.com
```

Första gången frågar SSH om du litar på servern och visar dess fingeravtryck. Jämför det med 📖 [GitHubs fingeravtryck](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints) och svara `yes`. Om allt fungerar svarar GitHub:

```text
Hi användarnamn! You've successfully authenticated, but GitHub does not provide shell access.
```

📖 [GitHub om att testa anslutningen](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection).

## Koppla ett projekt till GitHub

1. Skapa ett nytt, tomt repo på GitHub. Lägg inte till README, `.gitignore` eller licens.
2. Välj **SSH** på sidan *Quick setup* och kopiera repots adress.

   ![Sidan Quick setup på GitHub där SSH är valt och adressen git@github.com:ByHe/xxx.git visas bredvid en kopieringsknapp.](../.img/git/github-med-ssh-nycklar-ssh-adress.png)

3. Öppna terminalen i projektets katalog och skriv kommandona nedan. Byt ut adressen mot den du kopierade.

   ```bash
   git init
   git add .
   git commit -m "Första versionen"
   git branch -M main
   git remote add origin git@github.com:användarnamn/repo.git
   git push -u origin main
   ```

   `git branch -M main` ser till att grenen heter `main`.[^main] 📖 [GitHub om att lägga till ett lokalt projekt](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github).

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för gruppen finns under [`Läs mer`](README.md#läs-mer) i gruppens `README.md`.

### Externa resurser

- 📖 [GitHub om SSH-felsökning](https://docs.github.com/en/authentication/troubleshooting-ssh) går igenom vanliga fel, till exempel *Permission denied (publickey)*.

[^agent]: Med lösenfras behöver du skriva den när nyckeln används. En ssh-agent kan komma ihåg lösenfrasen så att du bara anger den en gång per inloggning; se 📖 [GitHub om lösenfraser](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/working-with-ssh-key-passphrases).
[^rsa]: GitHubs guide anger ECDSA-nycklar med kurvan P-384 och `ssh-keygen -t rsa -b 4096` för system som saknar stöd för ECDSA. Äldre guider skapar RSA-nycklar med `ssh-keygen -t rsa`. Tidigare använde den här guiden Ed25519-nycklar (`ssh-keygen -t ed25519`). GitHub tar fortfarande emot dem. Se 📖 [GitHub om att skapa en SSH-nyckel](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent) och 📖 [GitHub om befintliga SSH-nycklar](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/checking-for-existing-ssh-keys).
[^main]: Git döper fortfarande den första grenen till `master` om inget annat är inställt, medan GitHub använder `main` för nya repon sedan oktober 2020. Se 📖 [git init](https://git-scm.com/docs/git-init) och 🌐 [GitHub Changelog](https://github.blog/changelog/2020-10-01-the-default-branch-for-newly-created-repositories-is-now-main/).
