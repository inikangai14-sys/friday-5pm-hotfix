# Candidate lines — Friday 5 PM Hotfix

All candidates are one line, 1–100 characters, no exclamation mark, no
ticket number, no motivational slogan. Judged against the bounty judge's
lexicographic criteria: (1) a real commit subject for a Friday 5 PM
production hotfix, (2) sharpness — what broke + fixed, fewest hard words,
(3) plausibility in a real log, (4) wit from the hour itself, (5)
restraint.

## V1 — checkout 500s, weekend uncancelled (75 chars)

> fix: checkout 500s on the 5pm Friday deploy — reverted, weekend uncancelled

Concrete break (checkout 500s), fix stated (reverted), Friday 5pm in
the line, and a closing callback: the weekend was about to be cancelled
and now is not. Good, but "weekend uncancelled" is a claim about the
weekend, not a consequence felt by anyone in the line — the twist lands
one step removed from the engineer. Kept as the first draft; superseded
by V2, whose twist lands on the author himself.

## V2 — FINAL: login loop, I cannot log off (77 chars)

> fix: production login loop at 5pm Friday — users can log in, I cannot log off

**Chosen.** Concrete break (production login loop), fix stated in four
words ("users can log in"), Friday 5pm explicit. Reversal: the fix works
for everyone except the fixer. Double meaning / closing callback: "I
cannot log off" — sign out, and knock off for the weekend; the login
that is fixed is the users', the log-off that fails is the engineer's.
The wit is the hour itself: 5pm Friday, hotfix shipped, engineer still
on call. Reads as a real commit subject with a wry tail, no filler.

## V3 — 4:59 / 5:01 (58 chars)

> fix: deploy at 4:59 broke checkout; hotfix shipped at 5:01

Sharpest on word count, and the two timestamps are a concrete physical
moment. But the second clause only reports a time — there is no
consequence or twist, no one in the line pays a price. It reads as a
status update, not a line that resonates. Rejected: numbers without a
consequence.

## V4 — reversal: the rollback was a Friday deploy too (71 chars)

> fix: Friday deploy 500'd checkout; the rollback was a Friday deploy too

A genuine reversal: the cure repeats the crime — the fix is itself a
Friday deploy. Strong callback. But "500'd" is cute rather than precise
(a 500 is a symptom, and the verb strains plausibility in a real log),
and the line explains its own joke by spelling out the parallel. V2's
reversal is tighter: it needs no explanation, the double meaning does
the work. Rejected.

## V5 — reverted before dinner (66 chars)

> fix: 5pm Friday deploy took payments down — reverted before dinner

Concrete break (payments down), fix stated, Friday 5pm in the line, and
"dinner" is a real Friday-evening stake. But "before dinner" is a
deadline, not a consequence — nothing in the line is lost or turned
around, and "took payments down" is vaguer than a named failure mode
(500s, login loop). Rejected: weaker object, weaker ending.

## V6 — weekend saved (80 chars)

> fix: prod 500s from the last deploy before the weekend — reverted, weekend saved

Plausible and sharp, but "weekend saved" is a slogan-shaped ending: it
announces the moral instead of letting a consequence land. It also says
"the last deploy before the weekend" where V1's "5pm Friday deploy" says
the same thing in fewer words. Rejected: the ending explains itself.

## V7 — REJECTED: single-image variant (63 chars)

> fix: Friday deploy set prod on fire; I brought the extinguisher

One image only (fire / extinguisher) with no consequence attached: the
fire is out, nobody pays, nothing turns. A reader gets the picture and
nothing else — no reversal, no callback, no price. Rejected per the
brief: a line that leans on a single image without a consequence.

## Universal claims — evaluated both sides

No candidate uses "No one", "Every" or "Always". V2's "users can log
in" is a bounded claim about the fix (the loop is gone), not a universal
one — and its counter-example is the point of the line: the one person
who cannot log off is the author. The claim and its exception sit in the
same sentence, which is the joke.
