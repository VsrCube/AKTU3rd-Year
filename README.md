# AKTU Semester 3 Finals — Study Archive

**Live Site:** https://aktu-sem3-study-archive.vercel.app  
*(Direct links: [Study Path](https://aktu-sem3-study-archive.vercel.app/) · [Archive Summary](https://aktu-sem3-study-archive.vercel.app/Archive%20Summary.html))*

Offline-first study archive organizing **6 AKTU B.Tech Semester 3 subjects** with Previous Year Question Papers (PYQs), unit-wise PYQs and solutions, Gateway Classes notes & one-shot video links, and publicly shared MultiAtoms material—all linked from clickable HTML index pages.

> **Quick Start:** Open [`index.html`](./index.html) (redirects straight to Study Path), or see [`STARTUP_GUIDE.md`](./STARTUP_GUIDE.md) to run locally and publish to GitHub / GitHub Pages.

---

## Subjects Included

*(Latest papers listed first: `2025-26`, `2024-25`, and `2023-24` use current **B-series** codes; older papers use prior **K-series** codes. Counts from `00 Archive summary.txt`.)*

| # | Subject | Code | PYQ PDFs | Gateway Note PDFs | Video Links | MultiAtoms PDFs | Folder Size |
| - | ------- | ---- | -------: | ----------------: | ----------: | --------------: | ----------: |
| 01 | Computer Organization and Architecture | `BCS302` | 6 | 8 | 5 | 0 | `139 MB` |
| 02 | Data Structures | `BCS301` | 6 | 25 | 6 | 0 | `332 MB` |
| 03 | Discrete Structures and Theory of Logic | `BCS303` | 6 | 5 | 5 | 0 | `179 MB` |
| 04 | Digital Electronics | `BOE310` | 5 | 4 | 5 | 1 | `103 MB` |
| 05 | Python Programming | `BCC302` | 6 | 5 | 5 | 0 | `39 MB` |
| 06 | Technical Communication | `BAS301` | 6 | 5 | 6 | 0 | `24 MB` |

Each subject folder also includes **Unit-wise PYQs** and **Unit-wise Solutions** (`06 TC` additionally includes `Legacy Solutions/`).

---

## Main Entry Points

- **`index.html`** — **Single starting point** (opens Study Path immediately, works on GitHub Pages and `http://127.0.0.1:4174/`).
- **`Study Resources.html`** — Complete unit-by-unit Study Path (`177` resources).
- **`Archive Summary.html`** — Searchable full resource library (`1.4 MB`).
- **`00 START HERE.html`** — Simple plain-HTML folder launcher (fallback).
- **`00 Archive summary.txt`** — Plain-text inventory summary.
- **`favicon.svg`** — Browser icon for the local archive pages.

---

## Folder Structure

```text
AKTU Semester 3 Finals/
├── 00 START HERE.html
├── Study Resources.html
├── Archive Summary.html
├── 00 Archive summary.txt
├── favicon.svg
├── README.md
├── STARTUP_GUIDE.md
├── .gitignore
├── COA UNIT 1 MULTI ATOMS (1).pdf          # 18 MB
├── DS UNIT 5 MULTI ATOMS.pdf               # 37 MB
├── 01 COA (BCS302) - Computer Organization and Architecture/
├── 02 DS (BCS301) - Data Structures/
├── 03 DSTL (BCS303) - Discrete Structures and Theory of Logic/
├── 04 DE (BOE310) - Digital Electronics/
├── 05 PP (BCC302) - Python Programming/
└── 06 TC (BAS301) - Technical Communication/
```

Inside each subject folder:
- `PYQs/` — Downloaded question papers + `00 Open papers.html`
- `Unit-wise PYQs/` — Questions sorted by unit
- `Unit-wise Solutions/` — Unit-wise answer sheets
- `Gateway Classes - Notes/` — Offline PDFs + `00 Open resources.html`
- `Gateway Classes - One Shot Videos/` — Online video links + `00 Open resources.html`
- `MultiAtoms - Notes/` — Publicly published free materials & official links

---

## Running Locally

### Quickest (no server)
Double-click `00 START HERE.html` or `Study Resources.html` to open it in your browser.

### Recommended (local HTTP server)
```bash
python3 -m http.server 4174 --bind 127.0.0.1 --directory "."
```
Then open:
- http://127.0.0.1:4174/00%20START%20HERE.html
- http://127.0.0.1:4174/Study%20Resources.html
- http://127.0.0.1:4174/Archive%20Summary.html

Full cross-platform steps and GitHub upload instructions are in [`STARTUP_GUIDE.md`](./STARTUP_GUIDE.md).

---

## GitHub Notes & Large Files

- **`.gitignore` excludes `WhatsApp Unknown*.zip` (`340 MB`)** because GitHub rejects regular Git files over **100 MB**. It also ignores `.solution-work/` and `*/.yearly-solutions/`.
- **3 PDFs are between 50 MB and 100 MB** (GitHub prints a warning above 50 MB, though standard Git accepts them—or track `*.pdf` with **Git LFS** if you prefer):
  - `03 DSTL (BCS303) .../Gateway Classes - Notes/Unit 3 - One Shot.pdf` (`71 MB`)
  - `03 DSTL (BCS303) .../Gateway Classes - Notes/Unit 5 - One Shot.pdf` (`60 MB`)
  - `04 DE (BOE310) .../Gateway Classes - Notes/Unit 2 - One Shot (BOE310 and BEC302 shared).pdf` (`73 MB`)

---

## Attribution & Usage Notice

- **Offline PDFs** work without an internet connection; **video links** open online resources.
- Full **MultiAtoms** notes may require their official app/account or a purchase—this archive includes only creator-published free material and source links. No paid material was purchased.
- Please verify copyright/sharing permissions before making a repository **public** on GitHub. For personal study backup, a **private** repository is recommended.
