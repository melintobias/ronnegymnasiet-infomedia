import { error } from "@sveltejs/kit";
import { getCountries } from "#lib/world.js";

export async function load({ fetch }) {
  try {
    return { countries: await getCountries(fetch, "africa") };
  } catch {
    error(502, "Det gick inte att hämta länderna.");
  }
}
