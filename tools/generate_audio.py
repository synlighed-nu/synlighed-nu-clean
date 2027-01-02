#!/usr/bin/env python3
"""Generate Danish page narration with Microsoft neural voice Christel."""

from __future__ import annotations

import asyncio
from pathlib import Path

import edge_tts
from edge_tts.exceptions import EdgeTTSException, IncompleteAudio, NoAudioReceived

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "assets" / "audio"
VOICE = "da-DK-ChristelNeural"
RATE = "-5%"
PAGES = (
    "forside",
    "energi",
    "sundhed",
    "forsvar",
    "fremtiden",
    "natur",
    "folkestyre",
    "inspiration",
    "visioner",
    "metode",
    "om",
    "energi-loesninger",
    "energi-omraader",
    "energi-klimamaal",
    "energi-forude",
    "energi-regnskabet",
    "energi-agilt",
    "fremtiden-bolig",
    "fremtiden-faerre-boern",
    "fremtiden-bolig-alder-fertilitet",
    "fremtiden-daginstitutioner",
    "fremtiden-skole-og-uddannelse",
    "vi-har-spurgt",
    "nyt",
)


async def synthesize(text: str, output: Path, attempts: int = 6) -> None:
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            communicate = edge_tts.Communicate(
                text,
                VOICE,
                rate=RATE,
                max_retries=4,
                retry_delay=2.0,
            )
            await communicate.save(str(output))
            if output.stat().st_size < 1000:
                raise NoAudioReceived("Generated file is too small")
            return
        except (EdgeTTSException, IncompleteAudio, NoAudioReceived, OSError) as error:
            last_error = error
            if output.exists():
                output.unlink()
            if attempt == attempts:
                break
            await asyncio.sleep(min(2 ** attempt, 20))
    raise RuntimeError(f"Could not generate {output.name}") from last_error


async def main() -> None:
    AUDIO.mkdir(parents=True, exist_ok=True)
    for slug in PAGES:
        script = AUDIO / f"{slug}.txt"
        target = AUDIO / f"{slug}.mp3"
        text = script.read_text(encoding="utf-8").strip()
        if target.exists() and target.stat().st_size > 1000:
            print(f"Skipping {target.relative_to(ROOT)} (already generated)", flush=True)
            continue
        print(f"Generating {target.relative_to(ROOT)} …", flush=True)
        await synthesize(text, target)
        print(f"Wrote {target.relative_to(ROOT)} ({target.stat().st_size} bytes)", flush=True)
        await asyncio.sleep(1.5)


if __name__ == "__main__":
    asyncio.run(main())
