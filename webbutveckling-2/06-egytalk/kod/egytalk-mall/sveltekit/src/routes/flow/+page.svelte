<script>
  /**
   * Omdirigerar! Kan tas bort helt.
   * Kan användas vid alternativ lösning.
   */
  import { user } from "#lib/stores/user.svelte.js";
  import { auth } from "#lib/shared/auth.js";
  import { goto, afterNavigate } from "$app/navigation";
  import { resolve } from "$app/paths";

  afterNavigate(async () => {
    const response = await auth();
    user.auth = response.auth;
    user.userdata = response.userdata;
    const uid = response.userdata?.uid;

    if (!response.auth || !uid) {
      await goto(resolve("/login"), { replaceState: true });
      return;
    }

    await goto(resolve("/flow/[uid]", { uid }), { replaceState: true });
  });
</script>

<svelte:head>
  <title>Flöde – EGY Talk</title>
</svelte:head>
