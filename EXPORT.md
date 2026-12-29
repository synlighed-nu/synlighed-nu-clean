# Eksport af Synlighed Nu

Kildekode fra branch `cursor/six-circle-badges-dcf7`, commit `9697c3e`. Zip'en indeholder repoet uden `.git`, `node_modules`, build-mappen `public/`, den lokale database `.pglite/` og videofilerne. Plakatbillederne ligger i zip'en under `assets/video/`.

## Mediefiler uden for zip'en

Hver film ligger som sin egen fil. Læg den i repoet på den præcise sti herunder. Filnavnet skal være uændret.

| Fil | Sti i repoet |
| --- | --- |
| `synlighednu-industrimoenstret-16x9.mp4` | `assets/video/synlighednu-industrimoenstret-16x9.mp4` |
| `synlighednu-energicirklen-16x9.mp4` | `assets/video/synlighednu-energicirklen-16x9.mp4` |
| `synlighednu-sundhedscirklen-16x9.mp4` | `assets/video/synlighednu-sundhedscirklen-16x9.mp4` |
| `synlighednu-forsvarscirklen-16x9.mp4` | `assets/video/synlighednu-forsvarscirklen-16x9.mp4` |
| `synlighednu-fremtidscirklen-16x9.mp4` | `assets/video/synlighednu-fremtidscirklen-16x9.mp4` |
| `synlighednu-naturcirklen-16x9.mp4` | `assets/video/synlighednu-naturcirklen-16x9.mp4` |
| `synlighednu-folkestyrecirklen-16x9.mp4` | `assets/video/synlighednu-folkestyrecirklen-16x9.mp4` |

Filmene er under 20 MB og er ikke omkodet.

## Framework og version

Sitet bruger ikke et frontend-framework. Siderne er statisk HTML, CSS og JavaScript. `tools/build_pages.py` genererer HTML'en.

- Node.js til build, API og lokal server. `package.json` låser ikke en Node-version. `pg` kræver Node 16 eller nyere.
- Python 3 til `tools/build_pages.py`.
- Afhængigheder: `@electric-sql/pglite` 0.6.4 og `pg` 8.23.1.

## Build og output

```bash
npm install
npm run build
```

`npm run build` kører `python3 tools/build_pages.py && node scripts/copy-public.mjs && node scripts/migrate.mjs`.

Output-mappen er `public/`. `vercel.json` sætter `outputDirectory` til `public`.

Lokalt kan sitet køres med `npm start` (`node server.mjs`) på port 4173. Afstemningen svarer på `/api/energi-gaet`.

## Afhængigheder af Grok Build

De statiske sider kan vises uden Grok Build. Afstemningen i `/energi#sammenlign` kan ikke gemme stemmer varigt uden en database.

- `cursor-app.json` med `"database": "postgres"` får Grok Build til at oprette Postgres og sætte `DATABASE_URL`.
- `scripts/migrate.mjs` kører kun, når `DATABASE_URL` er sat. Den bruger `DATABASE_URL_UNPOOLED`, hvis den findes, ellers `DATABASE_URL`. Migrationen opretter tabellen `poll_counts`.
- `lib/db.mjs` læser `DATABASE_URL`. Uden den falder den tilbage til PGlite. Lokalt gemmes PGlite i `.pglite/`. Hvis `CURSOR_APP_ID` er sat, og `DATABASE_URL` mangler, fejler databasen i stedet for at falde tilbage.
- `CURSOR_APP_ID` sættes af Grok Build i den udgivne app. Den er ikke en hemmelighed, brugeren selv skal oprette.
- API-ruten er `api/energi-gaet.js`. Browseren kalder `GET` og `POST` på `/api/energi-gaet` fra `js/energi.js`.
- Den private adgang med login i Grok Bot ligger i hostingen, ikke i kildekoden.

## Kørsel på Vercel

De færdige HTML-sider ligger i repoets rod. `vercel.json` sætter framework til Other (`null`), springer install og build over og serverer roden som statisk site. Filmene ligger i `assets/video/`.

Afstemningen i `/energi#sammenlign` har ingen database på Vercel endnu. Quizzen virker i browseren, og sektionen viser «Afstemningen åbner snart.» Der vises ingen stemmetal.

Grok Bots private login følger ikke med. På Vercel er sitet offentligt, medmindre der sættes en separat adgangsbegrænsning op.
