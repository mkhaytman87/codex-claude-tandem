# What I changed after testing the split

I wanted a better basis for deciding which model gets which work. I compared both on four tasks I actually do: an SEO report, an explanatory article revision, a small code fix, and putting approved copy into an existing page design.

- **SEO analysis:** Codex was stronger. Both got the arithmetic right, but Claude turned plausible explanations into conclusions the data did not support. I’m giving Codex the provisional lead on interpreting supplied analytics.
- **Explanatory editing:** Codex fixed the repetition and explained the terms where readers needed them. Claude shortened the draft but kept the repeated structure. Codex can lead this kind of edit, not just critique it.
- **Small code fixes:** both repairs passed the same independent behavioral checks. Claude finished faster. Either can own a bounded fix with a known reproduction; there is no reason to force a handoff just to land it.
- **Existing page templates:** both preserved the copy, design and working interactions. Both also shortened an overall-exterior measurement label to “Length,” losing a distinction in the source. Both need that repair. No UI winner.

I removed the blanket rule that anything client-facing goes to Claude. Specific task evidence should decide that. I left the untested assignments alone, including broader design, creative drafting, long builds, deep review and computer use.

These are provisional choices, not a model leaderboard. There was one example per task, one attempt per model, and one scheduled writing correction. The coordinating reviewer knew which model produced each output. Codex’s browser launch was blocked, so its saved page was rendered separately during review. Its writing follow-up returned the revision as text after the resumed session became read-only. Neither got another attempt.

No new infrastructure or extra benchmark rounds were added for these comparisons. Client material, raw outputs and execution logs stay private. Existing user preferences still take precedence.

## Broader evidence

I added actual assessments from Simon Willison, Ethan Mollick, Nathan Lambert, Peter Steinberger and Zvi, alongside Theo and published benchmark results. They disagree in useful ways, and several comparisons involve older models. I’m keeping those limits attached to the claims.

The [baseline](model-assessments-2026-11-01.md) shows what each source actually supports. The [proposed weights](evidence-framework.md) are 50% our work, 35% relevant benchmarks and 15% documented practitioner observations. They are a starting policy, not a calculated ranking. I left the task assignments unchanged and added no infrastructure or test runs.
