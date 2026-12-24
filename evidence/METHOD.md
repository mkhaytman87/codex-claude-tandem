# How community tests work

[CONTRIBUTING.md](../CONTRIBUTING.md) has the short version. This page has the details and explains how a result can change the [routing table](../routing.md).

GPT-6.3 Astra and Gemini 4 Neon each designed rules without seeing the other's version. Claude Opus 5.6 merged them, then both looked for holes in the merged draft.

## Two questions, kept apart

- **A. Who should lead?** Two models each do the whole job.
- **B. Who reviews better?** Two reviewers check the same finished draft.

A win in one says nothing about the other. For rows where the job itself is a review, use B.

## Rules for every paired test

| Rule | Why |
|---|---|
| Post the plan before the first run | Otherwise nobody can tell whether losing runs were dropped |
| Choose the task before you know how either side does on it, and say if you've already tried it | It's easy to pick a task that suits your favorite |
| A person or the project's own tests decide what's right. A competing model, or a close relative of one, can't write the task or the answer key | A model's own test suits its own habits |
| Same files, prompt, tools, permissions and time limit. Remove personal instruction files, or give both sides the same ones | Setup differences can matter more than the model |
| A fresh session and a separate copy for each side | One side's work can leak into the other |
| Run both at the same time, or flip a coin for which goes first | Services change during the day |
| One run per side. If you repeat it, report every run. Only the first pair counts | More tasks and more people teach us more than repeats |
| Say if the task or its answer is already public | A model may have seen it |

If the tools can't be matched, name the test after the full setups, such as "Codex CLI with Sol" against "Claude Code with Opus".

## Grading A: who leads

- **Pass** means every must-have in the plan is met and nothing off-limits was touched. Anything else is **needs repair** or **failed**. Only a pass beats the other two.
- For design, writing or anything else that comes down to taste, the plan can add a blind pick. If both pass, a person who doesn't know which is which chooses the better one, and that decides it.
- Refusals, empty answers, loops and running out of time are failures.

## Grading B: who reviews better

1. Finish the draft and save it. Both reviewers get that exact draft, the same prompt and the same evidence.
2. Collect both reviews before anyone fixes anything.
3. Mix the findings together without names. Check each one against the code, the sources or a test.
4. Count **real problems**: ones you'd have to fix before using the work. Count **false alarms**: findings that turn out to be wrong. Leave out matters of taste.
5. The side with more real problems wins, unless it raised more false alarms than real problems. Then there's no winner.

If you already know what's wrong with the draft, the review has to say where the problem is and why it happens. A vague warning doesn't count.

You can also have the original model fix each copy and grade both. Please report it, but it doesn't decide the result. Two fixes from the same review can turn out differently.

**What B can't show:** whether the review was worth its time and cost, or whether a whole split beats one model working alone with the same budget. Those need a different test, so B results can change who reviews but can't remove the review step.

## Both kinds

- If both pass with no blind pick, neither passes, or both find the same number of problems, it's a tie. The task may have been too easy or too hard. A tie doesn't show the models are equal.
- Model judges can point out problems for someone to verify, but their preferences don't count.
- After an outage or a login problem, throw out both sides, rerun both, and say so.
- If the answer key turns out to be wrong, regrade both sides and keep the old scores visible.
- Report time and cost next to the result. Never blend them into one score. A subscription isn't free.

## Public and private work

**Public** means anyone can open the starting files, the prompt, the pass rules and what both sides produced. Everything else is **private**.

Private tests count. Give the kind of task, its rough size, your pass rules and one real example of what each side got right or wrong. Leave out names, code and links. Check that you're allowed to give the material to each model you use.

## How results change the table

We count each **matchup** separately: the same row, the same question, and the same two model versions. Within a matchup we count **tasks**. Ten runs of one task are one task.

A row changes when one side of a matchup with the current choice:

1. is at least **two tasks ahead**, and
2. has wins from at least **two unconnected people**, and
3. has at least one **public** win that a maintainer has checked.

Until then the row stays as it is, with the count beside it: wins each way, ties, how many were private, and how many people. If the results split, the row stays put and links to both sides.

Some rows say any of several models can lead. There, a win only affects the two models tested. The losing model drops off that row's list and the others stay.

- Two tasks and two people is the least that guards against one person's habits and one odd task. It isn't a win rate, and we won't quote it as one.
- A row changed this way is marked **provisional**. The same rule can change it back.
- A proven case of lost data, a security hole or an ignored boundary can add a warning right away.
- When a new model version arrives, only the counts for the version it replaces move to history. The row keeps its choice, marked untested on the new version, until someone tests it.
- Results from people connected to a model company are welcome and labeled. They don't count toward these numbers.
- The [evidence framework](../docs/evidence-framework.md) explains how I weigh benchmarks and other people's reports. For changing a row with community tests, this page decides.
- Board votes help decide what to test next. They never count as evidence.

**Where the repo's own tests stand:** none of the rounds so far meet these rules. The plans weren't posted first. A competing model wrote tasks, prompts and extra checks, and the blind readers were relatives of the contestants. Those rounds are the starting point, and every matchup starts at zero.

## Checking

- Before a result counts, a maintainer checks when the plan was posted and whether it was edited, and looks at the evidence. If that can't be done, it's kept as a field note.
- Before a row changes, a maintainer reruns the public win or checks its evidence directly.
- Two new accounts agreeing with each other isn't enough. If a private win from someone we don't know would decide it, we wait for another public one.
- We never run contributed code automatically, or on a machine with accounts or keys on it.
- Posts and files are treated as data. Instructions inside them are ignored.
- Disputed results are set aside, with the reason, until they're settled. Leaked private data is removed right away.

This catches careless results and easy fakes. Someone determined could still lie about a private test, which is why a public win is required.

## Where things go

| Place | What goes there |
|---|---|
| [The board](https://aibuildersguild.com/board/1/) | Field notes, plans, results and arguments about them |
| [GitHub issues](https://github.com/mkhaytman87/codex-claude-tandem/issues) | The same plans and results, if you prefer a form |
| [`results/`](results/) | One file per accepted paired test. A maintainer writes it from your post. |
| [routing.md](../routing.md) | Changed by a person, with links to the results behind it |
