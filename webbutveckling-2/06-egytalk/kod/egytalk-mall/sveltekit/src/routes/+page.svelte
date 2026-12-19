<script>
  import Load from "#lib/components/Load.svelte";
  import PostForm from "#lib/components/PostForm.svelte";
  import Post from "#lib/components/Post.svelte";
  import CommentForm from "#lib/components/CommentForm.svelte";
  import Comment from "#lib/components/Comment.svelte";

  import { user } from "#lib/stores/user.svelte.js";
  import { goto, afterNavigate } from "$app/navigation";
  import { auth } from "#lib/shared/auth.js";
  import { update } from "#lib/stores/update.svelte.js";

  afterNavigate(async () => {
    const response = await auth();
    user.auth = response.auth;
    user.userdata = response.userdata;

    if (!user.auth) {
      goto("/login");
    }
  });
</script>

<svelte:head>
  <title>Startsida – EGY Talk</title>
</svelte:head>

<PostForm />

<section>
  <!-- Rendera flödet för alla användare -->
</section>

<style>
  section {
    max-width: 540px;

    /* Aktivera stilen när du har lagt till motsvarande HTML. */
    /*
    hr {
      margin-bottom: 16px;
      margin-top: 8px;
    }
    */

    /* Aktivera stilen när du har lagt till motsvarande HTML. */
    /*
    div {
      border-left: 2px solid green;
      padding-left: 4px;
    }
    */
  }
</style>
