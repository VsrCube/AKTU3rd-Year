# Startup & GitHub Guide

Step-by-step instructions to open the **AKTU Semester 3 Finals** study archive locally, push it to GitHub safely, and optionally host the HTML index pages on GitHub Pages.

---

## 1. Run Locally (View in Browser)

### Option A — Open Directly (No Terminal)
1. Open the `AKTU Semester 3 Finals` folder in your file manager.
2. Double-click **`00 START HERE.html`** *(or **`Study Resources.html`**)* to open it in your default browser.
3. Click any subject section to browse offline PDFs, unit-wise PYQs/solutions, and online video links.

### Option B — Local Web Server (Recommended)
Serving over HTTP avoids browser `file://` restrictions with PDF previews and relative links.

**Linux / macOS:**
```bash
cd "/home/vedansh/Desktop/AKTU Semester 3 Finals"
python3 -m http.server 4174 --bind 127.0.0.1
```

**Windows (PowerShell):**
```powershell
cd "$HOME\Desktop\AKTU Semester 3 Finals"
py -m http.server 4174 --bind 127.0.0.1
```

**Using Node.js (alternative):**
```bash
npx serve . -l 4174
```

Then open in your browser:
- Start page: http://127.0.0.1:4174/00%20START%20HERE.html
- Full resource library: http://127.0.0.1:4174/Study%20Resources.html
- Archive summary: http://127.0.0.1:4174/Archive%20Summary.html

Press `Ctrl+C` in the terminal to stop the server.

---

## 2. Push to GitHub

> **Important:** The included `.gitignore` automatically skips `WhatsApp Unknown*.zip` (`340 MB`), which would otherwise fail GitHub's **100 MB per-file hard limit**, plus internal `.solution-work/` and `*/.yearly-solutions/` directories.
>
> Consider creating a **Private** repository on GitHub if this contains third-party study PDFs or personal backups.

### Step 1 — Create an empty repository on GitHub
1. Go to https://github.com/new.
2. Name it e.g. `aktu-sem3-finals`.
3. Choose **Private** (recommended) or **Public**.
4. Leave **"Add a README"** and **".gitignore"** unchecked (this folder already has both).
5. Click **Create repository** and copy the repository URL (`https://github.com/<your-username>/aktu-sem3-finals.git`).

### Step 2 — Check large files (optional: Git LFS)
Three PDFs are `60–73 MB`. Standard Git accepts them (with a >50 MB warning from GitHub), or you can use **Git LFS** so the repo stays lightweight:

```bash
cd "/home/vedansh/Desktop/AKTU Semester 3 Finals"

# Optional — only run these 2 lines if you want Git LFS (note free GitHub LFS storage/bandwidth quotas)
git lfs install
git lfs track "*.pdf"
```

*(If you skip Git LFS, normal `git add` works for every PDF since all of them are under 100 MB.)*

### Step 3 — Initialize, commit, and push
```bash
cd "/home/vedansh/Desktop/AKTU Semester 3 Finals"
git init -b main
git status                      # confirm WhatsApp*.zip is NOT listed!
git add .
git commit -m "Add AKTU Semester 3 Finals study archive"
git remote add origin https://github.com/<your-username>/aktu-sem3-finals.git
git push -u origin main
```

---

## 3. Optional: Host on GitHub Pages

1. On GitHub, open your repository → **Settings** → **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Pick branch **`main`** and folder **`/ (root)`**, then click **Save**.
4. After deployment finishes, open:
   - `https://<your-username>.github.io/<repo-name>/00%20START%20HERE.html`
   - `https://<your-username>.github.io/<repo-name>/Study%20Resources.html`

*(Tip: GitHub Pages does not serve Git LFS binary pointers directly—if you plan to open PDFs through GitHub Pages, skip Git LFS and push the PDFs normally, or keep them under GitHub's 1 GB soft repo recommendation.)*

---

## 4. Troubleshooting

- **Push rejected (`file exceeds GitHub's file size limit of 100.00 MB`):**
  Verify `WhatsApp Unknown*.zip` is ignored:
  ```bash
  git check-ignore -v "WhatsApp Unknown 2026-12-26 at 7.44.15 PM.zip"
  ```
  If you committed it earlier, unstage/remove it from history before pushing again.
- **Links with spaces or parentheses look encoded (`%20`, `%28`):**
  That is normal URL encoding used by browsers and GitHub Pages—do not rename the subject folders unless you also update links inside the HTML files.
- **Port `4174` already in use:**
  Start the server on another port, e.g.:
  ```bash
  python3 -m http.server 8080 --bind 127.0.0.1
  ```
- **Video links not playing offline:**
  All `.pdf` notes and PYQs are offline files; One-Shot videos are external YouTube/web links that require internet access.
