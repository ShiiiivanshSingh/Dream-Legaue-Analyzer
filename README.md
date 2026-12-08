# Dream League Analyzer

Load your Dream League match history and see where you win, where you struggle, and how your recent games compare with your usual form.

## Use it

1. Open `index.html` in a browser, or host it (see below).
2. Get your match file (see the How it works tab in the app, or the steps below).
3. Press **Load my matches** and choose `dll_matches.json`.

Your file is only read in your own browser. Nothing is uploaded.

## Getting your match file

1. Install Python 3, then run `pip install requests` once.
2. Open `scraper/dll_scarper.py` and change `TID` to your tracker ID (the code after `?id=` in your tracker link).
3. Run `python3 scraper/dll_scarper.py`. It saves `dll_matches.json` in the folder you ran it from.

The tracker only keeps about a year of matches.

## Host it on GitHub Pages

1. Create a repo and upload `index.html` (the other files are optional).
2. Settings, then Pages, choose the main branch, save.
3. Your site appears at `https://YOUR-NAME.github.io/REPO-NAME`.

Do not upload `dll_matches.json`. The included `.gitignore` keeps it out of git.

## What is in this folder

- `index.html`: the whole app in one file, with the helper script built in.
- `scraper/dll_scarper.py`: downloads your matches from the tracker.
- `extras/inspect_data.py`: prints the fields in your match file.
- `extras/terminal_summary.py`: a plain-text summary of your stats, if you prefer the terminal.
