# Applied Deep Learning & Generative AI (`25MB62A4`)

Course website for **Applied Deep Learning and Generative AI** (MBA, 2026–27 Even Semester, K L Deemed to be University).

- **Live site:** `https://kalyanamudaykiran.github.io/klbs-adlgai/`
- **Faculty:** Uday Kiran Kalyanam

---

## Teacher Guide: Common Tasks

### 1. Edit the weekly plan or a page on `github.com`
1. Open the file on `github.com` (for example, `weekly-plan.html`, `marks-homework.html`, or `project.html`).
2. Click the **pencil icon** (*Edit this file*).
3. Make your text change, then click **Commit changes…** at the top right.
4. GitHub Pages automatically updates the live site in about 1–2 minutes.

### 2. Add or replace a slide file
- Unit slide decks live in `unit1/unit1-slides.html`, `unit2/unit2-slides.html`, `unit3/unit3-slides.html`, and `unit4/unit4-slides.html`.
- You can also upload a PDF (without speaker notes) into a unit folder and link to it from `index.html` or `weekly-plan.html`.
- **Never** upload `.pptx` files directly or any slide HTML containing speaker notes.

### 3. Safety check before pushing from your computer
Always run the safety check script before `git push`:
```bash
python3 check_public.py
```
It must print `OK: nothing teacher-only found`. Never commit `Teacher_lab_answers*`, `*_solution.ipynb`, `Teacher only*`, `.env`, `secrets.toml`, or speaker notes.

### 4. Undo a change on `github.com`
1. Open the repository on `github.com` and click **Commits** (clock icon near the top right of the file list).
2. Click the commit you want to undo, then click **Revert** (or open the previous version of the file via **History** and copy it back).
