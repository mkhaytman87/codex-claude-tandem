# Re-testing the split on Fable 5.2

Fable 5.2 is Anthropic's newest Claude model, so I re-ran the four November 1 tasks on it: an SEO report, an explanatory article revision, a small code fix, and putting approved copy into an existing page design. GPT-6.1 Sol ran them again alongside it. Sol is still Codex's newest workhorse, so its second run also shows how much one model moves between attempts.

I judged the SEO report and the article blind this time. Each task got a pool of four unlabeled outputs: the new Fable 5.2 and Sol runs, plus the Opus 5.5 and Sol outputs from November 1. Two readers, GPT-6 Astra and Claude Opus 5.5, saw only the assignment, the sources, the criteria and the labels A to D.

- **SEO analysis:** Codex keeps the lead. Both readers passed both Sol reports and sent Fable 5.2's back for repair. Fable 5.2 got the main figures right, but it described a ranking that got worse as an improvement and called a cause "established" that its own appendix qualified. Both readers still ranked it above the Opus 5.5 report, which claimed more.
- **Explanatory editing:** either model can lead when the Claude side is Fable 5.2. It removed the repetition Opus 5.5 had kept. One reader ranked its article first of the four. The other wanted one supplied fact restored, which Fable 5.2 had left out because the saved source page didn't confirm it. Both readers passed Sol's articles. With Opus 5.5 on the Claude side, Codex still leads this work.
- **Small code fixes:** still either. Both models made the same three-line repair and passed the same eight independent behavior checks.
- **Existing page templates:** still either, with a stricter review. Sol kept the source's exact measurement labels this time. Fable 5.2 repeated the November 1 mistake and showed an overall-exterior measurement under a plain "Length" label. Its hero image also covered part of the headline when the review sidebar was open. The reviewer now checks exact measurement labels and the hero with the sidebar open.

I changed the skill's default Claude model from Opus 5.5 to Fable 5.2. On both blind-read tasks, both readers ranked Fable 5.2's output above Opus 5.5's. Opus 5.5 remains the choice where cost or quota matters.

Sol finished faster on all four tasks in these runs.

## Limits

These choices are still provisional. Each task is one example, with one attempt per model and one scheduled writing correction.

- Sol's two page builds disagree with each other on the measurement label. One run can move a result that far.
- The blind readers come from the same two model families as the candidates, and their one disagreement fell along family lines.
- The code and page checks were run by Claude on Fable 5.2 as coordinator, which knew which output was which. Those verdicts rest on runnable checks and screenshots.
- Codex's sandbox blocked its browser again, so its page was rendered separately during review. Codex also kept its global instructions loaded; Claude ran with none.
- I did not test GPT-6.1 Terra, and Astra was a reader, not a candidate.

Long builds, deep review, design from scratch and computer use are unchanged and were not tested here. Client material, raw outputs and logs stay private. Existing user preferences still take precedence.
