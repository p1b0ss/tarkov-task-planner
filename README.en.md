# Tarkov Task Planner

A local Windows tool for *Escape from Tarkov*: drop in a screenshot of your task list, OCR the task names, plot the objectives on the map, then pick a spawn point and an extract to get a suggested visit order for the raid.

Free, no account, no screenshot uploads. All data stays on your machine.

> Unofficial fan tool, not affiliated with Battlestate Games.
> Based on [xxtra1112/eft-task-assistant](https://github.com/xxtra1112/eft-task-assistant) (MIT). This fork adds full task-table OCR, one-raid route planning, boss spawn clustering, a portable exe and network fallback.

## Download

Get `TarkovTasks-1.4.2-portable.zip` from [Releases](https://github.com/p1b0ss/tarkov-task-planner/releases) and run `TarkovTasks.exe`.

- Windows 10 / 11 x64;
- Google Chrome recommended (the UI opens in a Chrome app window), otherwise your default browser is used;
- First launch needs internet to sync task and map data; afterwards cached maps work offline.

## Features

- **Screenshot recognition** — drag, paste or import a screenshot; supports the full all-trader task table and single-trader task pages.
- **Map markers** — quest objectives, locations, PMC/Scav extracts, transits and possible boss spawns, with floor filtering.
- **Suggested route** — choose a map, click your spawn point, pick an extract; every unfinished task with coordinates is included and ordered, key-locked tasks are skipped, kill/eliminate objectives are not marked or routed, and the chosen spawn point gets a green pin on the map.
- **Packing list** — per map, a checklist of keys, markers (e.g. MS2000) and items to place, with counts and the tasks that need them.
- **Boss clustering** — nearby spawn points collapse into one icon with a count; click to spread them out and show boss names.
- **Local first** — tasks, map cache and logs live in `data\` next to the exe; no accounts and no cloud OCR.

## Build from source

```powershell
.\.venv\Scripts\python.exe main.py --data-dir "<repo>\data" --no-browser --port 8765
```

Run the tests with `python -m pytest -q`.

## Data sources and license

- Code: MIT, see [LICENSE](LICENSE).
- Map artwork and coordinates: Tarkov.dev / Shebuka, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — **non-commercial only**.
- RE3MR reference images: personal, local, non-commercial viewing only.
- EFT trademarks and game assets belong to Battlestate Games; this project ships no game files and is not endorsed by them.

This project is distributed **for free only** and must not be sold. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
