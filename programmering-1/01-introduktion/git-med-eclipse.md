## Film

|  |  |
|----|----|
| ![](../.img/01-introduktion/git-med-eclipse-1.png) | [<u>Git med Eclipse</u>](https://youtu.be/tuiWBU0BNUs) |

## EGIT

Eclipse har inbyggd funktionalitet för att hantera git och github. Verktyget är bra men fungerar enbart i Eclipse. Jag kommer därför enbart visa hur man kan arbeta med git och github med i terminalen/konsolen. Detta då samma teknik kan användas i oberoende IDE. I vårt fall på samma sätt som i webbutvecklingskurserna.

Om du vill använd den inbyggda git-funktionaliteten i Eclipse: [<u>https://www.vogella.com/tutorials/EclipseGit/article.html</u>](https://www.vogella.com/tutorials/EclipseGit/article.html)

## Förberedelser

Innan vi börjar bör du gå igenom "[<u>Git med GitHub</u>](https://docs.google.com/document/d/1jdhyROUtcaYYGk1E2GffG3wxErGFN3dWE1WqskRp6JU/edit?usp=sharing)" från Webbutveckling 1. Se till att skapa SSH nyckel till github från din dator. Detta står i dokumentet ovan men även beskrivet i "[<u>GIT med ssh-nyckel för GitHub</u>](https://docs.google.com/document/d/1ZmG_fXETq_7SO5wK_1lHttNHxvAcqCV1cKNaamHZsdE/edit?usp=sharing)"

Allt detta bör vara gjort om du gjort Moment 6 i kursen Webbutveckling 1.

## Ladda upp ett projekt till github

Öppna/välj ett valfritt projekt i Eclipse som skall laddas upp till GitHub.

1.  Skapa först ett tomt repository på GitHub.\
    I detta exempel heter repositoriet **git-eclipse** och mitt användarnamn är **bygren**.

2.  Högerklicka på projektet och välj ***New/File***. Döp filen till **.gitignore** . Kopiera in innehållet från bilaga 1.

3.  I Eclipse, välj ***Windows/Preferences/Terminal/Local Terminal***. Vid ***Initial Working Directory***, välj ***Eclipse workspace***. Klicka på ***Apply and Close***.

4.  Välj ***Window/Show View/Terminal***.\
    Terminalen bör nu hamna längst ner.

5.  Välj ***Open a Terminal***, ikon till höger om fliken.

6.  Navigera till projekt-katalogen i terminalen. **Exempel\**
    *cd \<projekt-katalog\>*

7.  Skriv i terminalen\
    *git init\
    git add .\
    git commit -m "first commit"\
    git remote add origin <git@github.com>:**bygren/git-eclipse.git\**
    git push -u origin main*

8.  Klart

## Klona ett projekt från github

1.  Välj ***File/Import/Git/Projects from Git (with smart import)***. Viktigt att du väljer med "smart import".

2.  Klicka på ***Next*** och välj ***Clone URI***

3.  I rutan längst upp, ***URI***, skriver du in sökvägen till projektet på GitHub. I mitt fall blir det, *<git@github.com>:**bygren/git-eclipse.git***

4.  Klicka på ***Next*** och låt de förvalda värdena vara oförändrade. Vid sista rutan välj ***Finish***.

5.  Om du har en katalog med filer och bilder, en s.k. resurskatalog, ska du högerklicka på dessa och välja ***Build Path/Use as Source Folder***.

Var noga med att navigera i terminalen till projektkatalogen när du arbetar med git.

\
-

## Bilaga 1 

**Filen: .gitignore**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>.metadata</p>
<p>bin/</p>
<p>tmp/*</p>
<p>.tmp</p>
<p>*.bak</p>
<p>*.log</p>
<p>*.class</p>
<p>.classpath</p>
<p>.project</p>
<p>.settings/</p>
<p>target/</p>
<p>build/</p>
<p>dist/</p>
<p>*.jar</p>
<p>*.war</p>
<p>*.ear</p>
<p>*.zip</p>
<p>*.tar.gz</p>
<p>*.7z</p>
<p>.idea/</p>
<p>*.iml</p>
<p>*.ipr</p>
<p>*.iws</p>
<p>nbproject/</p>
<p>.DS_Store</p>
<p>Thumbs.db</p>
<p>*.swp</p>
<p>*~</p>
<p>*.properties</p>
<p>!application.properties</p></td>
</tr>
</tbody>
</table>
