<script>
  import "#lib/global.css";
  import Header from "#lib/components/Header.svelte";
  import Footer from "#lib/components/Footer.svelte";

  const { children } = $props();
</script>

<head:title>
  <title>EGY Talk</title>
</head:title>

<Header />
<main>
  {@render children?.()}
</main>
<Footer />
