---
titel: Kursens upplägg och webbens grunder
kurs: webbutveckling-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [webbteknik, dns, http, git]
---

# Kursens upplägg och webbens grunder

_Webbutveckling 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Så arbetar du med kursens moment

1. Läs teorin och se filmerna som hör till momentet.
2. Gör teoriuppgifterna för att träna på att förklara begreppen med egna ord.
3. Gör och redovisa de praktiska uppgifterna. Använd responsen för att förbättra arbetet.
4. Följ kursplaneringen för projekt, redovisningar och begreppsprov.

## Så hämtar webbläsaren en sida

Webbläsaren är klienten. En webbserver tar emot klientens HTTP-begäran och svarar med exempelvis en HTML-sida. Om adressen slutar på ett snedstreck kan servern vara inställd på att skicka en standardfil som `index.html`. [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) och [Apaches dokumentation om DirectoryIndex](https://httpd.apache.org/docs/2.4/mod/mod_dir.html#directoryindex).

När du skriver `https://www.example.org/` behöver webbläsaren en IP-adress för värdnamnet. DNS kan ge svaret från cache eller fråga vidare. Vid en fullständig uppslagning hänvisar rotnamnservern vidare till servrarna för toppdomänen, som i sin tur kan hänvisa till domänens namnservrar. DNS-roten använder 13 namngivna rotserveridentiteter med många instanser runt om i världen. I DNS kan ett fullständigt domännamn skrivas med en avslutande punkt. Du behöver normalt inte skriva den i webbläsaren. [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034) och [rotserveroperatörernas karta](https://root-servers.org/).

IPv4 har färre möjliga adresser än IPv6. Två lokala nät kan använda samma privata IPv4-adresser. Routern kan låta flera enheter dela en publik IPv4-adress när de kommunicerar med internet. [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918), [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022) och [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200).

## Protokoll och portar

| Protokoll | Användning |
| --- | --- |
| [HTTP](https://www.rfc-editor.org/rfc/rfc9110.html) | Begäran och svar på webben. Standardporten är 80. |
| [HTTPS](https://www.rfc-editor.org/rfc/rfc9110.html) | HTTP skyddat med TLS. Standardporten är 443. |
| [FTP och FTPS](https://www.rfc-editor.org/rfc/rfc4217) | Filöverföring. FTPS använder TLS för att skydda anslutningen. |
| [SSH och SFTP](https://www.openssh.org/manual.html) | SSH ger åtkomst till exempelvis en fjärrterminal, vanligen på port 22. SFTP överför filer över SSH. |

Ett portnummer hjälper operativsystemet att leverera trafiken till rätt tjänst. I `http://localhost:5500/` anger `5500` vilket portnummer den lokala webbservern lyssnar på. Du kan utelämna portnumret när du använder protokollets standardport.

## Versionshantering med Git

Ett lokalt Git-repo sparar projektets historik. Du kan prova en ändring på en gren, skapa commits och sammanfoga grenen med huvudgrenen när ändringen är klar. [Pro Git](https://git-scm.com/book/en/v2).

![En gren utgår från en commit på huvudgrenen och sammanfogas med den efter tre nya commits.](../.img/01-introduktion/introduktion-till-webbutveckling-git-grenar.png)

Ett fjärrrepo kan delas av flera personer. Med `git push` överför du commits och med `git pull` hämtar och integrerar du ändringar i din lokala gren. GitHub, GitLab och Bitbucket är exempel på tjänster som kan lagra ett fjärrrepo.

![Två datorer kan skicka ändringar till samma fjärrrepo och hämta ändringar från det.](../.img/01-introduktion/introduktion-till-webbutveckling-git-fjarrrepo.png)

## Läs mer

### Dokument

- [Kursplaneringen](https://docs.google.com/document/u/0/d/1nGFOz_5gTD-VAEjxHffrnKcBFjA-5KzaTrPycLm3OdU/pub?pli=1) visar vad du ska arbeta med under varje moment.
- [Introduktion till webbutveckling](introduktion-till-webbutveckling.md) går igenom teknikerna och visar hur du skapar en första webbsida.
- [Introduktionsuppgifterna](uppgifter.md) låter dig förklara begreppen och prova dem i praktiken.
