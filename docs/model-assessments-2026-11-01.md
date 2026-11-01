# Broader model baseline — November 1, 2026

I’m broadening the evidence beyond Theo without pretending we now have a definitive ranking. This records actual assessments, their limits, and what they mean for the work I do. It is a dated selection, not an exhaustive or continuously updated leaderboard. The [50/35/15 weighting proposal](evidence-framework.md) is provisional; no combined score has been calculated.

## Our work remains the most directly relevant evidence

The [four real-work comparisons](real-work-notes-2026-11-01.md) provisionally favor Codex for supplied SEO evidence interpretation and explanatory editing. Both models passed the small code fix; both needed a measurement-label repair in an existing page template. Each domain has one example. Review was not blinded, and harness limitations are documented. These results do not establish a universal writing, coding or design winner.

## Practitioner assessments

**Theo — September 29, 2026; GPT-6.1 Sol, Opus 5.5 and other named comparators.** His [video](https://www.youtube.com/watch?v=vu8X3YroB-w), captured in the [existing source notes](source-notes-2026-09-29-gpt61-sol.md), favors Sol for deep review, investigation and scoped work, and Opus for mergeable implementation, UI and long builds. His stalled port and missed-regression examples are concrete, but come from one developer's workflow. He disclosed early access and said OpenAI did not pay him. **Applicability: context.** Keep these historical defaults visible as his experience, not as independently established task superiority.

**Simon Willison — September 22, 2026; GPT-6 Sol, Opus 5.5, Fable 5.1 and Astra.** In [his release-day experiments](https://simonwillison.net/2026/Sep/22/opus-and-sol-and-luna/), he used Sol in Codex and Opus in Claude Code as defaults rather than selecting one overall winner. Opus at maximum effort twice exhausted a 128K output budget while thinking about his SVG pelican prompt; Fable completed it. He cautioned against cross-vendor interpretation of this tiny probe. **Applicability: context; Sol is not 6.1 Sol.** This is evidence that effort settings and completion matter, not that Opus cannot design pages. His quoted vendor claims are not counted as his own validation.

**Ethan Mollick — April 23 and July 23, 2026; older GPT and Claude generations.** His [GPT-5.5 early-access account](https://www.oneusefulthing.org/p/sign-of-the-future-gpt-55) describes Codex producing a research paper from a mixed research folder, with another model reviewing it. He judged the literature and statistics credible but the hypothesis uninteresting and causal interpretation still problematic. A long role-playing manuscript looked presentable while its fiction remained flat and repetitive. He disclosed no lab payment or advance OpenAI editorial review. His [summer guide](https://www.oneusefulthing.org/p/an-opinionated-guide-to-which-ai-b22) recommends both ChatGPT and Claude for real work and shows GPT-5.6 Sol building a procedural city. **Applicability: historical.** Artifact production, analytical judgment and prose quality need separate assessment. Different email permissions in his workflow example must not be counted as a model obedience difference.

**Nathan Lambert — March 18, 2026; GPT-5.4 and Claude Opus 4.6.** In [his Codex assessment](https://www.interconnects.ai/p/gpt-54-is-a-big-step-for-codex), GPT-5.4 in fast mode at high/xhigh improved routine tool work and reliability. He preferred it for precise to-do lists, while preferring Claude for opinions, intent, taste and conversation. Both dropped parts of multi-item or steered requests; model versus harness responsibility was uncertain. His recent work emphasized small projects, analysis and research rather than deep software development. **Applicability: historical.** This challenges a blanket “Claude follows instructions, Codex does not” explanation, but does not establish which current model follows our instructions better.

**Peter Steinberger — December 28, 2025; GPT-5/5.1/5.2-era Codex and Claude comparisons.** In [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed), he preferred Codex's slower initial code reading and reported fewer follow-up repairs. He described a five-hour TypeScript-to-Zig conversion that worked on the first attempt, while finding Opus's eagerness helpful for small edits but less reliable on larger changes. Comparator versions are not consistently specified; this was not a balanced trial. **Applicability: historical counterexample** to claims that Codex cannot sustain a long refactor. He [announced joining OpenAI in February 2026](https://steipete.me/posts/2026/openclaw), after this report; future commentary should carry that affiliation rather than be presented as unaffiliated evaluation.

**Zvi Mowshowitz — September 26, 2026; Opus 5.5.** His [assessment](https://thezvi.substack.com/p/claude-opus-55-should-raise-your) favors Opus's persistence, communication and readable writing. It mixes his judgment with community reports and vendor/benchmark material rather than supplying a matched writing trial. **Applicability: context.** It supports retaining Claude as a plausible drafting preference; it does not overturn the specific explanatory-editing failure in our comparison. Quoted benchmarks and other people's experiences belong to their original sources, not additional independent votes for Zvi.

These sources have different specialties: reproducible small probes, workplace use, model research, production coding and broad synthesis. Their disagreements are useful information. Frequent evaluation or preview access does not make every conclusion equally applicable.

## Published benchmark findings admitted to this baseline

The following is the **October 27 snapshot**, from [Artificial Analysis's Intelligence Index v5 announcement](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5), not a claim about the latest rankings. All models below used maximum effort.

| Evaluation | Reported result | Meaning for this skill |
|---|---|---|
| Intelligence Index v5 | Opus 5.5: 58; Astra: 57; Sol 6.1: 55 | Broad capability context, not a task assignment. Four categories each contribute 25% |
| FrontierCode 2.0 | Opus 5.5: 46%; Astra: 42%; Terra: 42%; Sonnet 5.5: 42% | Relevant to mergeable repository changes: 132 private tasks, three attempts per task in Stirrup. The article text supplies no Sol score, so no Opus-versus-Sol conclusion here |
| Terminal-Bench-Science | Astra: 63%; Opus 5.5: 59%; Sol 6.1: 58% | Scientific terminal workflows, not supplied SEO analysis. The reported one-point Opus/Sol gap does not establish a reliable winner without uncertainty information |

**Applicability: context.** These are evaluator-harness results, not our native Codex/Claude Code comparison. The composite and its component results share evidence; count them once. They do not support extrapolating an Astra science lead to Sol.

## Other benchmark sources: useful, but not scored here

| Source | Relevant work and limits |
|---|---|
| [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) | Professional analysis and deliverables. Check task/project structure and grading before using aggregate preference scores for our reporting work. No matched model result admitted here |
| [SWE-bench](https://www.swebench.com/) | Repository issue resolution. Record benchmark variant, agent and settings; a patch passing issue tests is not proof of review skill or UI quality. No new score admitted here |
| [Terminal-Bench](https://www.tbench.ai/) | Terminal workflows. Compare model-plus-agent configurations and uncertainty, not model names alone. No additional result beyond the AA snapshot above |
| [METR task horizons](https://metr.org/time-horizons/) | Success against tasks measured by human-expert completion time. A horizon is not how long the AI runs unattended. No current matched result admitted here |
| [Arena](https://arena.ai/leaderboard) | Preference evidence where the category and judging method fit. Verify metric, sample and uncertainty; preference is not factual correctness. No score admitted here |
| [DesignBench](https://webpai.github.io/DesignBench/) | Web generation, editing and repair. Check framework and model coverage before transferring a result to existing-template work. No current matched result admitted here |

A source being listed is not evidence that one model won. Missing comparable results remain unscored; they do not trigger new evaluations.

## What this justifies changing now

| Work | Conclusion from the combined evidence |
|---|---|
| Supplied analytics and explanatory editing | Keep the narrow provisional Codex leads. Broad writing preferences and scientific benchmarks do not directly contradict these cases |
| Small known-reproduction fixes and fixed-copy templates | Keep “either, with independent review.” The added sources do not establish a winner for these exact tasks |
| Broad implementation and long builds | Keep the existing Claude default as historical, with Steinberger's counterexample recorded. We do not have a matched current comparison that resolves the disagreement |
| Creative drafting and design | Keep the existing preference provisional. Readability impressions, SVG probes and full-page design are different outcomes |
| Literal instructions and scientific research | Confidence in broad extrapolations should be low. Lambert's old comparison is counterevidence; AA's science results distinguish Astra from Sol. Neither warrants silently rewriting an untested row |

I’m changing the basis for future decisions, not declaring new winners. No task assignments, infrastructure or test runs are added by this update.
