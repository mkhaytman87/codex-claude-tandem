# Add your own test

The [routing table](routing.md) says which model should lead which kind of work. Most tested rows rest on one task, run once, by one person. Your results can back up a row or show it's wrong.

You need one real task and an evening. You don't need to share private code.

## Three ways to help

| What you have | What it does |
|---|---|
| **A field note.** Something you saw in real work: a win, a failure or a lead change | Tells us what to test next. A clear failure can add a warning to a row. It never changes who leads. |
| **A paired test.** Two models, the same task, with the plan posted first | Counts as one result for that matchup. |
| **A confirmation.** A paired test of a matchup someone else has tested, on a different task | Once two unconnected people agree and one side is two tasks ahead, the row can change. |

## Run a paired test

**1. Pick one question.**
- **Who should lead?** Two models each do the whole job, with no reviewer.
- **Who reviews better?** Two reviewers each check a copy of the same finished draft. To learn whether a second model helps, make one of them a fresh session of the model that wrote the draft. Otherwise you can't tell a second model from a second look.

**2. Post the plan before you run anything.** Reply in [the board thread](https://aibuildersguild.com/board/1/) or open a [test issue](https://github.com/mkhaytman87/codex-claude-tandem/issues/new?template=paired-test.yml).

**3. Keep both sides equal.** Same files, prompt, tools and time limit. Use a fresh session for each. Neither sees the other's work.

**4. Grade against your plan.** Use tests or facts you can check wherever you can. If it comes down to judgment, hide which model did what and ask a person who doesn't know.

**5. Post both results, whatever happened.** Ties, failures and abandoned runs all count.

Copy this into your post:

```
PLAN
Row in the routing table (copy its first cell):
Question: who leads / who reviews better
Task, where it came from, and why this one:
Who wrote the task, and who decides what's right:
Is the task or its answer already public?
Have you already tried either model on it?
Side 1 (model, effort, tool and version):
Side 2 (model, effort, tool and version):
Both sides get (files, prompt, tools, time limit):
Run together, or which goes first (flip a coin):
Leading: it passes if (and who makes a blind pick if both pass, if you want one)
Reviewing: who wrote the draft, and what counts as a real problem
Any connection to a model company:

RESULT
Time of the first run, with time zone:
Every run you started, including ones you threw out and why:
Leading: pass / needs repair / failed for each side, and why
Reviewing: real problems and false alarms for each side, with one example
Time and cost for each side, if you have them:
Anything that didn't go to plan:
What someone else can check (links, or what's private):
```

The full rules, including private work and how results add up, are in [evidence/METHOD.md](evidence/METHOD.md).

## Tests we want most

All three compare reviewers.

1. **Does a second model review better than the first model reviewing itself?** Opus 5.6 writes a real change of 50 to 300 lines. Give the same draft to a fresh Opus 5.6 and to GPT-6.1 Sol. The skill rests on this, and nobody has tested it here.
2. **Who should review hard code?** Take a real pull request where you already know what broke later. Compare GPT-6.1 Sol, which leads that row now, with GPT-6.2 Sol, Opus 5.6 or Neon. Give them the code as it was then, with no later history and no web access, and don't mention that something broke.
3. **Does Neon catch what the first reviewer missed?** Save a draft and its first review. Give the draft to Neon and to a fresh session of the first reviewer, without showing either the first review. Count only the real problems the first review missed. For the row, write "Extra check by Neon".

## What we won't take

- Leaderboards or overall model scores. The table is about specific kinds of work.
- Results with the losing or failed runs left out.
- Anything you don't have permission to share. Check for names, keys and client details first.
