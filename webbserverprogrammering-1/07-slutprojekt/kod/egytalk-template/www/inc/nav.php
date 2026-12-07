<form>
    <input type="text" name="searchUsr" placeholder="Sök vänner" size="30">
    <button class="search"><img src="/images/searchIcon.png" alt="Sök"></button>
</form>

<nav>
    <ul>
        <li><a href="/"><?php echo htmlspecialchars($_SESSION['firstname']); ?></a></li>
        <li><a href="/flow">Flöde</a></li>
        <li><a href="/friends">Vänner</a></li>
        <li><a href="/preferences">Inställningar</a></li>
    </ul>
</nav>
<button class="sign"><img src="/images/logout.png" alt="Logga ut"></button>
