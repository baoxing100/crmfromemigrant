<script>
    export let form;
</script>

<h1>Test Form Action</h1>

{#if form?.success}
    <p style="color: green;">Success: {form.message}</p>
{/if}

{#if form?.error}
    <p style="color: red;">Error: {form.error}</p>
{/if}

<form method="POST" action="?/test">
    <input type="text" name="message" placeholder="Test message" required />
    <button type="submit">Test Submit</button>
</form>