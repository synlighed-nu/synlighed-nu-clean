# Synlighed Nu

Statisk hjemmeside for borgerbevægelsen Synlighed Nu (SynlighedNu).

Sitet er bygget til at blive serveret i roden af `https://synlighed.nu`.

## Sider

- `/` forsiden
- `/energi`
- `/sundhed`
- `/forsvar`
- `/fremtiden`
- `/natur`
- `/folkestyre`

## Lokalt

```bash
python3 tools/serve.py
```

Åbn derefter `http://127.0.0.1:4173`.

Siderne kan genbygges med:

```bash
python3 tools/build_pages.py
```

## Vercel

Vercel serverer de færdige HTML-filer i repoets rod. Der køres hverken Next.js-build eller database-migration.

Afstemningen i `/energi#sammenlign` gemmer ikke stemmer, før der er en database. Quizzen og sammenligningen virker i browseren, og sektionen viser «Afstemningen åbner snart.»

Ingen cookies, ingen formularer og ingen tracking.
