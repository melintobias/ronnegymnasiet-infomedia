# Bidra

## Konventioner

- Dokument skrivs i Markdown.
- Mappnamn är slugs med gemener, utan mellanslag och å/ä/ö.
- Filreferenser är relativa, om inte annat anges.
- Kod formateras med områdets standardverktyg, t.ex. Prettier (frontend) och Ruff (Python).

## Nytt dokument

Varje dokument läggs till i tre commits:

1. `docs`: originalfilen, oförändrad.
2. `chore`: råkonvertering till Markdown som ersätter originalet:
   `pandoc <original> -t gfm --wrap=none -o <dokument>.md`
3. `docs`: bearbetad version.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) på svenska, med scope `kurs,moment`:

```
docs(webutv1,html): modernisera introduktion till HTML
```

Kursnivån skrivs direkt efter förkortningen.

| Kurs                    | Förkortning |
| ----------------------- | ----------- |
| Programmering           | `prog`      |
| Webbserverprogrammering | `websrv`    |
| Webbutveckling          | `webutv`    |

Momentförkortningar läggs till här när de bestäms.
