import { getCountries } from "#lib/world.js";

export function load({ fetch }) {
  const countries = getCountries(fetch);
  // SvelteKit kan börja rendera innan hela API-anropet är klart.
  countries.catch(() => {});
  return { countries };
}
