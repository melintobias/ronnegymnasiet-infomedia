import adapter from "@sveltejs/adapter-node";
import { sveltekit } from "@sveltejs/kit/vite";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [
    sveltekit({
      // See https://kit.svelte.dev/docs/adapters for more information about adapters.
      adapter: adapter(),
    }),
  ],
});
