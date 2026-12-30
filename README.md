# Synlighed Nu

Statisk hjemmeside for borgerbevægelsen Synlighed Nu (SynlighedNu).

Sitet er bygget til at blive serveret i roden af `https://www.synlighed.nu`.

## Sider

- `/` forsiden
- `/energi`
- `/sundhed`
- `/forsvar`
- `/fremtiden`
- `/natur`
- `/folkestyre`
- `/inspiration`
- `/visioner`

## Lokalt

```bash
python3 tools/serve.py
```

Åbn derefter `http://127.0.0.1:4173`.

Siderne kan genbygges med:

```bash
python3 tools/build_pages.py
```

Hver side har en dansk oplæsning med knappen «Lyt til siden». Manuskripterne ligger i `assets/audio/<side>.txt`, og lydfilerne kan genskabes med:

```bash
pip install edge-tts
python3 tools/generate_audio.py
```

## Vercel

Vercel serverer de færdige HTML-filer i repoets rod. Der køres hverken Next.js-build eller database-migration.

Afstemningen i `/energi#sammenlign` gemmer ikke stemmer, før der er en database. Quizzen og sammenligningen virker i browseren, og sektionen viser «Afstemningen åbner snart.»

Ingen cookies, ingen formularer og intet samtykkebanner. Besøgstal måles med Vercel Web Analytics, som er cookie-fri.
