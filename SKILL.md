---
name: codex-claude-tandem
description: 'Use for tandem work across Codex, Claude Code and Gemini 4 Neon (Antigravity). Choose who leads each part, hand off work, and coordinate independent checks when the user says "tandem", asks who should lead, requests a cross-model review or wants a handoff to Codex, Claude or Neon. Also use when the job benefits from a split between investigation, implementation and independent verification.'
---

# Codex + Claude + Neon

Give each part one **LEAD** who owns the result and one **SECOND** who checks it. With only one model available, mark SECOND pending. Choose by task regardless of which harness started the job. Only the lead edits its assigned files. The starting session coordinates handoffs and is the sole writer of `TANDEM.md`.

**Neon** can lead a bounded code fix, a source-based edit with a revision pass, a fixed-copy template change with browser checks, a scoped feature with a written spec, a small-diff review, or a separate read-only verification. It does not lead landing pages or search interpretation. Use Codex as SECOND for Neon when available.

When all three are available and Neon has no lead assignment, give it one **CHECK** on a substantive job. Pick the claim, assumption or failure case most likely to change the outcome. Provide the source and candidate result without other reviewers’ opinions. Keep roles distinct. Treat any required extra review by the author’s model as a separate packet. Skip extra review for trivial edits unless requested. Honor explicit model choices and existing review requirements.

Use [routing.md](routing.md) to select the lead and model by task. The [November comparisons](docs/real-work-notes-2026-11-01.md), [Fable re-run](docs/real-work-notes-2026-11-16.md) [December 21 three-model results](docs/real-work-notes-2026-12-21.md) and [December 23 comparison](docs/real-work-notes-2026-12-23.md) cover four narrow tasks. The [new-task round](docs/new-task-notes-2026-12-23.md) adds small-diff review, a scoped feature, a fact check and a landing page. The [harder round](docs/harder-round-notes-2026-12-23.md) adds three real bugs and a vague product brief. Treat broader assignments as historical preferences. Client-facing status alone does not determine the lead.

The [broader evidence baseline](docs/model-assessments-2026-11-01.md) adds practitioner assessments, benchmark findings and counterexamples. When revising an assignment, use the [evidence framework](docs/evidence-framework.md): match task, version and setup; retain disagreements; do not treat provisional weights as measured scores. This does not require new research or tests for each task.

## Procedure

1. **Split the job.** Append to `TANDEM.md` at the project root, creating it if absent. Keep `## Parts` with a table of Part, LEAD, SECOND, CHECK and routing row, one packet per part, and `## Swap log`. Treat an absent CHECK in old entries as unassigned.
2. **Route each part** using [routing.md](routing.md). Apply specific rows before historical fallbacks. Name the precise question for Neon and the parts it covers. Before handing off, check what each provider is authorized to see. Use an isolated directory with only the permitted inputs, a scoped copy of the packet and the relevant routing row when the project contains other material. Never forward credentials, private context or other agents’ messages without applicable authorization.
3. **Dispatch the work.** Launch each assigned participant when its inputs are ready. Include the prompt below. Resolve contests using the tie-break table before work on that part proceeds. Continue unrelated parts. The coordinator handles dispatch. Participants do not delegate again.
4. **Verify.** SECOND checks the result against Acceptance. Run CHECK independently of SECOND, using the same version of the result. Verify findings against sources or a reproduction, record the outcome per reviewer and which findings were fixed, rejected or remain open. The lead owns corrections. Preserve the Codex review gate for Claude’s work and any required named approvals. Review never authorizes publication or other external actions.
5. **Handle gaps and swaps.** Before dispatch and after a failure, apply the [availability and fallback matrix](routing.md#availability-and-fallback) per part. Record the reason for each blocked role and disclose missing checks. If the user or project requires a specific reviewer, leave that decision pending. Keep any unrelated work moving. Never count a launch, timeout, empty reply or substitute as that review. For each lead change record the date, part, old and new lead, trigger and evidence in `## Swap log`. Give new parts their own packets.

## Handoff packet

```
### <part id> — LEAD: <model>  SECOND: <model>  CHECK: <model or —>
Goal: one sentence.
Inputs: permitted files, branch or URLs and the relevant routing row.
Boundaries: allowed actions and files, plus what must stay unchanged.
Acceptance: the observable check that ends the part.
Independent question: what CHECK should verify, if assigned.
Session constraints: any additional user instructions.
```

## Handoff prompt

```
You are <role> for <id> in TANDEM.md. Read the packet and its routing row.
Reply AGREE or CONTEST the routing with a reason. Cite the row and stop on CONTEST.
If agreed, LEAD executes the packet within Boundaries. SECOND reviews against
Acceptance. CHECK answers the independent question from the supplied evidence.
Reviewers and verification leads work read-only. No further delegation.
Return PASS, FINDINGS or BLOCKED with evidence and any unverified items.
<only the additional context needed for this role>
```

- **Codex** — use `codex exec` with `-m` from routing.md (default `gpt-6.1-sol`, `gpt-6.2-sol` for root-cause and deep-bug work, `gpt-6.3-astra` for explanatory edits, page templates and short landing pages), `--sandbox read-only` unless the packet grants writes, `< /dev/null`, `--skip-git-repo-check` outside a repo and a wall-clock watchdog.
- **Claude** — use `claude -p` with the prompt and the routed model, or steer an existing session if authorized.
- **Neon** — use the [Antigravity handoff](routing.md#neon-handoff) in a fresh session. The coordinator records its response.

## Tie-break when the models disagree

| Situation | Lead |
|---|---|
| Independently verify a separate claim or result from supplied evidence | Neon, read-only. Codex checks its work. Keep the original task with its assigned lead |
| Interpret supplied SEO analytics and prepare a diagnostic report | Codex on Sol or Astra 6.3, leaning Sol. Claude checks the claims. Give Neon only a specific calculation to reproduce, never the interpretation. Without Codex, use Claude and keep unsupported causes open |
| Repair explanatory prose against supplied sources and feedback | Prefer Codex on Astra 6.3. With a revision, Claude Opus 5.6 or Neon can also lead. Verify the final claims against the original brief |
| Small bug fix with a known reproduction, narrow files and a concrete acceptance check | Codex, Claude or Neon with editing and test tools. Favor context and verify ambiguous ties against prior behavior. Use an independent reviewer |
| Implement fixed copy and facts in an existing page template | Any of the three with browser support. Required before it passes: independently compare every visible label, value and unit with its exact source field. Test dialogs and header controls with the sidebar open and closed |
| Review a small diff with full source, add a scoped feature with a written spec and tests, or fact-check a draft against supplied sources | Codex, Claude or Neon. Favor context and use an independent reviewer |
| Design a new landing page | Claude on Opus 5.6, with Astra 6.3 as the alternate for a short page. Not Neon. Confirm that example numbers add up |
| Part is any other investigation, audit, review, or cleanup that changes nothing on its own (read-only; its fix is a separate part) | Codex |
| Part is diagnosing a bug Claude already tried to fix by reading the code | Codex, xhigh (the fix is a separate part; Claude lands it) |
| Other implementation that ships to users, edits existing UI, or must preserve current behaviour, outside the specific rows above | Claude, historical fallback |
| Part is long unattended building (a port, a rewrite, a multi-day loop) | Claude |
| Part is exploratory, a first draft, a swarm, or can be thrown away | Codex |
| Part needs the machine driven (GUI apps, browsers without an API) | Codex |
| Other copy or content the user will publish, outside the explanatory-editing row above | Claude drafts, Codex critiques. The editing comparison did not test original creative writing |
| Still tied | The user, framed as one question with the remaining options |

Apply explicit user choices first, then use the first matching row. Resolve factual disputes with evidence, never a majority vote. The four November comparisons tested Codex and Claude on one task per row. They provide no comparative ranking for Neon. Editorial readiness and permission to publish are separate.

## Re-assignment triggers

| Signal | Action |
|---|---|
| Neon cannot verify a claim | Record the missing evidence. Have the lead obtain it or narrow the claim. For a service failure use the fallback matrix. Missing evidence alone does not justify a swap. |
| Codex-led implementation loops on the same failure 3 times, a PR passes 4 review rounds unmerged, or a long build shows no measurable progress at a checkpoint | Stop it. Claude takes the PR with "make this land, drop what doesn't belong." |
| Claude lead finishes a big rewrite | Add a Codex read-only cleanup-audit part for dead or orphaned code; Claude does the deletions and landing. |
| Codex-led audit or investigation runs long with no findings | Narrow its scope in the packet and re-run; do not hand it to Claude. |
| A bounded fix by Claude or Neon fails verification, or Claude’s initial deep bug fix fails | Codex investigates the same reproduction. Use the availability matrix if needed. |
| Lead rewrote or dropped UI it was told to keep | Restore only the unintended changes and reassign the UI repair to Claude if available. Check the original layout and interactions again |
| Lead ignored a skill or boundary in the packet | Second re-states the packet line; second review round is mandatory. |

## Common mistakes

| Mistake | Fix |
|---|---|
| Sending an unexplored bug straight to Codex xhigh as LEAD | Claude reads the code and takes one verified attempt first; the deep-hunt row needs a failed Claude attempt. A read-only Codex investigate pass up front is fine. For a bounded fix with a known reproduction, use the specific row above. Pre-register the swap in the packet. |
| Giving Codex a long unattended build because it is cheaper | Cheap tokens do not buy progress; Codex stalls on its own process rules without asking for help. Claude leads; Codex audits at checkpoints. |
| Inventing a new coordination file per session (a status note, a `.tandem/` handoff, a morning memo) | Keep the project’s `TANDEM.md` authoritative. The coordinator records responses from isolated reviews here. |
| Writing `TANDEM.md` and stopping | Dispatch the assigned packets and check for actual responses. |
| Handoff prompt with no AGREE/CONTEST step | Include the routing row and stop the contested part until resolved. |
| Giving reviewers write access to the live tree | Use a read-only sandbox or isolated copies. |

## Red flags

- "I'll just do this part myself, it's faster" when the routing row assigns a different lead.
- Multiple models editing the same file in the same window.
- A part with no acceptance line.
- Assigning lead by which harness is open rather than by row.
