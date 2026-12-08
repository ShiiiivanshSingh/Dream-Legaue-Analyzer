<div align="center">

![Dream League Analyzer](https://capsule-render.vercel.app/api?type=transparent&height=100&color=gradient&text=dream%20league%20analyzer&animation=fadeIn&textBg=false)

[![Live Site](https://img.shields.io/badge/Open-Live%20Site-4A7CF7?style=for-the-badge&logo=github&logoColor=white)](https://shiiiivanshsingh.github.io/Dream-Legaue-Analyzer/)

</div>

Dream League's tracker shows you a long list of matches and that's it. It never tells you *why* you keep losing:

<br>

- The **win %** on the tracker quietly ignores draws, so the number looks better than your real record.
- **Forfeits** and early endings get mixed in with real games, which throws off every other stat.
- There's no way to tell if you're actually improving or just having a good week.

> This site loads your match history, counts it properly, and shows where you win, where you struggle, and how your recent games compare with your usual form. Everything runs in your browser and nothing gets uploaded.

## How to actually use it???

Live site: **https://shiiiivanshsingh.github.io/Dream-Legaue-Analyzer/**

The site needs a match file first, and getting it needs **Python 3**.

[![Download Python](https://img.shields.io/badge/Download-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)

Verify the installation:

```bash
python3 --version
```

### 1. Clone the repository

```bash
git clone https://github.com/ShiiiivanshSingh/Dream-Legaue-Analyzer.git
cd Dream-Legaue-Analyzer
pip install requests
```

or alternatively click here,

[![Clone Repo](https://img.shields.io/badge/Clone-Repo-blue?style=for-the-badge&logo=github)](https://github.com/ShiiiivanshSingh/Dream-Legaue-Analyzer/archive/refs/heads/main.zip)

### 2. Get your match file

Open `scraper/dll_scarper.py` and change `TID` to your own tracker ID (the code after `?id=` in your tracker link). Then run:

```bash
python3 scraper/dll_scarper.py
```

It saves a file called `dll_matches.json` in the folder you ran it from.

> **Troubleshooting:** If you see `No such file or directory`, you're running the command from the wrong folder. Use `cd` to get into the project directory first. If it prints `HTTP 403`, wait a few minutes and run it again.

### 3. Open the site and load it

Go to the [live site](https://shiiiivanshsingh.github.io/Dream-Legaue-Analyzer/), press **Load my matches**, and pick `dll_matches.json`.

Example Output:

<div align="center">

<!-- add a screenshot of the site here -->

</div>

## What's inside

- **Overview:** your record, biggest weaknesses and strengths, win rate by possession, goal timing, finishing, sessions and divisions.
- **Recent form:** pick the last 10, 20, 30 or 50 games (or the last day or session) and see what changed compared with everything before it.
- **Match log:** your last 60 games, tap one to see the goals by minute.
- **How it works:** where to get your file, how to read the results, and the helper script.
- **Count forfeits:** a button in the header. It's off by default so the numbers only cover games that were really played.

## Caveats

- This relies on the tracker's unofficial API, which isn't documented and could change without notice.
- The tracker only keeps about a year of matches, so older games won't show up even though your total played number is higher.
- A "forfeit" here means a game where the goals don't add up to the final score (usually an awarded win or an early finish). It's a good guess, not a perfect one.
- The scraper has to run on your own computer because the tracker's API only accepts requests from its own website.
- Patterns are clues, not proof. More possession and more wins go together, but one doesn't necessarily cause the other.

> MIT License was used in this project.

> made by shivansh, dec 8
