<script>
  import { update } from "#lib/stores/update.svelte.js";

  // Ev egen kod!

  async function addPost(e) {
    e.preventDefault();
    const data = new FormData(e.target);
    // Egen kod!
  }
</script>

<form>
  <!--  Egen kod! -->
</form>

<style>
  form {
    text-align: right;
    max-width: 540px;

    /* Aktivera stilen när du har lagt till motsvarande HTML. */
    /*
    textarea {
      width: 100%;
      height: 10rem;
      vertical-align: top;
      border: 1px solid rgb(124, 10, 10);
      border-radius: 6px;
      resize: none;
      padding: 0.5rem;
    }
    */

    /* Aktivera stilen när du har lagt till motsvarande HTML. */
    /*
    p {
      display: inline-block;
      color: #b00020;
      font-weight: bold;
      margin-right: 1rem;
    }
    */

    /* Aktivera stilen när du har lagt till motsvarande HTML. */
    /*
    button {
      border: none;
      border-radius: 4px;
      padding: 5px 15px;
      text-decoration: none;
      color: white;
      background-color: #2b7a1b;
      margin-top: 0.2rem;

      &:enabled:hover {
        background-color: darkgreen;
        color: #ffffff;
      }

      &:enabled:active {
        background-color: rgb(4, 50, 4);
        color: #aeaeae;
      }

      &:disabled {
        background-color: lightgrey;
      }
    }
    */
  }
</style>
