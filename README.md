# codex-claude-tandem

A skill for running **Codex** (GPT-6.1 Sol / GPT-6 Astra) and **Claude Code** (Fable 5.2 / Opus 5.5) on the same job, with one model leading each part by fit rather than by which harness you happened to open.

**The rule:** choose by the task. Four real-work comparisons, re-run on Fable 5.2, provisionally favor Codex for SEO analysis. Explanatory editing goes to Codex or to Claude on Fable 5.2. Either model can handle a small fix with a known reproduction or put fixed copy into an existing page template, with independent review. Client-facing work does not automatically go to Claude. The other assignments remain historical preferences, not conclusions from these tests.

The full split is in [routing.md](routing.md). [My notes on the changes](docs/real-work-notes-2026-11-01.md) cover the results and limits, and [my November 16 re-run on Fable 5.2](docs/real-work-notes-2026-11-16.md) updates them.

The [broader baseline](docs/model-assessments-2026-11-01.md) adds actual assessments from five other practitioners and published benchmark findings. The [evidence framework](docs/evidence-framework.md) proposes 50% our work, 35% matched benchmarks and 15% documented practitioner observations; those weights are provisional, and no combined score has been calculated. The original evidence is in [the September 11 notes](docs/source-notes.md) and [the September 29 notes](docs/source-notes-2026-09-29-gpt61-sol.md).

**How it works:** whichever model starts writes the split to a `TANDEM.md` at the project root (parts, one packet per part, swap log), hands off the parts it doesn't lead with a fixed prompt that lets the other model AGREE or CONTEST before acting, and swaps leads only on named triggers (Codex loops 3x, Claude's fix doesn't hold, a lead drops UI it was told to keep).

## Install

Both Codex and Claude Code read skills from `~/.agents/skills/`. Claude Code also reads `~/.claude/skills/`, Codex also reads `~/.codex/skills/`.

```bash
git clone https://github.com/mkhaytman87/codex-claude-tandem ~/.agents/skills/codex-claude-tandem
ln -s ../../.agents/skills/codex-claude-tandem ~/.claude/skills/codex-claude-tandem
ln -s ../../.agents/skills/codex-claude-tandem ~/.codex/skills/codex-claude-tandem
```

Then say "tandem" at the start of a job in either harness.

## Testing

The [2026-11-01 comparison](docs/real-work-notes-2026-11-01.md) covered four actual tasks, one attempt per model, with one scheduled writing correction. It supports narrow, provisional choices; it does not validate all routing rows.

The [2026-11-16 re-run](docs/real-work-notes-2026-11-16.md) repeated the same four tasks on Fable 5.2 against GPT-6.1 Sol. Two blind readers judged the analysis and writing outputs alongside the November 1 ones.

Built with the RED/GREEN/REFACTOR method from [superpowers:writing-skills](https://github.com/obra/superpowers). Three pressure scenarios, baseline vs. with-skill, on Claude Opus subagents and on the real Codex CLI. Results and what is still untested: [tests/RESULTS.md](tests/RESULTS.md).

Baseline finding worth knowing: a frontier model already picks the right lead in a forced choice. What it does not do without the skill is leave a coordination artifact the other model can read back and contest. That is the gap this skill fills.

## Caveats

- Most routing assignments still originate in Theo's September 2026 experience. The broader baseline now records other assessments and counterexamples; it does not validate or reverse those untested assignments. The four November exceptions are provisional local findings. The 9/29 video reversed the 9/11 "rewrites and ports go to Codex" row. Several "Astra" traits are Codex-harness traits. Overwrite rows when your own sessions contradict them, and note which session did.
- Codex has been observed to stop applying a loaded skill on later turns. Re-invoke it on any turn where the lead might change.
- Not yet tested: real Astra (Codex runs used Sol), multi-turn retention, a genuine two-model dispute through the tie-break table. The 2026-09-11 pressure tests ran against the v0.1 routing table and GPT-5.6 Sol; the 9/30 routing update has not been re-run through them.

## License

MIT
