# pagecontroller – startmall

Startmall till [Mallar, sessioner och filhantering](../../mallar-och-sessioner.md) och [uppgifterna](../../uppgifter.md) i moment 3. Mallen bygger på 💻 [Henrik Bygrens pagecontroller](https://github.com/ByHe/pagecontroller/tree/2ad149199781cf7cbdc91c26deeeea7fb2630428).

Mallen är en vanlig webbplats där varje sida innehåller hela layouten. I momentet gör du om den så att `index.php` länkar in sidhuvud, meny, sidfot och sidinnehåll med `include`.

## Kör mallen

1. Hämta 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x); se [Introduktion till PHP och Docker](../../../00-introduktion/php-och-docker.md).
2. Kopiera innehållet i mappen `www/public` här till `www/public` i docker-lemp-v-2.x. Ersätt den befintliga `index.php`.
3. Starta webbservern med `docker compose up -d` och öppna <http://localhost>.

Utan Docker kan du provköra mallen med PHP:s inbyggda webbserver:

```sh
php -S localhost:8000 -t www/public
```

Öppna sedan <http://localhost:8000>.

## Filer

- `www/public/index.php` är startsidan och blir mallen som länkar in de andra sidorna.
- `www/public/pages/blogg.php` är en exempelsida. Sidorna `bilder.php` och `kontakt.php` skapar du själv.
- `www/public/inc/` är tom. Här lägger du sidhuvud, meny, aside och sidfot.
- `www/public/css/styleSheet.css` och `www/public/bilder/bgImg.png` ger sidan dess utseende.

Tidigare innehöll mallen en egen Docker-miljö med nginx, PHP, MariaDB och phpMyAdmin. Den är ersatt av docker-lemp-v-2.x, som används i hela kursen.
