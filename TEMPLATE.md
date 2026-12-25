# ADL&GAI Course Site — Build Spec

**Course:** 25MB62A4 · **Dept of MBA (KLVZA)** · **KL Business School** · **2026-27 Even Sem**

## Design Tokens (PFB-matched)
- Background: `#0F172A` · Panel: `#1E293B` · Border: `#2B3A55` · Text: `#E2E8F0` · Dim: `#94A3B8` · Amber: `#F5B041` · Due badge: `#FB923C`
- Slide canvas: `1280 × 720px` `.stage` with `fit()` scaling, `#/N` hash routing, `F` fullscreen, tap/swipe/keyboard nav.

## Pages
- `index.html` — Course hub (Intro + CO1–CO4 + Weekly Plan/Labs + Project/Marks)
- `intro.html` — Session 1 Course Introduction (8 slides)
- `co1/co1-slides.html` — CO1 (43 slides)
- `co2/co2-slides.html` — CO2 (43 slides)
- `co3/co3-slides.html` — CO3 (37 slides)
- `co4/co4-slides.html` — CO4 (37 slides)
- `team-demo-template.html` — Release 3 Team Demo Template (7 slides)
- `weekly-plan.html` — 13-week schedule
- `labs.html` — All 26 labs in teaching order (`labs/W01A_lab01_setup/` … `labs/W13B_lab26_demo_day/`)
- `project.html` — Project & presentation guide
- `marks-homework.html` — Marks, checkpoints, homeworks 1–4, online courses, rules

## Public Safety Gate
Run `python3 check_public.py` before every push. Must print `OK: nothing teacher-only found`.
