**Denna uppgift har till syfte att träna på datalogiskt tänkande genom algoritm-\
konstruktion.**

**Övningarna kräver att vi arbetar i grupper om två personer.**

## Övning 1, sortering

Skapa en box med numrerade lådor som bilden nedan visar. Skapa 9 stycken lappar med siffrorna 1 till 9. Placera ut lapparna slumpvis i lådorna så att de inte ligger i ordning.

|  |  |  |  |  |  |  |  |  |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **0** | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** |
| ![](../.img/10-algoritmer/ovningar-1.png) | ![](../.img/10-algoritmer/ovningar-2.png) | ![](../.img/10-algoritmer/ovningar-3.png) | ![](../.img/10-algoritmer/ovningar-4.png) | ![](../.img/10-algoritmer/ovningar-5.png) | ![](../.img/10-algoritmer/ovningar-6.png) | ![](../.img/10-algoritmer/ovningar-7.png) | ![](../.img/10-algoritmer/ovningar-8.png) | ![](../.img/10-algoritmer/ovningar-9.png) |

1.  **Skriv en stegvis instruktion till din kamrat där du beskriver hur man skall göra för att sortera lapparna i storleksordning.**\
    Numrera varje steg.\
    Vill du flytta en lapp utanför boxen kan du skapa en egen låda utanför boxen. (Om du får svårt att komma igång, be då din lärare om tips)

|                                           |
|:-----------------------------------------:|
|                 **temp**                  |
| ![](../.img/10-algoritmer/ovningar-5.png) |

2.  **Byt instruktion med din kamrat och följ stegen noggrant.**\
    Blanda lapparna och prova instruktionen 2 till 3 ggr.\
    Anteckna om du hittar brister i instruktionen.

3.  **Revidera dina instruktioner och gå till punkt 2**.\
    Fortsätt tills instruktionen fungerar.

4.  **Låt din lärare gå igenom din instruktion/algoritm.**\
    Revidera om du får anmärkningar

5.  **Förbättra , om möjligt, din algoritm så att antal steg minskas m.h.a upprepning.\**
    Se exemplet nedan.

Algoritmer går ofta att effektivisera. Vissa av instruktionens steg kan troligen upprepas, så att antalet steg minskas.

Om vi till exempel skall summera talen 1 till 100 kan vi skriva på följande sätt.

<table style="width:96%;">
<colgroup>
<col style="width: 35%" />
<col style="width: 61%" />
</colgroup>
<tbody>
<tr>
<td><ol type="1">
<li><p>Sätt <strong>summa</strong> = 0</p></li>
<li><p>Sätt <strong>tal</strong> = 1</p></li>
<li><p>öka <strong>summa</strong> med <strong>tal</strong></p></li>
</ol></td>
<td><ol start="4" type="1">
<li><p>öka <strong>tal</strong> med 1</p></li>
<li><p>gå till punkt 3 om <strong>tal</strong> &lt;= 100</p></li>
<li><p>Skriv ut <strong>summa</strong></p></li>
</ol></td>
</tr>
</tbody>
</table>

## Övning 2, sökning

**Hur bra din algoritm bedöms efter hur många lappar man måste vända innan man hittar rätt.**

Gör 12 st lappar med talen 1 - 999. Sortera lapparna i storleksordning med minsta talet först, längst till vänster. Lapparna skall ligga upp och ner, så att man inte kan se talen på lapparna.

|  |  |  |  |  |  |  |  |  |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **0** | **1** | **2** | **3** | **4** | **5** | **6** | **. . .** | **11** |
| ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) | ![](../.img/10-algoritmer/ovningar-10.png) |

Om du får svårt att komma igång, be då din lärare om tips

1.  **Skriv en stegvis instruktion till din kamrat där du beskriver hur man skall göra för att hitta ett tal som finns på en av lapparna.**\
    Numrera varje steg.\
    Om du får svårt att komma igång, be då din lärare om tips.

2.  **Byt instruktion med din kamrat och följ stegen noggrant.**\
    Prova instruktionen 4 till 5 ggr med olika tal.\
    Anteckna om du hittar brister i instruktionen.

3.  **Revidera dina instruktioner och gå till punkt 2**.\
    Fortsätt tills instruktionen fungerar.

4.  **Låt din lärare gå igenom din instruktion/algoritm.**\
    Revidera om du får anmärkningar

5.  **Förbättra , om möjligt, din algoritm så att antal steg minskas m.h.a upprepning.**
