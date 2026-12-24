# codex-claude-tandem

Run **Codex**, **Claude Code** and **Gemini** (Neon, through Antigravity) on the same job. Each part gets one lead and, when available, a different model to review it. The skill picks the lead by task, based on side-by-side tests and other people's documented experience.

[routing.md](routing.md) has the full split. Its [Model selection](routing.md#model-selection) table lists the current model versions, which change often.

## What the tests found

| Work | Who leads now |
|---|---|
| Interpreting search analytics | Codex |
| Explanatory editing | Codex preferred. Any of the three can lead with a revision pass |
| Small bug fixes, scoped features, small-diff review, fact checks against supplied sources, fixed copy in an existing template | Any of the three |
| Root-cause and deep-bug diagnosis | Codex |
| Landing fixes | Claude |
| Landing pages | Claude, with Codex as the alternate for short pages |
| Improving a product from a vague brief | Codex or Claude |

Most of these rest on one example per task. Each round has its own notes:

- [December 23, harder round](docs/harder-round-notes-2026-12-23.md): three real bugs and a vague product brief, five models
- [December 23, new tasks](docs/new-task-notes-2026-12-23.md): code review, a scoped feature, a fact check and a landing page
- [December 23, repeat of the original four tasks](docs/real-work-notes-2026-12-23.md) on newer models
- [December 21](docs/real-work-notes-2026-12-21.md): the first round with Neon
- [November 16](docs/real-work-notes-2026-11-16.md) and [November 1](docs/real-work-notes-2026-11-01.md): Codex and Claude only

Rows I haven't tested still come from Theo's videos ([September 11](docs/source-notes.md), [September 29](docs/source-notes-2026-09-29-gpt61-sol.md)). The [November baseline](docs/model-assessments-2026-11-01.md) adds five other practitioners and published benchmarks. The [evidence framework](docs/evidence-framework.md) explains how I weigh them.

**Think a row is wrong?** [Add your own test](CONTRIBUTING.md). It takes one real task and an evening, and private work counts. The [rules](evidence/METHOD.md) explain how results change the table. Join in on [the board](https://aibuildersguild.com/board/1/).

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

## Testing the skill itself

The rounds above test which model does the work best. The tests here check whether the skill changes how a session coordinates.

Built with the RED/GREEN/REFACTOR method from [superpowers:writing-skills](https://github.com/obra/superpowers). Three pressure scenarios, baseline vs. with-skill, on Claude Opus subagents and on the real Codex CLI, in September 2026. Results and what is still untested: [tests/RESULTS.md](tests/RESULTS.md).

Baseline finding worth knowing: a frontier model already picks the right lead in a forced choice. What it does not do without the skill is leave a coordination artifact the other model can read back and contest. That is the gap this skill fills.

## Caveats

- Many rows still come from one developer's experience in September 2026, on older models. Rows with a local test link to it. Overwrite rows when your own sessions contradict them, and note which session did.
- The same model coordinated the December 23 rounds, wrote the new tasks and competed in them. Blind readers tended to favor their own model family.
- Codex has been observed to stop applying a loaded skill on later turns. Re-invoke it on any turn where the lead might change.
- The coordination tests ran on September 11 against the first routing table and older models. They have not been repeated on any later version, or with Neon. Multi-turn retention and a real dispute settled by the tie-break table are also untested.

## License

MIT
