# 3. How It Works

Everything we build stands on **three simple rules.** You need all three. If you
skip one, the whole thing leaks.

## Rule 1 — The rules must be real walls, not sticky notes

You can tell a worker "don't touch the cash drawer." That's a **sticky note.**
They can ignore it.

Or you can **lock the drawer.** Now they *can't* touch it, even if they want to.
That's a **real wall.**

We build real walls. An AI worker can't do a job that isn't theirs — not because
we asked nicely, but because the system won't let it. If it tries, the request
gets politely handed to whoever *is* in charge of that.

> **Rule 1:** What an AI is allowed to do is built into the walls, not written on
> a sticky note.

## Rule 2 — "Done" means it really happened

A worker saying *"I sent it!"* is not proof. The proof is that **the letter is
actually in the mailbox.**

In our system, a job is not "done" when the AI *says* it's done. It's done only
when the system can **find the real result** — the email that truly sent, the
sale that truly closed, the file that truly saved.

> **Rule 2:** "Done" is not a word the AI says. It's a real result the system can
> find and point to.

## Rule 3 — Nothing gets quietly skipped

Rules 1 and 2 check the work that *happened.* But what about work that was
supposed to happen and just... didn't? Silence is the sneakiest failure.

So every AI worker has a **to-do list with a clock** — every job, when it's due,
and what it should produce. Each night, the system checks the list against
reality:

- Did this job get done? ✅
- Was it skipped for a good, written-down reason? ✅ (that's fine)
- Or did it just quietly vanish? 🚨 (that's caught and reported)

> **Rule 3:** Every job is on a list. If one is missed, you know exactly which
> one, and why. No quiet gaps.

## How one task flows through the system

Here's what happens when an AI worker does a single job, start to finish:

```mermaid
flowchart TB
    S["A job is due\n(the clock says so, or something happened)"]
    S --> A["The right AI worker wakes up"]
    A --> G1["Gate 1: Is this your job?\n(if not, it becomes a request)"]
    G1 --> G2["Gate 2: Quality check\n(is this safe and good to send?)"]
    G2 --> D["The real action happens\n(the email actually sends)"]
    D --> V["Proof is saved\n('done' = a real result exists)"]
    V --> P["The AI made a guess about the result...\n...later we check if the guess was right"]
    P --> L[("Everything is written in\nthe honest logbook")]
```

Every single step gets written into a **logbook that can't be erased.** That
logbook is the honest record of everything the AI team ever did.

## The report card that keeps AI honest

Here's a clever part. Whenever an AI makes a decision, it also has to make a
**guess about what will happen** — like *"this will get us 10 new sign-ups."*

Later, the system checks: **did it actually get 10?**

Over time, this builds a **report card.** You can see how often each AI worker's
guesses come true. An AI that's usually right earns trust. An AI that's usually
wrong doesn't. The AI literally keeps score on itself — and can't cheat, because
the score is checked against reality.

## Trust is earned, like a driver's license

A brand-new driver doesn't get the keys to a race car. They get a learner's
permit, then a real license, then maybe someday the fast car — step by step, as
they prove they're safe.

Our AI workers are the same:

- A new AI worker starts on a **short leash** — a human checks its work.
- As it builds a good report card, it earns more freedom to work on its own.
- **One serious slip-up** and it goes right back on the leash.
- Some things — the really risky stuff — **always** need a human's yes. Forever.
  No amount of good behavior unlocks those.

## And a human is always the boss

Above all of it sits a person. The human can **approve, redirect, object, or hit
a big STOP button** on anything, any time. When a human sets a rule, the AI is
**locked out** of changing it — permanently.

The human **steers** the ship. The human is never stuck being a bottleneck for
every little thing — but they always hold the wheel.

Next: [The Idea Behind It →](04-the-idea-behind-it.md)
