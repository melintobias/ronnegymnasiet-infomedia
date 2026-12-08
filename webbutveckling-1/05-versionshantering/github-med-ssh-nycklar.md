##

## Skapa ssh-nyckel och koppla till github

1.  Gå till hemkatalogen i terminalen (default när terminalen öppnas).

|      |
|:-----|
| cd ~ |

2.  Gå till katalogen ***.ssh***. Om den inte finns så skapa den först.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>mkdir .ssh (testa raden nedan innan du skapar katalogen)</p>
<p>cd .ssh</p></td>
</tr>
</tbody>
</table>

3.  Skriv in följande i terminalen (genererar ssh-nykeln). Byt till din egen e-post-adress. Tryck på enter tills det är klart. Självklart kan du mata in namn och lösenord om så önskas

|                                                   |
|---------------------------------------------------|
| ssh-keygen -t ed25519 -C "your_email@example.com" |

4.  Utskriften bör se ungefär ut som nedan. Namnet på min ssh-fil har grön textfärg och kommer att användas senare.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>Generating public/private ed25519 key pair.</p>
<p>Enter file in which to save the key (/home/bygren/.ssh/id_ed25519):</p>
<p>Enter passphrase (empty for no passphrase):</p>
<p>Enter same passphrase again:</p>
<p>Your identification has been saved in /home/bygren/.ssh/id_ed25519</p>
<p>Your public key has been saved in /home/bygren/.ssh/<strong>id_ed25519</strong>.pub</p>
<p>The key fingerprint is:</p>
<p>SHA256:azDUwNUsxqjVV1F4MHKi78ODbwd3bpcRn0JY79JpzAQ your_email@example.com</p>
<p>The key's randomart image is:</p>
<p>+--[ED25519 256]--+</p>
<p>| ..=.oo.*=. |</p>
<p>| +o=.++.E. |</p>
<p>| o..oo o.o |</p>
<p>| .. . . . + |</p>
<p>| o S . . * =|</p>
<p>| o =. .o.X.|</p>
<p>| + =o o+ o|</p>
<p>| . ..o. o..|</p>
<p>| ... . . |</p>
<p>+----[SHA256]-----+</p></td>
</tr>
</tbody>
</table>

5.  Öppna filen config. Om den inte finns så skapas den.

|             |
|-------------|
| nano config |

6.  Skriv in nedanstående. Ändra till rätt namn på din fil (grön text) och spara (Ctrl+o tryck därefter enter). Stäng sedan textredigeraren (Ctrl+x)

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>Host github.com</p>
<p>HostName github.com</p>
<p>User git</p>
<p>IdentityFile ~/.ssh/<strong>id_ed25519</strong></p>
<p>IdentitiesOnly yes</p></td>
</tr>
</tbody>
</table>

7.  Skriv in i terminalen och byt till det namn på filen som din dator skapade. I mitt fall skapades namnet "id_ed25519" med grön text. Lägg till ändelsen "***<span class="mark">.pub</span>***"

|                        |
|------------------------|
| cat **id_ed25519.pub** |

8.  Utskriften bör se ut som nedan. Markera och kopiera med Ctrl+shift+c.

|  |
|----|
| ssh-ed25519 AAAAC3NqbD4lZDI1NTE5AAAAIPToed4bXbO32DAkYIQep7NajxT67pvaca73vx3yWSEG your_email@example.com |

9.  Gå till github. Klicka på profilbilden uppe till höger och välj "Settings". Därefter "SSH and GPG Keys" till vänster. Klicka på "New SSH Key".

10. Skriv in i "Title" vilken dator som nyckeln skall kopplas till och klistra in nyckeln i "Key" som kopierades under punkt 8. Klicka på "Add SSH key" ner till vänster i bilden.\
    ![](../.img/05-versionshantering/github-med-ssh-nycklar-1.png)

11. Klart

## Koppla repository till github

1.  Skapa ett nytt tomt repository på GitHub. I mitt fall med det dåligt valda namnet "xxx"

2.  Markera att du skall använda SSH och kopiera url:n till repositoryt.\
    ![](../.img/05-versionshantering/github-med-ssh-nycklar-2.png)

3.  Skriv in följande i terminalen lokalt på din dator där projektet finns. Byt ut url:n (grön textfärg).

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>git init</p>
<p>git add .</p>
<p>git commit -m "first commit"</p>
<p>git remote add origin <strong>git@github.com:ByHe/xxx.git</strong></p>
<p>git push -u origin main</p></td>
</tr>
</tbody>
</table>
