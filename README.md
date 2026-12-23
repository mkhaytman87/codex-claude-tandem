# codex-claude-tandem

Run **Codex**, **Claude Code** and **Gemini 4 Neon** on the same job. Give each part one lead and a reviewer when available. Neon can lead a bounded fix, a source-based revision, a fixed-copy template change, a scoped feature, a small-diff review or a separate verification. Otherwise it independently checks a consequential claim or failure case.

The [December 23 comparison](docs/real-work-notes-2026-12-23.md) tested GPT-6.3 Astra, Claude Opus 5.6 and Neon on four assignments. Astra was the only one of the three that both blind readers passed for search analysis, though both ranked Sol's earlier report higher. All three passed the code repair and revised article. Every page needed a measurement-label fix. The [December 21 comparison](docs/real-work-notes-2026-12-21.md) covers Sol, Fable 5.2 and Neon.

A [second December 23 round](docs/new-task-notes-2026-12-23.md) used four new tasks. All three tied on code review, a scoped feature and fact-checking. On the landing page, blind readers preferred Opus 5.6, with Astra 6.3 also ready to publish. Neon's page needed a repair.

A [harder round](docs/harder-round-notes-2026-12-23.md) the same day gave five models three real bugs and a vague product brief. Two bugs tied. GPT-6.2 Sol did best on the third, narrowly ahead of Opus 5.6. Blind readers split between Astra 6.3 and Opus 5.6 on the brief and ranked Neon last.

The full split is in [routing.md](routing.md). [My notes on the changes](docs/real-work-notes-2026-11-01.md) cover the results and limits, and [my November 16 re-run on Fable 5.2](docs/real-work-notes-2026-11-16.md) updates them.

The [broader baseline](docs/model-assessments-2026-11-01.md) adds actual assessments from five other practitioners and published benchmark findings. The [evidence framework](docs/evidence-framework.md) proposes 50% our work, 35% matched benchmarks and 15% documented practitioner observations; those weights are provisional, and no combined score has been calculated. The original evidence is in [the September 11 notes](docs/source-notes.md) and [the September 29 notes](docs/source-notes-2026-09-29-gpt61-sol.md).

**How it works** — The starting session records the split, packets and lead changes in `TANDEM.md`. Participants can agree or contest their assignments. The coordinator checks returned evidence and records gaps. Use the [fallback matrix](routing.md#availability-and-fallback) when one or more models cannot participate. Any required review stays pending until completed.

## Install

Both Codex and Claude Code read skills from `~/.agents/skills/`. Claude Code also reads `~/.claude/skills/`, Codex also reads `~/.codex/skills/`.

```bash
git clone https://github.com/mkhaytman87/codex-claude-tandem ~/.agents/skills/codex-claude-tandem
ln -s ../../.agents/skills/codex-claude-tandem ~/.claude/skills/codex-claude-tandem
ln -s ../../.agents/skills/codex-claude-tandem ~/.codex/skills/codex-claude-tandem
```

Say “tandem” in Codex or Claude Code. For Neon, use a signed-in Antigravity CLI (`agy models`) or the Antigravity provider in T3. See [Neon handoff](routing.md#neon-handoff) for model selection and input isolation. Existing two-model packets still work.

For example, “Tandem, fix this totals bug and have Neon independently check the rounding cases.”

## Testing

The [2026-11-01 comparison](docs/real-work-notes-2026-11-01.md) covered four actual tasks, one attempt per model, with one scheduled writing correction. It supports narrow, provisional choices; it does not validate all routing rows.

The [2026-11-16 re-run](docs/real-work-notes-2026-11-16.md) repeated the same four tasks on Fable 5.2 against GPT-6.1 Sol. Two blind readers judged the analysis and writing outputs alongside the November 1 ones.

Built with the RED/GREEN/REFACTOR method from [superpowers:writing-skills](https://github.com/obra/superpowers). Three pressure scenarios, baseline vs. with-skill, on Claude Opus subagents and on the real Codex CLI. Results and what is still untested: [tests/RESULTS.md](tests/RESULTS.md).

Baseline finding worth knowing: a frontier model already picks the right lead in a forced choice. What it does not do without the skill is leave a coordination artifact the other model can read back and contest. That is the gap this skill fills.

## Caveats

- Most routing assignments still originate in Theo's September 2026 experience. The broader baseline now records other assessments and counterexamples; it does not validate or reverse those untested assignments. The four November exceptions are provisional local findings. The 9/29 video reversed the 9/11 "rewrites and ports go to Codex" row. Several "Astra" traits are Codex-harness traits. Overwrite rows when your own sessions contradict them, and note which session did.
- Codex has been observed to stop applying a loaded skill on later turns. Re-invoke it on any turn where the lead might change.
- Not yet tested: Astra in the pressure scenarios (those Codex runs used Sol), multi-turn retention, a genuine two-model dispute through the tie-break table. The 2026-09-11 pressure tests ran against the v0.1 routing table and GPT-5.6 Sol; the 9/30 routing update has not been re-run through them.

## License

MIT
