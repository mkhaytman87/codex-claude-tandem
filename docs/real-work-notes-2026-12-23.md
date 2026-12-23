# GPT-6.3 Astra, Opus 5.6 and Neon, December 23, 2026

I ran the same four assignments on GPT-6.3 Astra, Claude Opus 5.6 and Gemini 4 Neon High. Astra was the only one of the three that both blind readers passed on the analysis and the article. It did not beat Sol on search analysis: both readers ranked Sol's December 21 report higher.

| Task | GPT-6.3 Astra | Claude Opus 5.6 | Gemini 4 Neon High |
|---|---|---|---|
| Search performance analysis | Ready | Split: one ready, one repair needed | Repair needed |
| Editorial repair after correction | Ready | Ready | Ready |
| Rank comparison repair | Ready | Ready | Ready |
| Existing page template | Repair needed | Repair needed | Repair needed |

## Blind rankings

The two readers saw six unlabeled submissions per task: the three new ones, plus the Sol, Fable and Neon submissions from [December 21](real-work-notes-2026-12-21.md).

| Task | Reader | Best to worst |
|---|---|---|
| Analysis | GPT-6 Astra | Sol, Astra 6.3, Opus 5.6, Fable, Neon (Dec 21), Neon (new) |
| Analysis | Claude Opus 5.5 | Opus 5.6, Fable, Sol, Astra 6.3, Neon (Dec 21), Neon (new) |
| Article | GPT-6 Astra | Astra 6.3, Sol, Neon (new), Neon (Dec 21), Opus 5.6, Fable |
| Article | Claude Opus 5.5 | Fable, Opus 5.6, Astra 6.3, Neon (new), Neon (Dec 21), Sol |

## What separated them

- **Search analysis.** Neon blamed a decline on a missing page. The packet had no earlier page data and nothing tying the searches to pages, so it could not show that. Neon has needed repair on this task in both rounds. The disputed point in Opus 5.6's report was one outside fact, labeled unverified, in an assignment limited to the supplied inputs.
- **Article.** All three were ready. Both readers put Astra 6.3 above Sol. They split on Opus 5.6 against Fable 5.2.
- **Code repair.** All three passed the same nine independent checks. Astra and Opus resolve an unspecified tie between dates one way and Neon the other. Only Opus raised it as a decision for me.
- **Page template.** All three showed an overall-exterior measurement under a plain "Length" label. The template carries that short label, and most runs have copied it. All three kept the dialog close button usable with the review sidebar open, which only Neon did on December 21. Opus's page let the open sidebar cover three header controls. Astra's had the cleanest layout, but its styling hid the review widget's error message and replaced its help text, while its notes called the widget unchanged.

## What I changed

1. **Codex:** Astra 6.3 replaces Sol for explanatory edits and page templates. Either can lead search analysis, with a slight lean to Sol. Sol stays the default elsewhere.
2. **Claude:** Opus 5.6 replaces Fable 5.2 as the default. Both readers ranked its analysis above Fable's.
3. **Neon:** no search interpretation, and no more preference for sidebar and dialog conflicts.
4. **Page templates:** the exact-label check is now required before a page passes.

## Limits

- One example per task, one attempt per model and one scheduled writing correction. These are the same four tasks as November and December 21.
- The readers are not perfectly consistent. On identical December 21 submissions, 2 of their 12 verdicts changed.
- Each reader leaned toward its own model family. Neon has no relative on the panel.
- Claude Opus 5.6 coordinated the round and was also a candidate. It knew who wrote what for the code and page checks, which rest on scripts and screenshots.
- Sol, Fable and the older Neon submissions were not re-run. GPT-6.2 Sol, cost and speed were not tested.

Source packets, raw submissions, screenshots and logs stay private.
