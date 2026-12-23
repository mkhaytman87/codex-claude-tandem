# Four new tasks, December 23, 2026

I gave GPT-6.3 Astra, Claude Opus 5.6 and Gemini 4 Neon High four tasks none of them had seen in earlier rounds. They tied on code review, a scoped feature and fact-checking. Only the landing page separated them.

| Task | GPT-6.3 Astra | Claude Opus 5.6 | Gemini 4 Neon High |
|---|---|---|---|
| Code review: 8 planted bugs, 4 harmless changes | 8 found, no false alarms | 8 found, no false alarms | 8 found, no false alarms |
| Feature from a written spec: 50 hidden tests | 50 passed | 50 passed | 50 passed |
| Fact check: 30 claims against supplied data | 30* | 30* | 30* |
| Landing page: 4 blind reviews | Ready in all 4, first in 1 | Ready in all 4, first in 3 | Repair needed in all 4 |

*My answer key gave each model 29. All three disputed the same claim. Their answer fits the definition in the assignment better than my key does, so I count it as correct.

## The landing pages

The brief asked for a one-page site for a small job-monitoring tool, using only its README.

- **Opus 5.6** was voted best design in all four reviews. One example runs through the page and its numbers add up. The page is long, especially on a phone.
- **Astra 6.3** made the shortest page and the easiest to scan. Most of the tool's limits sit behind collapsed questions, and it describes the company summary without showing one.
- **Neon** contradicted itself. Its example goes from 11 jobs to 12, but the changes it lists are one opening, one removal and one title edit, which net to zero.

## What I changed

1. **Landing pages:** Claude still leads, now with a test behind it. Astra 6.3 is the alternate when the page should be short. The older "no taste" note was about Sol.
2. **Neon does not lead landing pages.** If it drafts one, someone else checks that the example numbers add up.
3. **Review of a small diff, a feature with a written spec, and fact checks against supplied sources:** any of the three can lead. Choose by context. Large audits and unscoped work keep their existing rows.

## Limits

- Three of the four tasks were too easy to rank these models. A tie here does not show they are equal on harder work.
- One example per task and one attempt per model.
- Claude Opus 5.6 wrote the tasks and answer keys, coordinated the round and was also a candidate.
- The landing-page readers were GPT-6 Astra and Claude Opus 5.5, older relatives of two candidates. Each read the pages twice with the labels reshuffled, so the four reviews are not four independent opinions. They worked from screenshots and source.
- Sol was not tested. I did not measure cost. Neon took the longest on the three tied tasks, but these were single runs at the same time, not a speed test.

Source packets, raw submissions, screenshots and logs stay private.
