## Bild 1

````text
Logikblock i Svelte
{#ifisClicked}
. . .
{:else}
. . .
{/if}
{#eacharrayasitem}
{item}
{/each}
{#awaitfunction}
<p>Laddar…</p>
{:thenresult}
. . .
{:catcherror}
   <p>{error.message}</p>
{/await}
{#keycount}
 . . .
{/key}
````

## Bild 2

````text
Logikblock i Svelte
<script>
letisClicked=$state(false);
</script>
{#ifisClicked}
<p>Knappen är klickad</p>
{:else}
<p>Knappen är <b>EJ</b> klickad</p>
{/if}
````

## Bild 3

````text
Logikblock i Svelte
<script>
conststudents= ["Eva", "Karl", "Lisa", "Johan"];
</script>
{#eachstudentsasstudent}
{student}
{/each}
````

## Bild 4

````text
Logikblock i Svelte
<script>
  asyncfunctiongetStudents(){
return ["Eva", "Karl", "Lisa", "Johan"];
  }
</script>
{#awaitgetStudents()}
  <p>Laddar...</p>
{:thenstudents}
  {#eachstudentsasstudent}
     <li>{student}</li>
  {/each}
{/await}
````

## Bild 5

````text
Logikblock i Svelte
<script>
letx=0;
asyncfunctiongetStudents(){
x++;
if(x>1)
return ["Eva", "Karl", "Lisa", "Johan","Karin"];
else
return ["Eva", "Karl", "Lisa", "Johan"];
  }
letloadStudents=$state(getStudents());
</script>
<h1>Logikblock i Svelte 5</h1>
<ul>
  {#awaitloadStudents}
     <p>Laddar...</p>
  {:thenstudents}
     {#eachstudentsasstudent}
        <li>{student}</li>
     {/each}
  {/await}
</ul>
<buttononclick={()=>loadStudents=getStudents()}>Update</button>
````
