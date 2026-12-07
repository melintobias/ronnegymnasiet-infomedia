<script>
  import CountryList from "#lib/CountryList.svelte";
  let { data } = $props();
</script>

<svelte:head><title>Länder i Europa</title></svelte:head>
<h1>Länder i Europa</h1>
{#await data.countries}
  <p>Hämtar länder …</p>
{:then countries}
  <CountryList {countries} />
{:catch}
  <p>Det gick inte att hämta länderna. Försök igen senare.</p>
{/await}
