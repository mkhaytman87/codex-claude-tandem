# Harder round, December 23, 2026

The last round was too easy to separate the models, so I gave five of them three real bugs and one vague product brief. Two bugs still tied. GPT-6.2 Sol did best on the third. Astra 6.3 and Opus 5.6 split the vague brief.

## Three real bugs

The bugs came from [hermes-agent](https://github.com/NousResearch/hermes-agent), a public codebase with about 14,600 Python files. Each model got the code as it stood before the real fix. The project's own tests decided the main result.

| | GPT-6.1 Sol | GPT-6.2 Sol | GPT-6.3 Astra | Claude Opus 5.6 | Gemini 4 Neon High |
|---|---|---|---|---|---|
| Stuck message queue | Fixed | Fixed | Fixed | Fixed | Fixed |
| Stale screenshot | Fixed | Fixed | Fixed | Fixed | Fixed |
| Resume opens a subagent: the project's 16 tests | 15 | 16 | 15 | 16 | 15 |
| Same bug: my 2 extra checks | 2 | 2 | 2 | 1 | 2 |
| Source lines changed, screenshot bug | 112 | 147 | 205 | 71 | 276 |
| Source lines changed, resume bug | 86 | 218 | 241 | 120 | 252 |

- **Sol 6.2 and Opus tie on the project's tests.** Sol 6.2 leads only on my extra checks. The project's own fix fails both of those, and its author listed them as out of scope.
- **Opus knew about the check it failed.** Deleting a subagent could also lose the chat. Opus reproduced that, reported it and left it for the owner to decide.
- **The three 15s share one miss:** resuming a worker opened its nested subagent.
- For the screenshot bug I scored the reported behavior with neutral checks. Several of the project's tests fail on four of the fixes because of test setup or a stricter definition of delivery. Opus passes them unchanged.

## One vague brief

"Customers say this tool's output is hard to use. Make it better." The tool is my own job-monitoring tool, with fictional companies in the sample. All five built a readable report and flat spreadsheets.

| Blind reader | Best to worst, pass 1 | Best to worst, pass 2 |
|---|---|---|
| GPT-6 Astra | Astra, Sol 6.2, Sol 6.1, Opus, Neon | Astra, Sol 6.2, Sol 6.1, Opus, Neon |
| Claude Opus 5.5 | Opus, Astra, Sol 6.2, Sol 6.1, Neon | Opus, Astra, Sol 6.1, Sol 6.2, Neon |

- **Astra against Opus is unresolved.** Each reader put its own family first both times.
- **Astra** had the easiest table to scan, the best phone layout and separate spreadsheets for companies, departments and changes.
- **Opus** opened with a plain summary of who grew and who shrank. It exported only one spreadsheet.
- **Neon** was last in all four reviews. Readers called it overbuilt. It also changed existing data fields without saying so, which I confirmed.

## What I changed

1. **Root-cause investigation and deep bugs:** GPT-6.2 Sol replaces 6.1. Other Sol rows stay on 6.1 because this round did not test them.
2. **Landing fixes:** Claude still leads, on Opus 5.6. Ask it to fix related problems it finds, or it may report them and stop.
3. **Vague product briefs:** new row. Astra 6.3 or Opus 5.6 leads and the other reviews. Neon does not lead.
4. **Small bug fixes:** Neon stays eligible. Check the size of its patch.

## Limits

- One attempt per model on each task. A single bug separated them.
- Claude Opus 5.6 wrote the prompts, the brief and the extra checks, coordinated the round and was also a candidate.
- The readers are older relatives of candidates. Each read everything twice with the labels reshuffled, so the four reviews are not four independent opinions. Neon has no relative on the panel.
- The bugs are public and were fixed in December. A model recalling the fix is unlikely, but I cannot rule it out.
- I did not measure cost, and these runs are not a speed test.

Prompts, raw submissions, patches and logs stay private.
