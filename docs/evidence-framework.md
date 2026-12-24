# How I weigh evidence for the task split

I want a better answer to “which model should do this work?” Theo is one useful source, not the baseline by himself. I’m combining our own results, relevant published benchmarks, and practitioners who show what they actually tried. The [dated baseline](model-assessments-2026-11-01.md) records the findings and disagreements.

Tests that other people send in have their own rules: [how community tests work](../evidence/METHOD.md). Those rules decide when their results change a row. The weights below don't apply to them.

## Provisional weights

| Evidence | Proposed share | What qualifies |
|---|---:|---|
| Our representative work | 50% | Outputs judged against stated criteria, with failures and working conditions recorded |
| Independent benchmarks matched to the task | 35% | Published methodology, identified model/settings, relevant tasks and interpretable results |
| Documented practitioner observations | 15% | A concrete task or sustained workflow, identifiable models, and enough detail to distinguish observation from opinion |

These shares express how much influence I want each kind of evidence to have. They are **not calibrated weights**, and we have not calculated combined scores. One or two local examples per task are too little to establish reliable domain win rates. Firsthand relevance does not eliminate small-sample uncertainty or reviewer bias.

If we eventually have comparable measurements, the proposed calculation is `0.50 × local + 0.35 × benchmark + 0.15 × practitioner`. Each component would need a defensible common outcome scale within the same task domain. Normalizing arbitrary numbers does not make them comparable. Elo, pass rates, general intelligence indices, and someone's preference must not be averaged together. Until that requirement is met, use the three categories as a structured judgment, with the disagreement visible.

Missing evidence stays missing. Do not silently redistribute its weight, treat it as a model failure, or turn one expert's opinion into a complete score. Do not assign numerical ratings to prose just to fill the formula.

## What each finding needs

Record the source and publication date; model version, reasoning effort and harness where known; the task; observed result; judging method and sample size where supplied; limitations; relevant affiliation or early-access disclosure; and which task assignment it bears on. Unknown settings stay explicitly unknown.

Label findings by applicability:

- **Direct:** relevant work on the compared versions, with a sufficiently comparable setup. This still needs a confidence assessment.
- **Context:** a related task, different harness, unmatched setting, broad preference, or incomplete comparison.
- **Historical:** older model versions. Useful for understanding changing behavior, not a current winner declaration.
- **Unscored:** a useful source whose applicable results have not been established.

Confidence depends on task fit, independent examples, grading quality, configuration match and agreement. Report those reasons rather than inventing a confidence percentage. Early access establishes timing, not accuracy or independence.

## How this changes an assignment

1. Compare evidence for the specific task, not for “coding” or “writing” as a whole. Source-constrained editing, creative drafting and long-form fiction are different work.
2. Count the original observation once. A review quoting Artificial Analysis is not another benchmark result; its composite and component tests are not separate independent votes. Multiple posts about the same run also count once. Vendor claims are labeled separately, not put in the independent bucket.
3. Keep quality, time and cost separate. A faster unacceptable output does not win; a cheaper acceptable output may be the practical choice. API prices do not directly measure subscription cost.
4. Keep counterexamples. A new release makes old evidence less applicable; it does not automatically reverse the result. A newer post only supersedes an older one when it addresses the same comparison adequately.
5. Explain whether a proposed change survives reasonable shifts in the provisional weights. If the choice depends on those arbitrary shares, call it unresolved. Do not manufacture scores to perform this check.
6. Change only the assignment the evidence supports. Preserve explicit user preferences and mark untested defaults as historical. Material factual or acceptance failures remain visible, even if an average looks good.

This is a documentation framework. It requires no runner, data service, automated collection, recurring evaluation, or new test round. Consult the saved baseline when revising the skill; research is not a prerequisite for every ordinary tandem task.
