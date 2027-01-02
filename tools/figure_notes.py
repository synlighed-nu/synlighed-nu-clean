"""Key figures, years and sources shown in the topic-page update boxes."""

OFF29 = "https://www.statistikbanken.dk/OFF29"
SHA1 = "https://www.statistikbanken.dk/SHA1"
FOLK1A = "https://www.statistikbanken.dk/FOLK1A"
FERT1 = "https://www.statistikbanken.dk/FERT1"
HISB3 = "https://www.statistikbanken.dk/HISB3"
EJ56 = "https://www.statistikbanken.dk/EJ56"
ENS_2025 = "https://ens.dk/media/8794/download"
ENERGINET_GRID = "https://www.energinet.dk/om-nyheder/nyheder/2026/12/16/14-store-projekter-skal-styrke-danmarks-elmotorveje/"


KEFM_2026 = "https://cdn2.gopublic.dk/kefm/Media/639305196738146647/energi-og-forsyningspolitisk-redegoerelse-2026.pdf"
GPD_2024 = "https://www.greenpowerdenmark.dk/nyheder/elnetselskaberne-fordobler-deres-investeringer-lokale-elnet"
GPD_2025 = "https://greenpowerdenmark.dk/nyheder/elnetselskaber-lytter-til-kundernes-behov-investerer-derefter"
ENERGINET_AR_2025 = "https://www.energinet.dk/media/2andqzbo/energinet-integreret-a-rsrapport-2025-web.pdf"
FJERNVARME_2024 = "https://danskfjernvarme.dk/aktuelt/nyheder/2024/elektrificeringen-tager-fart-i-fjernvarmen"
ENS_SOL = "https://ens.dk/media/8490/download"
BIOGAS_OUTLOOK = "https://www.biogas.dk/wp-content/uploads/2025/11/Biogas-Outlook-2025-09-02.pdf"
EUDP_OM = "https://eudp.dk/om-eudp"
KF26 = "https://cdn2.gopublic.dk/kefm/Media/639247150642297534/KF26_Del1.pdf"
KLIMARAAD_2026 = "https://klimaraadet.dk/da/rapport/statusrapport-2026"
MAAL_2035 = "https://www.kefm.dk/aktuelt/nyheder/2025/dec/regeringen-fastsaetter-et-af-verdens-hoejeste-2035-klimamaal"
CCS_2023 = "https://ens.dk/sites/ens.dk/files/aftale_om_styrkede_rammevilkaar_for_ccs_i_danmark_af_20._september_2023.pdf"
AE_2025 = "https://www.ae.dk/analyse/2025-09-arbejdskraft-til-groen-omstilling-og-infrastruktur"
UM_2026 = "https://um.dk/media/zombru4z/udviklingspolitiske-prioriteter-2026.pdf"
FM_GENOPRETNING = "https://fm.dk/nyheder/nyhedsarkiv/2026/juni/danmark-gennemfoerer-genopretningsplan-som-foerste-land-i-eu/"
FM_GROENLAND = "https://fm.dk/media/andhpdrs/7-finansministeriet.pdf"
FM_NUUK = "https://fm.dk/nyheder/nyhedsarkiv/2025/januar/regeringen-og-naalakkersuisut-underskriver-principaftale-om-et-finansieringsbidrag-fra-den-danske-stat-til-vandkraftprojektet-ved-buksefjorden-i-groenland/"
ENERGINET_SIKKERHED = "https://www.energinet.dk/om-nyheder/nyheder/2025/09/09/energinet-investerer-1-6-mia-kroner-i-oget-sikkerhed-pa-el-og-gasanlaeg/"
RADAR_BORNHOLM = "https://www.ft.dk/samling/20251/almdel/kef/spm/153/svar/2200196/3132214.pdf"
FLAADEPLAN = "https://www.fmn.dk/globalassets/fmn/dokumenter/fladeplan/-aftaletekst-delaftale-om-en-flaadeplan-under-forsvarsforliget-2024-2033-.pdf"
BEREDSKAB = "https://www.kefm.dk/aktuelt/nyheder/2026/feb/yderligere-100-millioner-til-at-goere-beredskabet-i-energi-og-forsyningssektoren-mere-robust"
AGORA = "https://www.agora-energiewende.de/publikationen/kosteneffizienter-ausbau-des-verteilnetzes"
MODO_BATTERI = "https://modoenergy.com/research/en/denmark-bess-buildout-2026-co-location-grid-connections-forecast-2030"
BYGNINGSPULJE = "https://ens.dk/tilskud-og-puljer/tilskuds-stoetteordninger/bygningspuljen-opsplittet-i-puljer"
VARMEPUMPE = "https://ens.dk/tilskud-og-puljer/tilskuds-stoetteordninger/varmepumpepuljen"
BOLIGJOB = "https://skat.dk/borger/fradrag/servicefradrag/haandvaerkerfradrag"
KASSOE = "https://eifo.dk/videnshub/verdens-stoerste-e-metanolanlaeg-i-kassoe"
BIOGAS_ANDEL = "https://www.biogas.dk/biogas-daekker-over-40-procent-af-danmarks-gasforbrug/"
NETTAB = "https://greenpowerdenmark.dk/nyheder/uundgaaeligt-nettab-koster-elnetselskaber-dyrt"
RIGSREVISIONEN = "https://www.rigsrevisionen.dk/revisionssager-arkiv/2026/apr/beretning-om-energinets-udbygning-af-elnettet"


def fig(number, period, definition, source, url="", links=None):
    return {
        "number": number,
        "period": period,
        "definition": definition,
        "source": source,
        "url": url,
        "links": links or [],
    }


FIGURES = {
    "energi": {
        "note": (
            "405 mia. kr. er et samlet skøn for 2006–2026. Ingen dansk myndighed udgiver én samlet "
            "opgørelse for de 20 år. Beløbet pr. dansker er regnet med ca. 6,0 mio. danskere."
        ),
        "items": [
            fig("405 mia. kr.", "2006–2026", "Samlet skøn for grønne investeringer i strøm, net og varme. Ikke et årligt budget. Ingen myndighed udgiver én samlet 20-årsopgørelse.", "Ankre for delposterne, ikke en officiel total.", links=[
                ("KEFM 2026", KEFM_2026),
                ("Green Power Denmark", GPD_2024),
                ("Energinet årsrapport 2025", ENERGINET_AR_2025),
                ("Dansk Fjernvarme", FJERNVARME_2024),
                ("Energistyrelsen, sol", ENS_SOL),
                ("Biogas Danmark", BIOGAS_OUTLOOK),
                ("EUDP", EUDP_OM),
            ]),
            fig("Donut: 405 mia. kr.", "2006–2026", "Summen af de seks felter i investeringscirklen: vind 105, elnet 95, fjernvarme 80, sol 42, øvrige 78 og batterier 5 mia. kr. Delposterne er skøn.", "Samme ankre som 405 mia. kr.", links=[
                ("KEFM 2026", KEFM_2026),
                ("Green Power Denmark", GPD_2024),
                ("Energinet årsrapport 2025", ENERGINET_AR_2025),
                ("Dansk Fjernvarme", FJERNVARME_2024),
                ("Energistyrelsen, sol", ENS_SOL),
                ("Biogas Danmark", BIOGAS_OUTLOOK),
                ("EUDP", EUDP_OM),
            ]),
            fig("Ca. 67.500 kr.", "2006–2026", "Samlet pr. dansker i perioden 2006–2026. 405 mia. kr. fordelt på ca. 6,0 mio. danskere. Folketallet 1. januar 2026 er 6.025.603.", "Danmarks Statistik, FOLK1A", FOLK1A),
            fig("Ca. 270.000 kr.", "2006–2026", "Samme beløb for en familie på 4.", "Danmarks Statistik, FOLK1A", FOLK1A),
            fig("Ca. 144 TWh / 143.884 GWh", "2025", "Indenlandsk elforsyning. Donuttens total.", "Energistyrelsen, Energistatistik 2025", ENS_2025),
            fig("Sol og vind 59,0 %", "2025", "Andel af den indenlandske elforsyning. Øvrige felter: nettoimport 18,6 %, andet VE 16,5 %, affald 2,4 %, kul 1,7 %, gas 1,2 %, olie 0,6 %.", "Energistyrelsen, Energistatistik 2025, figur 17", ENS_2025),
            fig("2.636 MW havvind og 4.873 MW landvind", "Ultimo 2025", "Installeret vindkapacitet, brugt som anker for vindposten. Beløbet 105 mia. kr. er et skøn.", "KEFM, Energi- og forsyningspolitisk redegørelse 2026", KEFM_2026),
            fig("5,6 mia. kr. og 8,5 mia. kr.", "2024 og 2025", "Distributionsselskabernes investering i 2024 og Energinets realiserede investering i 2025. Anker for elnet, ikke hele 20-årsposten. Beløbet 95 mia. kr. er et skøn.", "Green Power Denmark og Energinet", links=[
                ("Green Power Denmark, 5,6 mia. kr. i 2024", GPD_2024),
                ("Energinet, integreret årsrapport 2025", ENERGINET_AR_2025),
            ]),
            fig("2.218 MW", "2024", "El-baseret varmeproduktion, en tredobling på fem år. Beløbet 80 mia. kr. er et skøn.", "Dansk Fjernvarme, på baggrund af tal fra Energistyrelsen", FJERNVARME_2024),
            fig("175.455 anlæg og 5.468 MW", "30. september 2026", "Solcelleanlæg og kapacitet. Beløbet 42 mia. kr. er et skøn.", "Energistyrelsen, solcelleudbygningen pr. 3. kvartal 2026", ENS_SOL),
            fig("12 mia. kr.", "Frem til 2024", "Biogas Danmarks opgørelse af investeringer i anlæg. Beløbet 28 mia. kr. er et skøn, der også nævner offentlig støtte.", "Biogas Danmark, Biogas Outlook 2025", BIOGAS_OUTLOOK),
            fig("Over 1.300 projekter og 7 mia. kr.", "Siden 2007", "EUDP-støtte. Beløbet 20 mia. kr. til forskning er et skøn.", "EUDP", EUDP_OM),
            fig("Ca. 430 MW", "2026", "Storskala batterier. Beløbet 5 mia. kr. er et skøn. Elbilbatterier er ikke talt med.", "Modo Energy", MODO_BATTERI),
            fig("Ca. 53 %, 36,6 og 78,5 mio. ton", "2024 mod 1990", "Fald i drivhusgasudledning siden 1990.", "Klimastatus og -fremskrivning 2026", KF26),
            fig("Op mod 94 mia. kr.", "Frem mod 2036–2041", "Energinets plan for 14 elmotorveje. Ikke med i de 405 mia. kr.", "Energinet", ENERGINET_GRID),
            fig("60 mia. kr.", "15 år fra 2034", "4 mia. kr. årligt til 2035-målet. Virkemidlerne er ikke konkret besluttet.", "Klima-, Energi- og Forsyningsministeriet", MAAL_2035),
            fig("Ca. 38 mia. kr.", "Aftaler siden 2020, opgjort 2023", "CCS-puljer, driftsstøtte pr. lagret ton CO₂.", "Aftale om styrkede rammevilkår for CCS, 20. september 2023", CCS_2023),
            fig("Ca. 8,5 mia. kr./år", "2022–2025, udsigt frem", "Lokalt elnet: fra 3,5 mia. kr. i 2022 til 7 mia. kr. i 2025.", "Green Power Denmark", GPD_2025),
            fig("Ca. 36 mia. kr. årligt og ca. 400 mia. kr.", "2025–2035", "36 mia. kr. årligt er Børsens gengivelse af AE og COWI. Ca. 400 mia. kr. over 11 år er et skøn, som hverken AE-analysen eller Børsen-artiklen skriver. Klimasikring: ca. 11 mia. kr./år.", "Børsen for 36 mia. kr. AE-analysen for klimasikring og som grundlag for skønnet.", links=[
                ("Børsen, 5. september 2025", "https://borsen.dk/nyheder/virksomheder/radgivere-forsvar-og-oprustning-fylder-ordrebogerne-pa-bekostning-af-gron-omstilling"),
                ("AE-analysen", AE_2025),
            ]),
            fig("Ca. 5,5 mia. kr.", "2026", "Klimabistand. FFL26: 5.469,3 mio. kr. Uden for de 405 mia. kr. Den tidligere samlede sum og beløbet pr. dansker er fjernet, fordi den grønne andel af EU-bidraget ikke har en kilde.", "Udenrigsministeriet, klimabistand", UM_2026),
            fig("12,1 mia. kr., 4,5 mia. kr. og 95 %", "2026 og 2028–2058", "Hjemtag fra EU’s genopretningsfond, bloktilskud til Grønland og statsgaranti ved Nuuk.", "Finansministeriet", links=[
                ("Genopretningsfonden, 12,1 mia. kr.", FM_GENOPRETNING),
                ("Finansloven 2026, bloktilskud", FM_GROENLAND),
                ("Statsgaranti ved Nuuk, 95 %", FM_NUUK),
            ]),
            fig("1,6 mia. kr.", "September 2025", "Energinets investering i fysisk og elektronisk sikring af ca. 350 el- og gasanlæg.", "Energinet", ENERGINET_SIKKERHED),
            fig("Ca. 1,1 mia. kr.", "30 år, oplyst februar 2026", "Afværge af radarforstyrrelser ved Energiø Bornholm.", "Klima-, Energi- og Forsyningsministeriet, svar til Folketinget", RADAR_BORNHOLM),
            fig("Ca. 4 mia. kr.", "2025–2026", "Flådeplanens ramme, herunder specialskib og undervandsdroner til kritisk undersøisk infrastruktur.", "Forsvarsministeriet, delaftale om flådeplanen", FLAADEPLAN),
            fig("1,2 mia. kr. og 100 mio. kr.", "2026", "Akutpakke til totalberedskab, heraf 100 mio. kr. til energisektoren.", "Klima-, Energi- og Forsyningsministeriet", BEREDSKAB),
            fig("Ca. 27 %", "Frem mod 2045", "Agora Energiewendes beregning for det tyske distributionsnet.", "Agora Energiewende", AGORA),
            fig("Knap 4 % og ca. 70 %", "2022 og april 2026", "Nettab i distributionsnettet, og andelen af Energinets forsinkede projekter.", "Green Power Denmark og Rigsrevisionen", links=[
                ("Green Power Denmark, nettab", NETTAB),
                ("Rigsrevisionen, april 2026", RIGSREVISIONEN),
            ]),
            fig("Over 40 %", "2025", "Biogas’ andel af det danske gasforbrug.", "Biogas Danmark, med tal fra Energinet", BIOGAS_ANDEL),
        ],
    },
    "sundhed": {
        "note": (
            "242,6 mia. kr. og 257,8 mia. kr. er ikke samme opgørelse. "
            "242,6 mia. kr. er offentlige sundhedsudgifter i 2025 efter Danmarks Statistik SHA1 "
            "(242.614 mio. kr., løbende priser). 257,8 mia. kr. er summen af OFF29-delposterne for "
            "COFOG-funktionen sundhedsvæsen i 2025. SHA1 følger sundhedsregnskabet. OFF29 følger "
            "offentlige udgifter efter formål. Beløb pr. dansker på siden er regnet med ca. 6,0 mio. danskere."
        ),
        "items": [
            fig("242,6 mia. kr.", "2025", "Offentlige sundhedsudgifter. Sidens nøgletal og 83 % af de samlede sundhedsudgifter.", "Danmarks Statistik, SHA1", SHA1),
            fig("Donut: 257,8 mia. kr.", "2025", "Summen af delposterne for sundhedsvæsen i Danmarks Statistiks opgørelse af offentlige udgifter efter formål. Delposterne summer til 257.797 mio. kr. Kilden opgiver 257.796 mio. kr. Forskellen er 1 mio. kr. og skyldes afrunding.", "Danmarks Statistik, OFF29", OFF29),
            fig("17,5 %", "2025", "Donuttens andel af alle offentlige udgifter, 1.472.839 mio. kr.", "Danmarks Statistik, OFF29", OFF29),
            fig("Ca. 40.400 kr.", "2025", "242,6 mia. kr. pr. dansker, regnet med ca. 6,0 mio. danskere.", "Danmarks Statistik, SHA1 og FOLK1A", FOLK1A),
            fig("Ca. 161.700 kr.", "2025", "Samme beløb for en familie på 4.", "Danmarks Statistik, FOLK1A", FOLK1A),
            fig("2,6 % og 6,3 mia. kr.", "2025", "Sundhedsfremme og forebyggelse, målt på funktion. SHA1 viser 6.335 mio. kr.", "Danmarks Statistik, SHA1", SHA1),
            fig("293,3 mia. kr. og ca. 48.900 kr.", "2025", "Samlede sundhedsudgifter inkl. egenbetaling og frivillige forsikringer. SHA1 viser 293.285 mio. kr.", "Danmarks Statistik, SHA1", SHA1),
            fig("80,7 mia. kr. og +49,9 %", "2010–2025", "Stigning i de offentlige sundhedsudgifter.", "Danmarks Statistik, SHA1", SHA1),
            fig("148,4 mia. kr. og 61,1 %", "2025", "Behandling, målt på funktion.", "Danmarks Statistik, SHA1", SHA1),
            fig("57,3 mia. kr.", "2025", "Sygepleje og personlig pleje, målt på funktion.", "Danmarks Statistik, SHA1", SHA1),
            fig("12,1 mia. kr. og 5,0 %", "2025", "Styring, ledelse og administration.", "Danmarks Statistik, SHA1", SHA1),
            fig("Ca. 42 mia. kr.", "Ikke angivet som ét år", "Ramme for 16 nye sygehusbyggerier. Nyt Hospital Nordsjælland: budget +44 % og 6 års forsinkelse.", "Rigsrevisionen og Sundhedsstrukturkommissionen (2024). Beløbet har ikke et direkte link på siden."),
            fig("19.700 og 24.600 årsværk", "2019 og 2025", "Ikke-patientrettede årsværk på sygehusene. Stigning 4.900. Sygeplejersker +537.", "Årsværkstallene har ikke et særskilt kildelink på siden."),
            fig("360.636 og 498.981", "2026 og 2040", "Danskere på 80 år og derover. Forskel 138.000.", "Danmarks Statistik, FOLK1A og FRDK126. Fremskrivningen har ikke et direkte link på siden.", FOLK1A),
            fig("Ca. 80.000", "Ikke angivet", "Voksne danskere med medicinoverforbrugshovedpine.", "Nationalt Videnscenter for Hovedpine. Kilden har ikke et direkte link eller et år på siden."),
        ],
    },
    "forsvar": {
        "note": (
            "Donutten og nøgletallet 67,2 mia. kr. følger OFF29 for 2025. "
            "Tabellen på siden deler de samme 67,2 mia. kr. efter en anden opdeling end cirklens felter. "
            "92,6 mia. kr. er finanslov 2026, ikke regnskab 2025. Beløb pr. dansker er regnet med ca. 6,0 mio. danskere."
        ),
        "items": [
            fig("67,2 mia. kr.", "2025", "Offentlige forsvarsudgifter. Cirklens total, afrundet fra 67.211 mio. kr. Kilden opgiver 67.210 mio. kr. Forskellen er 1 mio. kr. og skyldes afrunding.", "Danmarks Statistik, OFF29", OFF29),
            fig("2,0 % og 1.356 mio. kr.", "2025", "Civilforsvarets andel og beløb i OFF29.", "Danmarks Statistik, OFF29", OFF29),
            fig("Ca. 11.200 kr.", "2025", "67,2 mia. kr. pr. dansker.", "Danmarks Statistik, OFF29 og FOLK1A", FOLK1A),
            fig("92,6 mia. kr. og ca. 15.400 kr.", "Finanslov 2026", "Forsvar og beredskab på finansloven, pr. dansker.", "Finansministeriet, finanslov 2026. Beløbet har ikke et direkte link på siden."),
            fig("90,4 mia. kr.", "Finanslov 2026", "§ 12 Forsvarsministeriet.", "Finansministeriet, FL 2026. Kilden er nævnt, men uden et direkte link."),
            fig("2,2 mia. kr. og 1,2 mia. kr.", "2026", "§ 13 Samfundssikkerhed og Beredskab, plus akutpakke til totalberedskab.", "Ministeriet for Samfundssikkerhed og Beredskab. Beløbet har ikke et direkte link på siden."),
            fig("Ca. 3,5 % af BNP", "2026", "Forsvarsudgift efter NATO’s opgørelse.", "Procenten har ikke et særskilt kildelink på siden."),
            fig("365 mia. kr. og ca. 60.800 kr.", "2024–2033", "Ekstra ramme: forlig 197,5, Accelerationsfonden 121,8, yderligere styrkelse 43,4 og § 35-reserve 2,3 mia. kr.", "Forsvarsministeriet og Finansministeriet. Beløbet har ikke et direkte link på siden."),
            fig("22,5 mia. kr.", "2015", "Forsvarsudgifter, sammenlignet med 67,2 mia. kr. i 2025.", "Tabellen bag tallet for 2015 er ikke angivet."),
            fig("26,8 / 13,2 / 12,8 / 12,5 / 1,4 / 0,6 mia. kr.", "2025", "Sidens egen opdeling af de 67,2 mia. kr. Den følger ikke donuttens OFF29-felter.", "Opdelingen har ikke et særskilt kildelink på siden."),
            fig("Ca. 30.400", "2026K2", "Fuldtidsansatte i forsvaret.", "Danmarks Statistik, OBESK1. Året er ikke knyttet til tallet med et direkte link."),
            fig("14,0 mia. kr.", "2026", "Forventet militærhjælp til udlandet.", "Tallet har ikke et særskilt kildelink på siden."),
            fig("57,1 og 71,2 mia. kr.", "Ikke angivet som ét år", "Skøn for køb og 30 års drift af F-35, før og efter stigningen.", "Tallet har ikke et særskilt kildelink på siden."),
            fig("42.900", "Siden 1992", "Registrerede veteraner. Ca. 1 ud af 10 rammes af svær depression eller PTSD.", "Veterancentret (2026). Tallet har ikke et direkte link på siden."),
        ],
    },
    "fremtiden": {
        "note": (
            "Cirklen viser udvalgte områder fra Danmarks Statistiks oversigt over offentlige udgifter efter formål (OFF29). "
            "323,7 mia. kr. og cirklens 313,8 mia. kr. kommer fra to forskellige officielle opgørelser. "
            "Nøgletallet lægger 171,0 mia. kr. til undervisning, 125,3 mia. kr. til familie og børn "
            "og 27,5 mia. kr. til boligstøtte og boligbyggeri. Cirklens boligfelt er 17.558 mio. kr. "
            "Beløb pr. dansker er regnet med ca. 6,0 mio. danskere."
        ),
        "items": [
            fig("323,7 mia. kr.", "2025", "Nøgletal for børn, unge, uddannelse og bolig.", "Danmarks Statistik, OFF29", OFF29),
            fig("Donut: 313,8 mia. kr.", "2025", "Summen af de viste OFF29-poster, 313.777 mio. kr.", "Danmarks Statistik, OFF29", OFF29),
            fig("21,3 %", "2025", "Donuttens andel af alle offentlige udgifter.", "Danmarks Statistik, OFF29", OFF29),
            fig("Ca. 54.000 kr.", "2025", "323,7 mia. kr. pr. dansker.", "Danmarks Statistik, FOLK1A", FOLK1A),
            fig("Ca. 215.800 kr.", "2025", "Samme beløb for en familie på 4.", "Danmarks Statistik, FOLK1A", FOLK1A),
            fig("+27,4 %", "2015–2025", "Stigning i det offentlige beløb.", "Procenten har ikke et særskilt kildelink på siden."),
            fig("171,0 / 125,3 / 27,5 mia. kr.", "2025", "Undervisning, familie og børn, boligstøtte og boligbyggeri.", "Danmarks Statistik, OFF29. Boligtallet 27,5 mia. kr. er bredere end cirklens boligfelt.", OFF29),
            fig("35,5 mia. kr.", "2015", "Videregående uddannelse, sammenlignet med 44,3 mia. kr.", "Tallet for 2015 har ikke et særskilt kildelink på siden."),
            fig("43.400", "September 2025", "Unge uden job og uddannelse.", "Arbejderbevægelsens Erhvervsråd, tænketank, ikke officiel kilde.", "https://via.ritzau.dk/pressemeddelelse/15055243/over-43000-unge-er-uden-job-og-uddannelse-politisk-malsaetning-misset-med-5000-personer?publisherId=13560159&lang=da"),
            fig("Knap 28 % og ca. 7 %", "Ikke angivet", "Andel af økonomien og af eleverne i specialtilbud i folkeskolen.", "Arbejderbevægelsens Erhvervsråd for økonomiandelen. VIVE for elevandelen.", "", links=[
                ("Arbejderbevægelsens Erhvervsråd", "https://via.ritzau.dk/pressemeddelelse/14761110/28-procent-af-folkeskolens-okonomi-gar-til-7-procent-af-eleverne?publisherId=13560159&lang=da"),
                ("VIVE", "https://www.vive.dk/da/udgivelser/vives-kommunetal-20255-nye-inklusionstal-for-skoleaaret-2024-2025-4vl8y1kx/"),
            ]),
            fig("2,5 %, 5,4 og 6,1", "Fem år; 2018/19 og 2024/25", "2,5 % er stigningen i enhedsudgift pr. elev på almenområdet. 5,4 og 6,1 er gennemsnitlige afgangskarakterer for elever med ordblindhed.", "Arbejderbevægelsens Erhvervsråd for 2,5 %. Undervisningsministeriet for karaktererne.", "", links=[
                ("Arbejderbevægelsens Erhvervsråd", "https://via.ritzau.dk/pressemeddelelse/14761110/28-procent-af-folkeskolens-okonomi-gar-til-7-procent-af-eleverne?publisherId=13560159&lang=da"),
                ("Undervisningsministeriet", "https://uvm.dk/aktuelt/nyheder/2025/oktober/251006-elever-med-ordblindhed-faar-hoejere-karakterer-ved-folkeskolens-afgangsproever/"),
            ]),
            fig("900.000 kr./år og 30,4 år", "2025 for alderen", "Indkomstkrav for lån til 60 m² i København, og gennemsnitsalder for førstegangsfødende kvinder. Indkomstkravet har ikke et særskilt kildelink på siden.", "", links=[("Danmarks Statistik, FOD11", "https://www.statistikbanken.dk/FOD11")]),
            fig("22 %", "2025/26", "Folkeskoleelever med over 10 % fravær.", "Undervisningsministeriet, 20. november 2026.", "https://via.ritzau.dk/pressemeddelelse/15302269/nye-tal-elevfravaeret-i-folkeskolen-fortsaetter-med-at-stige?publisherId=13559324&lang=da"),
            fig("+114,1 %, +91,4 %, +84,5 %, +57,9 %", "2015K2–2026K2", "Prisstigning på ejerboliger.", "Danmarks Statistik, EJ56", EJ56),
            fig("297,7 mio. kr. og 643 mio. kr.", "2025", "Skatteministeriets regning til Kammeradvokaten og statens samlede forbrug.", "Skatteudvalget og Økonomistyrelsen. Beløbet har ikke et direkte link på siden."),
            fig("1,51", "2025", "Samlet fertilitet. Danmarks Statistik opgiver 1.506 pr. 1.000 kvinder, vist som 1,51. 2024: 1,47. Reproduktionsniveau ca. 2,1. Sidst over 2,1 i 1968, hvor tallet var 2,12.", "Danmarks Statistik, FERT1", FERT1, links=[
                ("Danmarks Statistik, FERT1", FERT1),
                ("Danmarks Statistik, fertilitet", "https://www.dst.dk/da/Statistik/emner/borgere/befolkning/fertilitet"),
                ("World Bank via FRED", "https://fred.stlouisfed.org/series/SPDYNTFRTINDNK"),
            ]),
            fig("1.210.680 / 1.096.266 / 114.414 / 492.484", "2006–2025", "Fødte, døde, fødselsoverskud og nettoindvandring.", "Danmarks Statistik, HISB3 og FOD11.", HISB3),
            fig("Omkring 30 år", "Ikke et enkelt år", "Kvinders frugtbarhed er nogenlunde stabil til omkring 30 år og falder derefter. Faldet bliver mere stejlt fra midten af 30’erne.", "Videnskab.dk, 16. januar 2023", "https://videnskab.dk/krop-sundhed/falder-fertiliteten-efter-35-aarsalderen/"),
            fig("30,4 år og 10 %", "2025", "Gennemsnitsalder for førstegangsfødende kvinder. 2008: 28,8 år. Andel af førstegangsfødende under 25 år, afrundet. 2008: 21 %.", "", links=[("Danmarks Statistik, FOD11", "https://www.statistikbanken.dk/FOD11"), ("Danmarks Statistik, FODPM", "https://www.statistikbanken.dk/FODPM")]),
            fig("6.336 børn og ca. 11 %", "2025", "Børn født efter fertilitetsbehandling. Cirka hvert niende barn. I 2020: 5.410 børn, cirka 9 %.", "Sundhedsdatastyrelsen via DR", "https://www.dr.dk/nyheder/indland/mere-end-hvert-syvende-barn-kommer-nu-til-verden-efter-fertilitetsbehandling"),
            fig("230 mio. kr.", "Siden 2024", "Samlet afsat og tilført til et forbedret tilbud på landets 9 offentlige fertilitetsklinikker. Op til seks forsøg til første og andet barn. Barn nummer to gratis fra 1. december 2024.", "Svar om fertilitetsbehandling, 3. november 2026", "https://app-rsjdxp-cms-prod-001.azurewebsites.net/media/xabnn5ju/frr-083-26-frr-spml-om-fertilitetsbehandling-stillet-af-peter-westermann.pdf"),
        ],
    },
    "natur": {
        "note": (
            "Cirklen summer til 21,1 mia. kr. i 2025. Miljøbeskyttelse er 14,0 mia. kr. "
            "og landbrug m.v. er 7,1 mia. kr. Danmarks Statistik opgiver 13.976 mio. kr. "
            "og 7.142 mio. kr. 14,0 og 7,1 er afrundinger. "
            "Beløb pr. dansker er regnet med ca. 6,0 mio. danskere."
        ),
        "items": [
            fig("21,1 mia. kr.", "2025", "Offentlige udgifter til miljøbeskyttelse og landbrug m.v. Donuttens total, 21.117 mio. kr.", "Danmarks Statistik, OFF29", OFF29),
            fig("1,43 %", "2025", "Andel af alle offentlige udgifter. Både cirklen og teksten viser 1,43 %.", "Danmarks Statistik, OFF29", OFF29),
            fig("Ca. 3.520 kr.", "2025", "21,1 mia. kr. pr. dansker.", "Danmarks Statistik, OFF29 og FOLK1A", FOLK1A),
            fig("14,0 og 7,1 mia. kr.", "2025", "Miljøbeskyttelse og landbrug, skovbrug, fiskeri og jagt, afrundet.", "Danmarks Statistik, OFF29", OFF29),
            fig("43 mia. kr.", "Ikke angivet som ét år", "Den Grønne Trepart, afsat til at omlægge jord.", "Ministeriet for Natur og Dyrevelfærd. Beløbet har ikke et direkte link eller et år på siden."),
            fig("1,5 %", "Efter 27 år", "Andel af det sårbare drikkevandsareal, der er beskyttet.", "Procenten har ikke et særskilt kildelink på siden."),
            fig("6.597 kr.", "2026", "Familiens vandregning. Stigning 5 %. Forbrug 97 liter pr. person pr. dag.", "DANVA, Vand i tal 2026. Beløbet har ikke et direkte link på siden."),
            fig("52,9 %, 15,6 %, 12,2 %, 3,7 %", "1. oktober 2025–30. september 2026", "Pesticidrester, PFAS-fund, pesticider over grænseværdien og PFAS over kravværdien i vandværksindtag. 973 af 1.841 indtag.", "GEUS boringskontrol. Kilden er nævnt, men uden et direkte link."),
            fig("6–18 mia. kr. om året", "Ikke angivet som ét år", "Anslået pris for efterfølgende rensning.", "Miljøministeriet. Kilden er nævnt, men uden et direkte link."),
            fig("Ca. 60 %", "Ikke angivet", "Danmarks areal som dyrket landbrug med årlig EU-støtte.", "År og kilde er ikke angivet med et særskilt link på siden."),
            fig("Godt 2.200 km²", "Sidst i august 2026", "Iltsvind. Kraftigt iltsvind steg fra 16 % i juli til 48 % i august.", "DCE – Aarhus Universitet. Kilden er nævnt, men uden et direkte link."),
            fig("1,18 mia. kr.", "Første runde", "Beløb til de 10 generationsforureninger.", "Danske Regioner. Beløbet har ikke et direkte link eller et år på siden."),
        ],
    },
    "folkestyre": {
        "note": (
            "178,8 mia. kr. er OFF29 for generelle offentlige tjenester i 2025, 178.787 mio. kr. "
            "1.472,8 mia. kr. er hele den offentlige sektors udgifter samme år, afrundet fra 1.472.839 mio. kr. "
            "Beløb pr. dansker er regnet med ca. 6,0 mio. danskere."
        ),
        "items": [
            fig("178,8 mia. kr.", "2025", "Generelle offentlige tjenester. Donuttens total.", "Danmarks Statistik, OFF29", OFF29),
            fig("12,1 %", "2025", "Andel af alle offentlige udgifter.", "Danmarks Statistik, OFF29", OFF29),
            fig("Ca. 29.800 kr.", "2025", "178,8 mia. kr. pr. dansker.", "Danmarks Statistik, OFF29 og FOLK1A", FOLK1A),
            fig("1.472,8 mia. kr.", "2025", "Hele den offentlige sektors udgifter. Ca. 245.500 kr. pr. dansker.", "Danmarks Statistik, OFF29", OFF29),
            fig("+25,8 %", "2015K2–2026K2", "Flere fuldtidsbeskæftigede i generelle offentlige tjenester, fra 55.771 til 70.165.", "Danmarks Statistik, OBESK1. Tabellen har ikke et direkte link på siden."),
            fig("71,4 %", "Ti år", "Vækst i udøvende og lovgivende organer, skat og finans. Tabellen siger fra 30,6 mia. kr. i 2015.", "Tallet for 2015 har ikke et særskilt kildelink på siden."),
            fig("230,9 / 797,4 / 124,3 / 1.078,7 / 87,1 / 233,2 mia. kr.", "År ikke angivet", "Løn og bruttoudgifter for kommuner, stat og regioner/sociale kasser.", "Danmarks Statistik, OFF3. Året er ikke knyttet til tallene med et direkte link."),
            fig("786.100 og 58.123", "2. kvartal 2026", "Offentligt fuldtidsbeskæftigede, og flere end i 2015.", "Danmarks Statistik, OBESK1. Tabellen har ikke et direkte link på siden."),
            fig("+8,0 % og −2,3 %", "2015K2–2026K2", "Vækst i hele den offentlige beskæftigelse, og fald i undervisning.", "Danmarks Statistik, OBESK1. Tabellen har ikke et direkte link på siden."),
            fig("46,8 % og 44,9 %", "2025 og 2024", "Omgørelsesprocent i Ankestyrelsen på socialområdet.", "Ankestyrelsen. Kilden er nævnt, men uden et direkte link."),
            fig("49 projekter, 11,6 mia. kr., 28,6 %", "År ikke angivet", "Statens It-råds igangværende projekter og andel i forhøjet risiko.", "Statens It-råd. Kilden er nævnt, men uden et direkte link eller et år."),
            fig("7.125", "2025", "Sager afsluttet af Ombudsmanden.", "Folketingets Ombudsmand. Kilden er nævnt, men uden et direkte link."),
            fig("4.647 og 2.432", "2001 og 2025", "Byrådsmedlemmer.", "Tallet har ikke et særskilt kildelink på siden."),
            fig("+10.000, +80 % og −5.900", "2007–2023", "Flere akademikere i kommunerne, og fald i samlet kommunal beskæftigelse.", "AE og KRL. Tallene har ikke et direkte link på siden."),
            fig("24 selskaber", "31. januar 2026", "Selskaber som staten ejer helt eller delvist.", "Tallet har ikke et særskilt kildelink på siden."),
            fig("2 af 14 og 4 anbefalinger", "2025 og marts 2026", "GRECO om regeringens topledelse og folketingsmedlemmer.", "GRECO. Kilden er nævnt, men uden et direkte link."),
        ],
    },
}


def source_html(item: dict) -> str:
    if item.get("links"):
        parts = [
            f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
            for label, url in item["links"]
        ]
        prefix = f'{item["source"]} ' if item["source"] else ""
        return prefix + ", ".join(parts)
    label = item["source"]
    if item["url"]:
        return f'<a href="{item["url"]}" target="_blank" rel="noopener">{label}</a>'
    return label


def figure_box(key: str) -> str:
    block = FIGURES[key]
    rows = []
    for item in block["items"]:
        rows.append(
            "<li>"
            f"<strong>{item['number']}</strong>"
            f"<span>{item['period']}. {item['definition']}</span>"
            f"<span>Kilde: {source_html(item)}</span>"
            "</li>"
        )
    items = "\n            ".join(rows)
    return f"""
    <section class="section update-band">
      <div class="wrap">
        <details class="update-box">
          <summary>Senest opdateret og definitioner</summary>
          <p>Senest opdateret: 1. januar 2027</p>
          <p>{block["note"]}</p>
          <ul class="update-list">
            {items}
          </ul>
          <p><a href="/metode">Metode og kilder</a></p>
        </details>
      </div>
    </section>
"""
