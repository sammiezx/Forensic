# M.Sc. Forensic Science — Semester I Study Course

> National Forensic Sciences University, Gandhinagar · School of Forensic Science
> Syllabus w.e.f. Academic Year 2023-24 · **25 credits · 29 teaching hours/week**

A complete self-study course built directly from the official syllabus: notes, flashcards,
practice questions, lab write-ups and a 16-week plan.

**📖 Read it online → [sammiezx.github.io/Forensic](https://sammiezx.github.io/Forensic/)**

The site has full-text search (press `/`), dark mode, and checkboxes that remember your
progress in the browser — tick topics off as you cover them.

## Subjects

| Code | Subject | C | TCH | Marks | Folder |
|---|---|---|---|---|---|
| FSMS SI-1 | Introduction to Forensic Science, Psychology, Law and Statistics | 5 | 5 | 200 | [SI-1](courses/SI-1_Intro-Forensics-Psychology-Law-Statistics/) |
| FSMS SI-2 | Instrumental Techniques | 4 | 4 | 200 | [SI-2](courses/SI-2_Instrumental-Techniques/) |
| FSMS SI-3 | Crime Scene Management and Forensic Evidences | 4 | 4 | 200 | [SI-3](courses/SI-3_Crime-Scene-Management-and-Forensic-Evidences/) |
| FSMS SI-4 | Fingerprints and Questioned Documents | 4 | 4 | 200 | [SI-4](courses/SI-4_Fingerprints-and-Questioned-Documents/) |
| FSMS SI-5 | Forensic Biology and Anthropology | 4 | 4 | 200 | [SI-5](courses/SI-5_Forensic-Biology-and-Anthropology/) |
| FSMS SI-LC1 | Laboratory Course – I (P2 + P3) | 2 | 4 | 150 | [LC1](courses/LC1_Laboratory-Course-I/) |
| FSMS SI-LC2 | Laboratory Course – II (P4 + P5) | 2 | 4 | 150 | [LC2](courses/LC2_Laboratory-Course-II/) |

**Totals:** 25 credits · 29 TCH · 1300 marks · 20 theory units · 42 experiments.

## Layout

```
Forensic/
├── README.md                  ← you are here
├── MSc Forensic Science whole syllabus.pdf
├── syllabus/
│   └── sem1-syllabus.md       ← Semester I syllabus, extracted and structured
├── plan/
│   ├── study-plan.md          ← 16-week schedule, daily rhythm, per-subject strategy
│   └── progress.md            ← build status + assessment log + weak-topic list
├── courses/
│   ├── SI-1_.../
│   │   ├── README.md          ← objectives, evaluation scheme, unit map, references
│   │   ├── unit-1/
│   │   │   ├── notes.md       ← study notes with syllabus coverage checklist
│   │   │   ├── flashcards.md  ← Q/A pairs for spaced repetition
│   │   │   └── questions.md   ← MCQ / short / long answer practice + key
│   │   └── unit-2..4/
│   └── LC1_.../
│       ├── README.md          ← experiment list + write-up template
│       └── experiments/       ← one file per experiment
├── resources/
│   └── reference-books.md     ← consolidated reading list
├── site/
│   ├── build.py               ← static site generator (pure stdlib, no deps)
│   └── assets/                ← style.css, app.js
└── .github/workflows/deploy.yml  ← builds and publishes to GitHub Pages on push
```

## Building the site locally

No dependencies — Python 3 only:

```bash
python3 site/build.py            # build into _site/
python3 site/build.py --serve    # build, then serve at http://localhost:8000
```

Every push to `main` rebuilds and redeploys the published site automatically.
Write markdown in `courses/`, `plan/`, `syllabus/` or `resources/` — the generator picks up
new files on its own, adds them to the sidebar, the search index and the prev/next pager.

## How to use this course

1. **Follow the [16-week plan](plan/study-plan.md).** It maps units to weeks and lines the labs up alongside.
2. **Study from `notes.md`**, ticking the syllabus-coverage checklist at the top of each unit. Anything unticked is an exam gap.
3. **Review `flashcards.md` daily.** Twenty minutes of spaced repetition beats an hour of rereading — especially for SI-1's bare-act sections and SI-5's identification tables.
4. **Attempt `questions.md` closed-book**, then mark against the key. Do this *before* you feel ready; the gap is the information.
5. **Write lab records the same evening as the practical**, while observations are fresh. Viva questions are in each experiment file.
6. **Update [progress.md](plan/progress.md)** as you go — including the weak-topics table, which drives revision in weeks 8 and 15.

## Build phases

| Phase | Deliverable | Status |
|---|---|---|
| 1 | Project setup — structure, syllabus extraction, plan, tracker | ✅ Done |
| 2 | Course briefs — topic maps, concept ordering, high-yield flagging | Pending |
| 3 | Unit notes — full content for all 20 theory units | Pending |
| 4 | Active recall — flashcard decks + question banks with answer keys | Pending |
| 5 | Lab manual — 42 experiment write-ups with viva questions | Pending |
| 6 | Revision pack — unit summaries, cheat-sheets, mock papers | Pending |

## Source

Everything derives from `MSc Forensic Science whole syllabus.pdf` (138 pages, all four semesters).
Only Semester I has been extracted so far — Semesters II–IV, the six specializations and the
ten electives remain in the PDF if you want to extend this later.
