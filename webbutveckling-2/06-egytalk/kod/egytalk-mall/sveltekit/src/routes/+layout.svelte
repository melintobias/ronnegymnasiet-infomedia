<script>
  import "#lib/global.css";
  import Header from "#lib/components/Header.svelte";
  import Footer from "#lib/components/Footer.svelte";

  const { children } = $props();
</script>

<svelte:head>
  <title>EGY Talk</title>
</svelte:head>

<Header />
<main>
  {@render children?.()}
</main>
<Footer />
