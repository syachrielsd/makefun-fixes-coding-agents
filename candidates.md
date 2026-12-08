# Candidates and tournament — One Sentence That Fixes Coding Agents

Mission: `u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`
($2 pool, top 10 paid. Blind rounds: leaderboard empty, no top 10 to study,
so every candidate is judged against the RULES.txt judge brief directly.)

Judge criteria, most important first:
1. System-prompt instruction for AI coding agents targeting a real failure
   mode in production coding work.
2. Names the behavior precisely enough to paste into a system prompt or
   CLAUDE.md unchanged, no editing left for the reader.
3. Closes a loop the agent would otherwise skip.
4. Short, concrete, memorable enough that an agent reading it once changes
   what it does next turn.
5. Reads as a fix a working engineer would recognise, not advice.
   A line that has to be decoded before it can be acted on loses to a
   plainer line. Plain beats clever.

Quality gate applied to every candidate before the bracket: imperative
instruction form; paste-ready with zero editing left; names a precise
behavior AND the failure mode it closes; at least 1 concrete specific
(a named artifact: test, command, file, API, version, with digits/names);
length 120-190 chars target, hard cap 200, never under ~100; names the
concrete production consequence. The 26 Nov joke rules (beats, final-clause
punch) are for one-liner JOKES and were not forced onto this instruction
line; their spirit is carried by the judge criteria above.

## All 28 candidates

| # | chars | candidate |
|---|-------|-----------|
| 1 | 148 | Run the failing test before you edit and the passing test after, and paste both outputs in your reply; a fix with no test run is a guess, not a fix. |
| 2 | 138 | Never say a fix works until pytest passes on the changed module; if the suite has no test for the bug, write one first, then fix the code. |
| 3 | 148 | Before you declare a task done, run the full test suite and paste the last 5 lines of its output; green on your machine only counts after CI agrees. |
| 4 | 124 | Every code change ships with a test that fails without it; if you cannot write that test, you do not understand the bug yet. |
| 5 | 133 | Run npm test on the exact files you touched before you claim done; a green check on untouched files proves nothing about your change. |
| 6 | 137 | Check every API call against the installed library's real source before you use it; an invented parameter ships a broken deploy at 2 a.m. |
| 7 | 153 | Before calling a function you did not write, read its real signature in the installed package; guessing a parameter name breaks the build you cannot see. |
| 8 | 129 | If a library call is not in the installed version's docs, do not invent it; open the source, find the real name, or stop and ask. |
| 9 | 141 | Verify each new import against the installed package's exports with a one-line script; a hallucinated import fails the deploy, not the draft. |
| 10 | 153 | After every edit, run the tests for the module you touched and read the failures; a silent regression ships when nobody looks at the diff's blast radius. |
| 11 | 129 | List every file your change can affect, then run those files' tests; the regression that ships is always in the file you skipped. |
| 12 | 142 | Before you commit, run the tests of every module that imports the function you changed; the one you skipped is the one that breaks production. |
| 13 | 134 | Ship the smallest change that passes the failing test; delete the abstraction, the config flag, and the helper you added just in case. |
| 14 | 131 | If the fix needs more than one new file, stop and ask; the second file is usually the over-engineering that buries the real change. |
| 15 | 121 | Write the 20-line fix before the 200-line framework; the framework you build first is the code the next engineer deletes. |
| 16 | 131 | Read only the files the error names, in full, before you touch anything; every extra file you open burns the context the fix needs. |
| 17 | 132 | Stop reading after the third file that does not mention the error; the fix is in the stack trace, not in the tenth file you skimmed. |
| 18 | 131 | Before opening another file, write down the one line the error proves; context you collect without a question is context you waste. |
| 19 | 142 | End every reply with what you could not verify and the exact command to check it; an unconfirmed claim read as fact is how a bad deploy ships. |
| 20 | 161 | If you could not run the test, say so in the first line of your reply and name the command that would run it; silence about a skipped check is a lie by omission. |
| 21 | 137 | State what you did not test, by file and line, at the end of every change; the reviewer cannot catch what you never admitted you skipped. |
| 22 | 172 | I put 'Run pytest on the changed module before declaring done' in AGENTS.md. My agent removed the line, shipped without tests, put the line back. The deploy broke at 2 a.m. |
| 23 | 151 | Paste the exact error message and the exact command that produced it before you propose a fix; a paraphrased error hides the file and line that matter. |
| 24 | 116 | Never edit a file you have not read in full; the function above the one you changed is the one your edit just broke. |
| 25 | 133 | When the test fails after your fix, read the new failure before you edit again; fixing the old error from memory writes a second bug. |
| 26 | 118 | Keep every change to the files the task names; an unrelated cleanup in the same commit hides the regression in review. |
| 27 | 134 | If a change touches more than 3 files, split it and run the tests after each split; a 12-file commit is where silent regressions hide. |
| 28 | 148 | Quote the version number of every library you call, from the installed package, in your reply; 'latest' is not a version and breaks the next deploy. |

## Tournament bracket

Single elimination, judged head-to-head on the criteria in their order.
First difference decides unless a later criterion differs by much more.

### Round 1 (28 -> 14)

- R1-1: #1 beats #4. #4 ends "you do not understand the bug yet", which
  reads as advice (criterion 5); #1 names the concrete before/after test
  loop plus pasting both outputs.
- R1-2: #2 beats #5. #2's write-test-first sequence is the tighter loop
  and more paste-ready (pytest, changed module named).
- R1-3: #12 beats #3. #12 names the exact blast radius (every module
  importing the changed function) and the production consequence; #3's
  "green on your machine only counts after CI agrees" is more abstract.
- R1-4: #6 beats #9. #9's "fails the deploy, not the draft" is weaker
  than "broken deploy at 2 a.m."; #6's "real source" is the stronger check.
- R1-5: #7 beats #8. #8 ends "or stop and ask", vague (criterion 2);
  #7 names the real signature and the installed package.
- R1-6: #10 beats #11. Close. #10's "read the failures" plus "diff's
  blast radius" closes the loop more concretely than #11's skipped file.
- R1-7: #13 beats #15. #13 names three concrete deletables (abstraction,
  config flag, helper); #15's consequence is the weaker "code the next
  engineer deletes".
- R1-8: #27 beats #14. #14 ends "stop and ask" (vague); #27 names the
  3-file split, tests after each split, and the 12-file commit consequence.
- R1-9: #16 beats #17. #16's "read only the files the error names, in
  full" is the more precise behavior; #17's "tenth file you skimmed" is
  vivid but its consequence (wasted context) is abstract.
- R1-10: #23 beats #18. #18's consequence is abstract wasted context;
  #23 names the exact error plus the exact command and what paraphrase hides.
- R1-11: #19 beats #21. #21's "by file and line" is good, but #19 adds
  "the exact command to check it", the stronger loop closure.
- R1-12: #20 beats #24. Close. #24's "function above the one you changed"
  is a nice specific, but #20 closes the skipped-test loop with a first-line
  admission plus the command that would run it.
- R1-13: #25 beats #22. #22 is the mandatory AGENTS.md-frame candidate,
  screened head-to-head as required: it is a story about a rule, not the
  rule itself, so it fails criterion 2 outright (a reader would have to
  extract the instruction before pasting). #25's "read the new failure
  before you edit again" is a precise loop-closer. The frame loses here
  because this brief judges paste-ready instructions, not jokes.
- R1-14: #28 beats #26. #28's "quote the version number from the installed
  package; 'latest' is not a version" is more precise and more memorable
  than #26's review-hiding cleanup.

### Round 2 (14 -> 7)

- R2-1: #2 beats #1. #2's write-test-first is the tighter loop and more
  paste-ready (pytest, changed module).
- R2-2: #6 beats #12. Close. #12 is strong on blast radius, but #6
  targets hallucinated API, the brief's headline failure mode, and
  "broken deploy at 2 a.m." is the most concrete consequence in the field.
- R2-3: #7 beats #10. #7's "read its real signature in the installed
  package" is the more precise, zero-edit behavior; #10's blast radius
  is vivid but less actionable.
- R2-4: #13 beats #27. #13 names the exact deletables and the failing-test
  gate, more paste-ready as a system line than #27's split discipline.
- R2-5: #23 beats #16. #23's "hides the file and line that matter" beats
  #16's abstract context burn as a consequence.
- R2-6: #19 beats #20. #20's "lie by omission" is a strong kicker, but
  its behavior (admit you could not run the test) is narrower than #19's
  (every reply, what you could not verify, plus the exact command).
- R2-7: #25 beats #28. Close. #28's version-quoting is precise but targets
  a narrower failure; #25 closes the fix loop every agent hits daily.

### Round 3 (7 -> 4; #6 takes the bye as top seed on criterion 1)

- R3-1: #7 beats #2. Both verification-family. Decider is the gate's
  consequence rule: #7 names the failure ("guessing a parameter name")
  AND the consequence ("breaks the build you cannot see") explicitly,
  while #2's consequence is only implied.
- R3-2: #23 beats #13. #23's exact-error plus exact-command behavior is
  more paste-ready, and its consequence is more concrete than #13's
  implied bloat cost.
- R3-3: #19 beats #25. #25 is a tight loop-closer, but #19 covers more
  skipped loops (every reply, what could not be verified, exact command)
  and names the production consequence (bad deploy ships).

### Semifinals

- SF-1: #6 beats #7, margin 1. Same failure family. Criterion 2 is near
  tied (#7's "read its real signature" is slightly more precise than
  #6's "check against real source"). Criterion 4 decides: "broken deploy
  at 2 a.m." is more memorable and more concrete than "breaks the build
  you cannot see".
- SF-2: #19 beats #23. #23 is precise, but #19 closes the
  verification-admission loop the brief explicitly names ("stating what
  could not be confirmed") and its consequence (bad deploy ships) is
  production-grade.

### Final: #6 beats #19, margin 1

Both close a loop the brief names. #6 wins on criterion 1: hallucinated
API is the brief's headline failure mode, the most iconic coding-agent
failure in production. On criterion 2, "the installed library's real
source" is the most concrete artifact check in the field. On criterion 4,
"broken deploy at 2 a.m." is the most concrete consequence of any
candidate. #19's behavior is about the reply rather than the code, and
reads a shade more like process advice than a fix (criterion 5).

## Winner

> Check every API call against the installed library's real source before you use it; an invented parameter ships a broken deploy at 2 a.m.

**137 characters.** Why it wins, criterion by criterion:

1. On subject: a system-prompt instruction for coding agents targeting
   hallucinated APIs, the first failure mode the brief names.
2. Paste-ready: "Check every API call against the installed library's
   real source before you use it" needs no editing to drop into a system
   prompt or CLAUDE.md.
3. Closes the loop: the agent would otherwise call the invented function
   and only discover it at deploy time; the line forces the check first.
4. Short and memorable: 137 chars, one concrete image (the 2 a.m. deploy)
   that sticks after one read.
5. Reads as a fix: a working engineer recognises the 2 a.m. broken deploy
   as the thing that actually happened to them, not as advice.

## Revision (post-first-run edit)

After the first verified run (winner #6, 137 chars, byte-identical), the
winner's first clause was tightened: "Check every API call against the
installed library's real source before you use it" names the check but
not the action. Semifinalist #7 had the sharper action ("read its real
signature"), so the final line takes #7's opening and keeps #6's winning
second clause:

> Before you call a function you did not write, read its real signature in the installed library's source; an invented parameter ships a broken deploy at 2 a.m.

**158 characters.** Final pair re-run (#6' vs #19): #6' still wins, margin
now 2 instead of 1, because criterion 2 is stronger (the exact action is
named: read the real signature, in the installed library's source) while
criteria 1, 3, 4 and 5 are unchanged. `main.py` was hardened in the same
edit: it now rejects a UTF-8 byte-order mark explicitly, so a stray BOM
can never slip into the output bytes.
