---
titel: Uppgifter i Mer säkerhet
kurs: webbserverprogrammering-1
moment: 04-sakerhet
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [php, säkerhet, xss, csrf, lfi, lösenord, sessioner]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i Mer säkerhet

_Webbserverprogrammering 1 · Moment 4 · Mer säkerhet · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Mer säkerhet](sakerhet.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vad är en XSS-attack, och hur kan du enkelt försvåra den?
2. Varför ska känsliga filer ligga utanför webbroten?
3. Varför ska du kontrollera data från formulär och länkar?
4. Varför bör du använda `PASSWORD_DEFAULT` när du använder funktionen `password_hash()`?
5. Ge exempel på hur du kan försvåra sessionskapning.
6. Vad är TLS, och hur hänger det ihop med SSL och HTTPS?
7. Beskriv kortfattat attackmetoderna
   1. XSS
   2. CSRF
   3. LFI.

## Praktiska uppgifter

### Uppgift 1

Skapa en enkel inloggning med ett hashat lösenord. Lägg hashen i en PHP-fil utanför webbroten. Utgå gärna från en webbplats från ett tidigare moment.

I docker-lemp-v-2.x kan filen ligga i `www/inc/losenord.php`, medan sidorna ligger i `www/public`. Från `www/public/index.php` läser du in filen med:

```php
require __DIR__ . '/../inc/losenord.php';
```

`losenord.php` kan se ut så här (lösenordet är `12345`):

```php
<?php
$hash = '$2y$12$zguIb9Tsy4kxnY23C/84v.b2KLmLTcJcg3vG7PNyYWW70MshQKkMO';
```

### Uppgift 2

Utgå från en tidigare uppgift med formulär och sessioner. Kontrollera indata med `filter_input()` där det passar, och försvåra sessionskapning.

Har du för få formulär kan du skapa nya.

### Uppgift 3

**C-nivå.** Skydda ditt klotterplank mot CSRF-attacker med en token.

### Uppgift 4

**A-nivå.** Skapa en associativ array där användarnamnet är nyckeln och det hashade lösenordet är värdet. Lägg arrayen utanför webbroten och ge den minst tre användare.

```php
<?php
$anvandare['admin'] = '$2y$12$zguIb9Tsy4kxnY23C/84v.b2KLmLTcJcg3vG7PNyYWW70MshQKkMO'; // 12345
$anvandare['hank'] = '$2y$12$NlmBLXAq9zA/OIIihVdtLeZ4ijAaSFIbN22NEFbee6dKaY7gQLeV.';  // hemligt
// …
```

Gör om inloggningen så att flera personer kan logga in. Skriv ut den inloggades användarnamn på sidorna. Utgå helst från en tidigare uppgift.

Skickar formuläret användarnamnet med nyckeln `username` kontrollerar du att användaren finns med:

```php
$namn = $_POST['username'] ?? null;
if (is_string($namn) && isset($anvandare[$namn])) {
    // …
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
