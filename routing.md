# Routing table — who leads what

Rows come from two kinds of evidence:

- **Local comparisons.** The Caveat links to the round. Newest first: [harder round](docs/harder-round-notes-2026-12-23.md), [new tasks](docs/new-task-notes-2026-12-23.md) and [repeat of the original four](docs/real-work-notes-2026-12-23.md) (all December 23), [December 21](docs/real-work-notes-2026-12-21.md), [November 16](docs/real-work-notes-2026-11-16.md), [November 1](docs/real-work-notes-2026-11-01.md). Most rest on one task and one attempt per model. Neon joined on December 21.
- **Theo's videos** (t3.gg; one heavy user's TypeScript/web experience plus hobby 3D). Treat these as a prior. "9/11" means [September 11, 2026](docs/source-notes.md) and "9/29" means [September 29](docs/source-notes-2026-09-29-gpt61-sol.md). Where they disagree, the newer one wins and the Caveat says what changed.

Other people can send in tests too. [The rules](evidence/METHOD.md) say how those results change a row. There are none yet.

Explicit user preferences come first, then locally tested rows, then the rest.

The [broader baseline](docs/model-assessments-2026-11-01.md) records other practitioners' actual assessments, published benchmark results, and conflicting evidence. Apply the [provisional evidence framework](docs/evidence-framework.md) to future revisions. A newer opinion does not automatically beat a better-matched comparison. The baseline does not set any LEAD below or turn an untested preference into a validated result.

## Model selection

| Side | Default | Use instead when |
|---|---|---|
| Claude Code | Opus 5.6 (`claude-opus-5-6`) | Fable 5.2 when requested or already in context. 2026-12-23: both readers ranked Opus 5.6's search analysis above Fable 5.2's and split on the article. Rows that cite Theo's videos were observed on Opus 5.5 or Fable 5.1 and have not been re-run on Opus 5.6 |
| Codex | GPT-6.1 Sol (`gpt-6.1-sol`) | GPT-6.3 Astra (`gpt-6.3-astra`) for explanatory edits, page templates, short landing pages and vague product briefs, from the December 23 rounds. Astra also where another row below names it (swarms, fleet/infra judgment, top-end 3D, the hardest computer-use runs). Those carve-outs are this skill's reading of the 9/11 and 9/29 evidence on GPT-6 Astra, not 6.3; Theo himself says he is "entirely done using Astra". GPT-6.2 Sol (`gpt-6.2-sol`) for root-cause investigation and deep bugs, from the [harder round](docs/harder-round-notes-2026-12-23.md). It is untested on the other Sol rows. GPT-6.1 Terra is untested here |
| Gemini 4 Neon via Antigravity | `gemini-4-neon-high` | Use another effort level when requested and available. Keep a request for independent Neon separate from Orchestrator, Argon and other Gemini models. |

A model named in a row's LEAD cell overrides this table.

Sonnet 5.5: 6.1 Sol replaced it for Theo on review, investigation, and cheap scoped work. For UI and gameplay he still ranks Sonnet above 6.1 Sol, so Sonnet is a cheaper Claude-side option there. No Sonnet model has been tested here.

## Availability and fallback

Determine availability **per part and role**. Confirm the authorized account, model, tools and access to the required evidence. A model can review a supplied diff even when it cannot run the build. Verify that the requested model returned usable work. If the user names an exact model, preserve that requirement. Otherwise the alternatives in Model selection are eligible within their family. Record the actual model used.

If an eligible lead is available, use the task row below. Use this matrix to replace unavailable roles. When two models are available, the other model reviews. Fold the independent question into SECOND’s brief and record that there was no third opinion.

| Available | Lead when the preferred lead is missing | Review and limits |
|---|---|---|
| Codex, Claude, Neon | Use the task row | Keep distinct LEAD, SECOND and CHECK when assigned |
| Codex, Claude | Codex takes Neon’s verification | Claude checks it. For other parts keep the original pair |
| Codex, Neon | Codex takes remaining Claude work, including landing pages and vague briefs. Either can lead rows that list all three models | Neon checks Codex’s work, focusing on reproducible numbers for analytics. Codex reviews Neon-led work |
| Claude, Neon | Claude takes interpretation and diagnosis. Use the task row for editing and code | Neon verifies calculations or tests a concrete case. Claude reviews Neon’s work. Keep required Codex reviews pending |
| Codex only | Codex covers feasible parts | Run reproducible checks and mark independent review pending |
| Claude only | Claude covers feasible parts | Run reproducible checks and mark independent review pending |
| Neon only | Neon can draft, revise, review a small diff, check facts, or implement a bounded fix, scoped feature or fixed-copy page in an authorized copy with the needed tools. Defer unsupported edits | Run reproducible checks and mark independent review pending |
| None | Save the pending packet and last verified state | Record the specific blocker and the next step to resume |

Only the specified reviewer can meet a named review requirement. If that model authored the work and a separate review by that model is required, use a fresh read-only session on the final revision. Record it as a same-model review. It cannot substitute for a different model or human approval. Continue permitted work, holding only the dependent decision. Never call self-checks independent. When no eligible reviewer remains, use `SECOND: pending`. Do not grant extra data access or write permissions to make a fallback possible.

If a handoff fails, inspect the actual error and saved work. Resolve a transient issue within the task budget or switch promptly. Before changing writers, confirm the former lead has stopped or isolate the replacement in a separate copy. Record the handoff, missing reviews and exact revision in `TANDEM.md`. On recovery, reconcile partial work and send the current revision for pending checks before merging. Resolve disputed findings against evidence. Disagreement is not an outage.

## Neon handoff

With all three available, give Neon one independent check per substantive job unless it already leads a part. With two available, follow the matrix above. Pick the question most likely to change the outcome. For example, recompute a reported rate from raw counts, test an edge case or compare a draft’s strongest claim to its source. Supply the evidence and acceptance criteria. Withhold prior verdicts and proposed answers for blind checks. Use a separate verification packet when the check itself is the deliverable.

Run from a fresh directory containing only authorized copies. Put the scoped packet in `TANDEM.md`, including the row, and set `prompt` to the filled-in [handoff prompt](SKILL.md#handoff-prompt). For reviews and verification, specify file reads only, no writes, shell, external actions or delegation. Use the read-only instructions below for these roles. Keep the originals outside the directory. The sandbox restricts terminal use and does not guarantee read-only access. For a solo draft, ask for the draft in the response and keep the file restrictions.

```sh
agy_bin="$(command -v agy || printf '%s' "$HOME/.gemini/bin/agy")"
"$agy_bin" models
```

Confirm the exact model is listed. Then run a fresh session with the scoped prompt.

```sh
"$agy_bin" --model gemini-4-neon-high --sandbox --disable-slash-commands \
  --print-timeout 120s -p "${prompt:?Set the handoff prompt first}" </dev/null
```

**Editing and revision** — For a source-based edit, supply the authorized brief, source material and feedback. When a revision is part of the assignment, preserve the first draft and give the correction in the same session. Check the revised opening for lost explanation and the body for unsupported changes. For CLI follow-up, pass `--conversation "$conversation_id"` from the initial event and the correction as the new prompt. Keep the same scoped workspace and model. Do not resume another job by using the most recent conversation.

**Bounded writing or implementation** — When the packet grants edits, use a fresh working copy and name the permitted files, checks and write boundaries. Use a time limit that fits the job. This example assumes a 30-minute budget.

```sh
"$agy_bin" --model gemini-4-neon-high --sandbox --mode auto --output-format stream-json \
  --print-timeout 1800s -p "${prompt:?Set the bounded implementation prompt first}" </dev/null
```

Check the actual diff, tests, final response and denied actions. A session can return success with an empty response after a command denial. Respect denials. A resumed session counts as the same attempt only if no new hints were supplied. When Neon leads, use Codex as SECOND when available and skip a duplicate Neon CHECK. Keep unrelated write access and deployment outside the packet.

In T3, the equivalent provider is `antigravity` with model `gemini-4-neon-high`. Check the selected provider and model there separately. Use one route per review. Read the actual response and check cited evidence. If access, quota or timeout prevents review, apply the gap rule in [Procedure](SKILL.md#procedure).

## The split

Use these task rows before broader historical defaults. For three-model work, Codex reviews a Claude or Neon lead. Claude reviews a Codex lead. Apply the availability matrix for missing roles. Keep the evidence specific to the model, inputs and workflow tested.

| Part of the job | LEAD | Second does | Caveat |
|---|---|---|---|
| Independent verification from supplied evidence, as a separate deliverable | Neon, read-only | Codex reproduces the check and resolves discrepancies against the sources | Provisional. Keep implementation and corrections with the original lead. For a single question within an existing part, assign Neon as CHECK instead |
| Interpret SEO analytics and prepare a diagnostic report from supplied data | Codex: Sol or Astra 6.3, with a slight lean to Sol. Claude Opus 5.6 is the fallback. Do not give Neon interpretation | Claude checks the strongest claims against the original evidence. Neon can independently recompute a segment or denominator. Flag missing evidence before recommending changes | [December 23 comparison](docs/real-work-notes-2026-12-23.md). Both readers passed Sol and Astra 6.3 and ranked Sol higher. They split on Opus 5.6. Neon needed repair in both December rounds for unsupported causes. One repeated case, no collection test |
| Repair explanatory prose against supplied sources and editorial feedback | Prefer Codex on Astra 6.3. With a revision, Claude Opus 5.6 or Neon can also lead. Choose by context and availability | Codex reviews Claude or Neon. Claude reviews Codex. Compare the final opening, definitions, claims, table values, qualifications and link destinations to the source | [December 23 comparison](docs/real-work-notes-2026-12-23.md). Both readers accepted all three new revisions and ranked Astra 6.3 above Sol. They disagreed on Opus 5.6 against Fable 5.2. Keep writer restrictions in force |
| Small bug fix with a known reproduction, narrow files and a concrete acceptance check | Codex, Claude or Neon with authorized editing and test tools. Favor relevant context | Test the patch from a clean copy, including tie cases | [December comparison](docs/real-work-notes-2026-12-21.md). Every candidate on December 21 and in the repeat on December 23 passed nine checks. They differ on an unspecified cross-date tie, so settle that rule first. If Neon leads, check the patch size: in the [harder round](docs/harder-round-notes-2026-12-23.md) its patches were the largest on two of three bugs. Leave unknown root causes and large implementations on their own rows |
| Implement fixed copy and facts in an existing page template | Any of the three with browser support. On the Codex side use Astra 6.3 | **Required before the page passes:** compare every visible label, value and unit to its exact source field at both widths, including a record with two similar measurements. Then click the dialog close button and header controls with the sidebar open and closed. Check mobile overlays and any styling that hides or rewrites review controls | [December 23 comparison](docs/real-work-notes-2026-12-23.md). All three needed label repairs, and the template itself carries the short label. All three kept the close button usable. No general UI winner |
| Review a small diff with the full source supplied | Codex, Claude or Neon, read-only. Favor relevant context | A different model reproduces each blocking finding before anyone acts on it | [New-task round](docs/new-task-notes-2026-12-23.md). Astra 6.3, Opus 5.6 and Neon each found all 8 planted bugs with no false alarms. One small codebase. Large audits keep the row below |
| Add a scoped feature with a written spec and runnable tests | Codex, Claude or Neon with authorized editing and test tools. Favor relevant context | Review the diff and test the spec's edge cases from a clean copy, including interrupted runs | [New-task round](docs/new-task-notes-2026-12-23.md). All three passed 50 of 50 hidden tests in one small codebase. Unscoped or large work keeps the rows below |
| Fact-check a draft against supplied sources | Codex, Claude or Neon, read-only | Check disputed claims against the source. Keep a source that contradicts itself separate from a wrong claim | [New-task round](docs/new-task-notes-2026-12-23.md). All three gave the same verdict on all 30 claims. This does not cover open-web research |
| Improve a product from a vague brief | Codex on Astra 6.3 or Claude on Opus 5.6. Neon does not lead | The other one reviews. Check that existing data fields are unchanged or that every change is disclosed | [Harder round](docs/harder-round-notes-2026-12-23.md). Two blind readers split along family lines, so the order is unresolved. Neon was last in all four reviews. One brief |
| Land other mergeable code: bug fixes, feature adds, perf fixes | Claude on Opus 5.6. Ask it to fix related problems it finds, or it may report them and stop | Codex adversarial review | [Harder round](docs/harder-round-notes-2026-12-23.md): Opus 5.6 passed the project's own tests on all three real bugs, but left a related data loss for the owner to decide. 9/29: Theo still won't land 6.1 Sol's code; "harder to justify merging" than Opus's |
| Deep review / audit of a diff, PR, or subsystem | Codex (6.1 Sol) | Claude applies the fixes | 9/29: found 2 regressions Fable and Opus missed on a real PR; matched Astra on audits at half the cost. Cheap enough to run every round, not just milestones |
| Investigate before implementing: root cause, "what must change and why", triage | Codex (6.2 Sol), read-only | Claude implements | [Harder round](docs/harder-round-notes-2026-12-23.md): 6.2 Sol was the only one of five to pass every check on the hardest of three bugs. One bug, one attempt. 9/29: Theo's planned setup is Opus calling 6.1 Sol for exactly this |
| Find improvement opportunities in a codebase | Codex (6.1 Sol) | Claude picks and lands | 9/29: 87.4 vs Astra 83.8; $2.15 vs Opus $5 |
| Cleanup audit after a big rewrite (dead code, orphaned crates) | Codex (6.1 Sol) | Claude deletes | 9/29: found 1.3M of 1.8M lines unused after Opus's port; Opus hadn't noticed |
| Long unattended building, large rewrite or port | Claude | Codex audits at checkpoints | **Reversed 9/29.** TS→Rust port stuck for months on Astra/Sol; 6.1 Sol ran 4 days with no progress; Opus 5.5 finished it in about a day. Codex "follows its process rules even when they stop all progress and does not ask for help" |
| Scoped task with a crisp done-check, cheap to redo | Codex (6.1 Sol) | Claude reviews if it ships | 9/29: "incredible for scoped work"; if it ships to users, the landing row applies |
| Edit or preserve existing UI | Claude | Codex reviews for regressions | Astra destroyed UI despite "reuse UI" prompts; 9/29: 6.1 Sol "regressed again" on UI |
| Front-end design, landing pages | Claude on Opus 5.6. Astra 6.3 is the alternate when the page should be short. Neon does not lead | Codex critiques structure. Check every claim against the source and confirm that example numbers add up, especially in a Neon draft | [New-task round](docs/new-task-notes-2026-12-23.md). Opus 5.6 was voted best design in all four blind reviews and ranked first in three. Astra 6.3 was ready in all four and ranked first in one. Neon's example contradicted itself. One brief. 9/29: 6.1 Sol wrapped a game in 20+ filler taglines; "no taste". That note is about Sol, not Astra |
| Rescue a stuck or death-looping PR | Claude | Codex reviews after the rescue, before landing | Hand the PR over with "make this land"; no parallel second while Claude works |
| Smallest-possible change under scope pressure | Claude | Codex confirms diff size | Review-bot chatter bloats Codex's context |
| Follow a literal instruction (revert, rename, move) | Claude | Codex verifies the instruction was executed | Astra's "revert" incident |
| Apply an existing skill file | Claude | n/a | Codex forgets a loaded skill on later turns; re-invoke it explicitly every turn it matters (not re-tested on 6.1 Sol) |
| Honour "don't touch X" boundaries | Claude | Codex audits the diff for X | Astra looks obedient, fails worse |
| Game feel, animation curves, camera, input | Claude | Codex prototyped the visuals first | 9/29: 6.1 Sol's fish game looked better than the Sonnet demo but moved worse and ran at a lower frame rate than the Opus and Sonnet demos |
| Diagnose a deep bug beyond what reading the code shows | Codex (6.2 Sol, xhigh) | Claude implements and lands the fix as its own part | [Harder round](docs/harder-round-notes-2026-12-23.md): tested at high effort, not xhigh. Opus 5.6 tied it on the project's own tests. Needs a failed Claude attempt first (a read-only investigate pass up front is fine). Split diagnosis and fix into two parts. 6.2 Sol's cost has not been measured here |
| Swarm / 40-subagent orchestration | Codex (Astra) | Claude consumes results | 9/11 evidence only; not re-tested on 6.1 Sol. Astra's big swarm port still stalled, and 9/29 shows Claude finishing it |
| Steer mid-task with new context | Codex | — | 9/11: Astra absorbs injected context; Fable 5.1 solid, 5.6 Sol got lost. Not re-tested |
| Write prompts for other agents or draft a skill | Codex (slight) | Claude audits by hand | Both slop-loop; write skills by hand or audit them |
| Drive the computer (GUI, browser forms, non-API apps) | Codex (6.1 Sol) | — | 9/29: Astra still slightly better, 6.1 Sol close enough at the price; filled wire forms from email with zero errors, stopped before send. Irreversible clicks stay with the human |
| Fleet / infra / machine-management judgment | Codex (Astra) | Claude double-checks destructive steps | 9/29: 6.1 Sol and Opus both made small dumb mistakes; Astra made fewest |
| 3D / Blender / scene assets | Codex (Astra; 6.1 Sol for cheap passes) | Claude tunes interaction | 9/29: 6.1 Sol good at Blender CLI, but its 3D peaks sit below Astra and slightly below Opus 5.5 |
| Terminal-bench-style tool tasks | Codex (6.1 Sol) | Claude writes up | 9/29: state-of-the-art Terminal-Bench 4 in Theo's runs; Deep SWE tie with Opus max at 1/70 the price |
| Science / tool-driven research | Codex | Claude writes up | 9/11 evidence is Astra (Terminal-Bench Science); using 6.1 Sol here is an untested extrapolation |
| Other copy, brand voice and creative drafting | Claude drafts | Codex critiques | Existing preference, subject to explicit user choices; the comparisons here do not establish a general writing winner. Explanatory editing uses the specific row above |
| Audio / video editing | Neither | Codex sets up the editor via computer use | Both "GPT-3 demo" level (9/11) |
| Token-heavy, discardable exploration | Codex (6.1 Sol) | — | 9/29: $0.10/M cache reads; ~110K vs ~360K tokens per request vs Sonnet. Codex Pro now buys ~half its old API-dollar value while per-token prices also fell, so the old "~4x headroom" figure needs re-measuring before you rely on it |
