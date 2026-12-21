# Three-model tandem comparison, December 21, 2026

I ran four assignments on each of three models. Sol was the only candidate ready for search analysis. All three passed the revised article and the code repair. Each page needed the same type of measurement-label correction.

| Task | GPT-6.1 Sol | Claude Fable 5.2 | Gemini 4 Neon High |
|---|---|---|---|
| Search performance analysis | Ready | Repair needed | Repair needed |
| Editorial repair after correction | Ready | Ready | Ready |
| Rank comparison repair | Ready | Ready | Ready |
| Existing page template | Repair needed | Repair needed | Repair needed |

## Rank comparison repair

All three candidates identified why a later successful check could conceal a nearer failed check. I applied each patch to a clean copy, confirmed it matched the submitted files and ran the tests from that copy.

| Candidate | Independent checks | Candidate suite including seven original tests |
|---|---|---|
| Sol | 9/9 | 17/17 |
| Fable | 9/9 | 11/11 |
| Neon | 9/9 | 12/12 |

The original failed two of the eight prior checks. The ninth check appends later observations and rechecks the original week. I also verified stored observations before and after each comparison. All three repairs preserved the records. The different test counts reflect different coverage choices.

One **additional diagnostic**, outside the scored cases, put a failed observation one day before the target and a successful one a day after. The original, Fable and Neon picked the later success. Sol chose the earlier failure and excluded the pair. The brief defined same-date ties and unequal distances, leaving this case open. Fable explicitly documented its assumption. Specify the cross-date tie rule before relying on any of these implementations.

Neon’s first headless command was denied. The CLI returned success with no answer. I continued the same conversation in automatic mode with the sandbox enabled and no solution hints. This interruption makes elapsed-time comparisons unreliable.

**Routing decision.** All three are candidates for a small fix with a known reproduction, test access and a narrow diff. Check the patch independently and agree on unspecified edge cases. This result does not establish a preference for deep debugging, large rewrites or long builds.

## Editorial repair

Both blind readers accepted all three revised articles. Every draft preserved the required measurements, qualifications and link destinations. Each candidate received the same shortening instruction after submitting its first draft.

| Blind reader | First | Second | Third |
|---|---|---|---|
| GPT-6 Astra | Sol | Neon | Fable |
| Claude Opus 5.5 | Fable | Neon | Sol |

Neon paired each definition with a practical use. The revision corrected a distinction between two related concepts and kept the explanation in the opening. Fable’s worked example helped readers, but its first version overstated when one definition applied. Sol started with a concise explanation. Opus thought Sol’s revision moved too much teaching out of the opening, while Astra preferred its structure.

**Routing decision.** Prefer Sol when there is only one pass. All three are eligible for a source-based edit that includes a revision. The split ranking gives little reason to prefer one model for every revised article. Check the final copy against the brief and keep required editorial reviews. Original creative writing was outside the test.

## Search performance analysis

Astra and Opus both ranked Sol first, Fable second and Neon third. Only Sol was ready. The main arithmetic checked out across all three. The difference was how the writers interpreted incomplete evidence.

- Sol distinguished segments, period comparisons and possible causes.
- Fable generalized from a classified subset to the whole population. Its summary expressed more confidence than its evidence supported.
- Neon inferred the absence of citations from partial screenshots. It also recommended a permanent change without establishing that the underlying pages served the same purpose.

**Routing decision.** Use Sol for interpretation. With Sol unavailable, prefer Fable and explicitly review causal claims before delivery. Give Neon a concrete calculation to reproduce, with a source and denominator. The test measured report writing and analysis. It did not compare the models as independent reviewers.

## Existing page template

All three pages needed repair. Two similar source fields had different meanings. Each candidate paired the value from one field with the label from the other. Fable and Neon shortened another label too. Checking for the presence of text alone missed the problem.

All three included the required copy and records. At 1440 × 1000 and 390 × 844, I tested the feature groups, FAQs, horizontal scrolling, section navigation and text selection for feedback. These checks passed. I found no horizontal page overflow or clipped feature text. The desktop hero stayed clear of the headline with the sidebar open and closed. Floating feedback controls could still cover content at some mobile scroll positions.

**Additional interaction check.** Neon encountered a blocked click during its own test and adjusted the layout. I then tested the same desktop dialog on the final versions from all three models. With the sidebar closed, every close button worked. With it open, the sidebar intercepted the click on Sol’s and Fable’s versions. Neon’s button stayed clickable. This follow-up was prompted by the observed issue and was outside the original scripted checks.

**Routing decision.** Any of the three can implement fixed copy in an existing template with browser support and independent review. Prefer Neon for a similar conflict between a review sidebar and a dialog. Check each visible label, value and unit together against the source. Include a record with two similar measurements and test both sidebar states. Keep general UI design and large rewrites on their existing rows.

## Conditions and limits

This summary reports model performance. The source packets, raw submissions, screenshots and logs remain private.

- I used the [November assignments](real-work-notes-2026-11-16.md) and original judging criteria. I verified that prompts and supplied inputs matched across the three working copies. I made local file links relative and updated runtime paths. Each candidate ran at high effort in its own directory. The limits were 20 minutes for analysis or writing and 30 minutes for code or implementation.
- Sol and Fable ran first. Neon completed the remaining three assignments later with the approved inputs. The writing correction went to each model in its own session after its first submission. No candidate received another candidate’s work or the judges’ feedback.
- I randomized the three submissions per task for the two fresh blind reviews. Each reader saw the source material, rubric and anonymous reports or drafts. These rankings supersede the earlier two-candidate review. The two reader families overlap with two of the candidates.
- I knew authorship for the code and browser checks. I applied the same checks to each result. Sol’s sandbox blocked its own browser preview. Fable and Neon ran browser checks. I independently rendered all three in Chrome. Shared logo assets were absent from the packet. Feedback persistence and live submissions were outside scope.
- One case per task is enough to guide a narrow assignment. These runs do not measure general model quality, reviewer skill, pricing, speed or availability.
