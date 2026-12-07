## Bild 1

````text
LÄRDIG
````

## Bild 2

````text
index.html
____________
____________
____________
____________
____________
style.css
____________
____________
____________
script.js
____________
____________
____________
+page.svelte
____________
____________
____________
____________
____________
Header.svelte
____________
____________
Nav.svelte
____________
Footer.svelte
____________
Separation av kod
Nedbrytning av kod (SvelteKit)
Olika sätt att strukturera kod
````

## Bild 3

````text
Komponenter
I SvelteKit, liksom React, arbetar man med s.k. komponenter. I SvelteKit kan man betrakta en komponent som en logisk avgränsad del av en webbsida.
Komponenter har filändelsen .svelte.
Nedan en avskalad bild av hur komponenten Header.svelte länkar in komponenten Nav.svelte i Header.
<script>
importNavfrom'$lib/components/Nav.svelte';
</script>
<header>
   <h1>Välkommen</h1>
<Nav />
</header>
<style>/** css-regler för komponenten */</style>
Komponenternas namn börjar med en versal för att skilja på komponenter och html-taggar.
Nav = komponent	nav = html element
````

## Bild 4

````text
Sidor
I SvelteKit är sidor och komponenter uppbyggda med samma teknik, vilket underlättar.
Skillnaden är att sidor placeras i katalogen src/routes med namnet +page.svelte och kan därmed renderas.
Varje undersida skapas i en ny underkatalog i routes. Om du skapar en sida i underkatalogen about (src/routes/about) med namnet +page.svelte kan den visas i webbläsaren genom att i adressfältet skriva
http://localhost:5173/about
Detta kallas att sidorna "routas" efter katalognamnet.
Sidor renderas i app.html
Sidor (Pages)
````

## Bild 5

````text
<script>
importNavfrom'$lib/components/Nav.svelte';
</script>
<header>
   <h1>Välkommen till SvelteKit</h1>
   <Nav />
</header>
<style> /* css */</style>
Header.svelte
<html>
<head>
   <title>. . .</title>
</head>
<body>
   <header>
      <h1>Välkommen till SvelteKit</h1>
      <nav>...</nav>
   </header>
   <main>
      <h2>Min sida</h2>
      <p>Lite information</p>
   </main>
<footer>
     . . .
   </footer>
</body>
</html>
app.html
<script> // JavaScript </script>
<footer>
  . . .
</footer>
<style> /* css */</style>
Footer.svelte
<script> // JavaScript </script>
<svelte:head>
   <title>Sida</title>
</svelte:head>
   <h2>Min sida</h2>
   <p>Lite information</p>
<style> /* css */</style>
+page.svelte
<script> // JavaScript </script>
<nav>
  . . .
</nav>
<style> /* css */</style>
Nav.svelte
````

## Bild 6

````text
<script> // JavaScript </script>
<svelte:head>
   <title>Om mig</title>
</svelte:head>
<h1>Min sida</h1>
<!-- Övrig html-kod -->
<style> /* css */</style>
<!DOCTYPE html>
<html lang="en">
<head>
   <meta charset="utf-8" />
   <link rel="icon" href="%svelte.assets%/favicon.png" />
   <meta name="viewport" content="width=device-width, initial-scale=1" />
   %sveltekit.head%
</head>
<body>
<div>%sveltekit.body%</div>
</body>
</html>
about/+page.svelte
app.html
SPA = Single Page Application
````

## Bild 7

````text
Rendera med +layout.svelte
<script>
importNavfrom'$lib/components/Nav.svelte';
</script>
<header>
   <h1>Välkommen till SvelteKit</h1>
   <Nav />
</header>
<style> /* css */</style>
Header.svelte
<!DOCTYPE html>
<html lang="en">
<head>
   <meta charset="utf-8" />
   %svelte.head%
</head>
<body>
   <div>%svelte.body%</div>
</body>
</html>
app.html
<script>
importHeaderfrom'$lib/components/Header.svelte';
   importFooterfrom'$lib/components/Footer.svelte';
   import'$lib/global.scss';
   let { children } = $props();
</script>
<Header />
<main>
   {@render children()}
</main>
<Footer />
+layout.svelte
<footer>
  . . .
</footer>
<style>
   /* css */
</style>
Footer.svelte
<script> // JavaScript </script>
<svelte:head>
   <title>Sida</title>
</svelte:head>
<main>
   <h2>Min sida</h2>
   <p>Lite information</p>
</main>
<style> /* css */</style>
+page.svelte
````
