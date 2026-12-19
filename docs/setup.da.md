# Sådan delte vi én PS5-controller

[English](setup.md) · **Dansk** · [Guide](../README.da.md) · [King Gator](king-gator.da.md) · [Frontier](frontier.da.md)

## Forbindelser

| Opgave | Vores opsætning |
|---|---|
| Se spillet | PS5 HDMI → RØDE Streamer X → Windows. Vi aflæste det delte 1080p60-signal i 1280 × 720 med op til 60 billeder i sekundet. |
| Læse min controller | DualSense → MacBook. En lille Swift-læser brugte GameController og sendte begge pinde, knapper og klik på touchpad via SSH ca. hver 16. ms. |
| Tage et slag | AI’en valgte sigtet ud fra det aktuelle billede. Python aflæste kraftbuen lokalt og timede svinget. |
| Sende input | Én lokal proces samlede begge input og sendte dem til PS5 via [PsConnector](https://github.com/loykin/psconnector). Vi brugte [v0.0.1-dev.2](https://github.com/loykin/psconnector/releases/tag/v0.0.1-dev.2) til styring alene. |

Par konsollen i `psconnector-view` på Windows og genbrug den forbindelse. Giv AI’en billedet fra capturekortet, og lad én proces samle input fra både controller og AI.

Vi lavede selv forbindelsen fra MacBook, fordi Remote Desktop hos os ikke sendte DualSense videre. Den del og parringen med konsollen ligger lokalt. Kan din AI ikke straks give controlleren forrang, så brug den kun som rådgiver.

## Før første slag

1. Tjek konsol og aktuelt billede. Flyt markeringen med controlleren i pausemenuen, og afprøv at din bevægelse afbryder AI’ens input. Et afbrudt input må aldrig genoptages automatisk.
2. Vælg **Solo → Full Course**. Jeg løb frem til bolden, vippede kameraet ned for at finde den, vendte mig mod koppen og stod stille ved **Aim**. Ingen ekstra knap til at skifte styring.
3. AI’en ventede på en bold i ro og en neutral controller i 240 ms. Den sammenlignede hul og boldplacering med [slagdata](../AI.json). **L3 + R3** viser gitteret i Focus. Slå det fra igen før sigtet. Følg [det drejende kort](../images/frontier/14-motion.jpg) eller propellen en hel omgang.
4. Hold **L2** og finjustér vandret med **højre pind**. Når kraftbuen er synlig, så træk **venstre pind tilbage** og før den **frem** for at slå. Centrér pinden og slip L2. At slippe R2 alene virkede ikke hos os.
5. Følg bolden med **R3**, når Ball Camera vises. Jeg kunne sætte i gang, så snart spillet tillod det. Kontrollér boldens slutposition og scorekortet før næste slag.

Controlleren blev aflæst under hele slaget. Mit input afbrød AI’ens styring med det samme. AI’en slap også ved et billede over 130 ms gammelt, manglende signal fra controlleren, genforbindelse eller stop. Mål grænserne på din egen opsætning.

## Frontier 12

| Focus fra siden | Sigtet fra måtten |
|---|---|
| [![Gitteret omkring stenene og koppen](../images/frontier/12-focus.png)](../images/frontier/12-focus.png) | [![Linjen over venstre banket fri af stenene](../images/frontier/12.png)](../images/frontier/12.png) |

Højre pind fik et kort udslag på **+0,99 i 0,33 s**. Den firkantede søjle stod ca. 64 % inde i billedet fra venstre. Brug søjlen som pejlemærke fra måtten. Kamerafølsomhed ændrer tiden.

| Tid fra vi trak tilbage | Hvad der skete |
|---:|---|
| 0,971 s | Måleren nåede 39 %. Vi sigtede efter 51 %. |
| 1,008 s | Den lokale styring havde ført pinden frem. |
| 1,204 s | Den synlige bue nåede 51 %. Bolden gik i med ét slag. |

[Billedserie](../images/frontier/12-roll.jpg) · [Rå målinger](../examples/frontier-12.csv) i sekunder og procent, adskilt af semikolon.

Måleren fortsatte op efter beslutningen. Hos os skulle pinden frem ca. **12 procentpoint før målet**. Mål forskellen med et prøveslag. Fast holdetid gav fejl, når måleren kom sent i gang.

Vi målte højre halvcirkel om **(776, 489)** ved radier **23, 25 og 27 px** i 1280 × 720. [Målefunktionen](../meter.py) læser ét BGR-billede. Tjek først, at kraftmåleren er synlig. Nul kan også betyde, at måleren er forsvundet. Lad den lokale kode stå for timingen, så slaget ikke skal vente på et chatsvar.

Installér NumPy i dit lokale Python-miljø med `python -m pip install numpy`. Kør eksemplet fra den udpakkede mappe med et billede fra dit eget spil.

```python
from meter import read_power

procent = read_power(billede)  # 720 × 1280 × 3, uint8, BGR
```

Vi kontrollerede målefunktionen mod de 36 optagede slag, som billederne i tabellerne viser. Den tredjehøjeste måling omkring slaget fjernede enkelte udsving og ramte tabellens kraft ved alle 36 slag. Din kraftmåler kan sidde et andet sted i billedet.

## Mellem banerne

Vi klarede Pro ved at tage King Gator i Buckskin Swamp først og Frontier i Waning Sands bagefter. Sæt målet på kortet og brug RydeMe. Tjek spiluret efter turen. Gem uden for aktiviteten. Undgå at indlæse en gemning mellem banerne til Pro.

Vi sammenlignede med guiderne fra Luezoid_ til [King Gator](https://www.reddit.com/r/Trophies/comments/1yko8cl/gta_vi_mini_golf_cheat_sheet_king_gator_get_all/) og [Frontier](https://www.reddit.com/r/Trophies/comments/1ykoct7/gta_vi_mini_golf_cheat_sheet_frontier_get_all/) samt [Gtamens runde](https://www.youtube.com/watch?v=BkCSkWommhU&t=25s). Billeder og kraftmålinger her kommer fra vores egne runder.
