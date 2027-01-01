---
name: plain-case-study-writing
description: Use when writing, rewriting or checking product design case study copy (or any portfolio, about or project text) so it reads in plain, simple language written by a person, with every AI-writing pattern removed. Covers the structure hiring managers read for (problem, decisions with what was given up, outcome, reflection), a banned-pattern list, honesty rules, and a checker script. Use it for a final pass before any copy goes on the site.
---

# Plain case study writing

Write the way good product design case studies read: a designer explaining to another designer what the problem was, what they chose, what they gave up, and what happened. Short words. Short sentences. Real facts. Nothing that sounds like a pitch.

This skill works with `portfolio-content-human-voice` (structure and headings). This one is the writing pass: simple language, no AI patterns, no fake claims.

## The test for every sentence

Ask three things:
1. **Would I say this out loud to a design lead over coffee?** If not, rewrite it the way you'd say it.
2. **Is it a fact, a decision, or a result?** If it's none of these, cut it.
3. **Could someone ask "how do you know?" and get an answer?** If not, add the source, soften it to what you actually saw, or cut it.

## Simple language

- Aim for an average of about 15 words a sentence. Anything over 25 words gets split.
- One idea per sentence. Join two sentences only when the second explains the first.
- Use the plain word: "use" not "utilise", "help" not "facilitate", "start" not "commence", "about" not "approximately", "show" not "showcase", "buy" not "purchase".
- Use concrete nouns. "The sign-up form" beats "the onboarding experience". "Owners" beats "users" when you know who they are.
- Active voice, first person. "I cut it to three" not "It was reduced to three".
- "We" only for real team work, and say who did what at least once.
- Numbers as digits (25, ₹53,000, 92%). Give the time frame with every result.
- Sentence case for every heading.

## Banned words

Never use: leverage, utilise/utilize, seamless(ly), robust, elevate, empower, delve, unlock, harness, streamline, cutting-edge, innovative, game-changer, revolutionise, transformative, holistic, synergy, best-in-class, world-class, intuitive, engaging, delightful, frictionless, journey (unless it's a literal trip), experience (as a noun for a product), solution (for a design), crucial, pivotal, vital, key (as an adjective), comprehensive, meticulous(ly), tapestry, landscape, realm, foster, bolster, underscore, showcase, boasts, nestled, vibrant, myriad, plethora, embark, navigate (unless it's a map), ensure, enhance, optimise (unless it's a real measured optimisation), curated (unless someone literally curated), passionate, storyteller, problem solver, user-centric, pixel-perfect, end-to-end, deep dive, at the end of the day, in today's world.

## Banned patterns

These give copy away as generated even when every word is fine.

| Pattern | Example | Fix |
|---|---|---|
| Groups of three by reflex | "fast, simple and beautiful" | Use the real number of things. Two is fine. One is often better. |
| "X, not Y" / "It's not X, it's Y" | "Built for owners, not admins." | Once per page at most. Usually just say X. |
| "Not only X, but also Y" | | Two plain sentences. |
| Tail clauses that claim a benefit | "…, making it easier to find watches." / "…, ensuring trust." / "…, allowing owners to…" | End the sentence. If the benefit is real, give it its own sentence with evidence. |
| Em-dashes | "The answer — surprisingly — was no." | Full stop or comma. None is the target. |
| Colon headlines | "Onboarding: reimagined" | A plain sentence that says what changed. |
| Rhetorical questions | "So how do you build trust?" | Say how. |
| Signposting | "It's worth noting", "Notably", "Importantly", "Here's the thing", "The result?" | Delete it and start with the point. |
| Dramatic openers and closers | "Imagine a world where…", "In the end…", "Ultimately…", "This project taught me the importance of…" | Start with the fact. End with the last real point. |
| Intensifiers and hedges | "truly", "really", "incredibly", "very", "somewhat", "potentially", "arguably" | Cut. Commit, or say what you don't know. |
| Synonym cycling | owners / users / customers / clients for the same people | Pick one word and keep it. |
| Same shape everywhere | every section has "Why:" and "Trade-off:" labels; every paragraph is 3 sentences | Vary it. A one-line paragraph is fine. |
| Abstract nouns doing the work | "drove engagement", "built trust", "created impact" | Say what people did. "Members signed up for 3 events through the app." |
| Describing the picture | "The screen shows a list of clubs with…" | Say why it looks that way, or what to notice. |
| Emoji, decorative symbols, exclamation marks | | None in body copy. |

## Case study shape

Keep the reader's path short: a recruiter should get the story from the title, the facts box, the headings and the captions alone.

1. **Title that says what changed** or what you made, in plain words.
2. **One or two sentences:** what it is, who it's for, what you owned.
3. **Facts box:** role (what you did yourself), team (real roles), timeline (real months or years), outcome (one line, with its time frame). Delete a row rather than leave a placeholder.
4. **The problem.** One real person or moment beats a paragraph of context. Say how you know.
5. **What you found.** A few findings, each one used by a decision later. Cut findings nothing depends on.
6. **Decisions.** This is what hiring managers read for. For each: what you chose, what else you could have done, why, and what it cost. The best ones are reversals: "I tried X, it failed like this, so I changed to Y."
7. **Outcome.** Numbers first, with source and time frame. Credit whoever else drove them. If there's no number, say so plainly.
8. **What you'd do differently.** One to three real points. Not a lesson about collaboration.

Headings are claims, not topics. "The chat only says done once it's done" beats "Chat behaviour". If the heading could sit on anyone's portfolio, rewrite it.

About 800 to 1,200 words per case study. Cut process narration first, then features that weren't decisions.

## Honesty rules

- Never invent a number, quote, person, date or result. If a fact is missing, leave a visible `[ASK: …]` note for the author, never a guess.
- Research summaries (archetypes, personas) don't "say" things. People you interviewed do. Say how many people you spoke to.
- Don't claim a result you can't trace to your work. If marketing ran the ads, say so.
- If something paused, failed, was reversed or is unmeasured, say it in one calm sentence. It reads as confidence.
- Keep facts identical everywhere they appear: case study, homepage card, resume, page title.
- Say how AI was used when it was part of the work: what it did, what you checked, what you threw away.

## Process

1. Write the draft from the author's facts only. Mark every gap with `[ASK: …]`.
2. Run the checker: `python3 -I .claude/skills/plain-case-study-writing/check.py <file.md>`. Fix every flag or have a reason to keep it.
3. Read the headings, captions and facts box alone. Do they tell the story?
4. Read it aloud. Rewrite any sentence you stumble on.
5. List every `[ASK: …]` and every claim you softened for the author to confirm. Don't publish until they have.

## Before and after

> **Before:** Leveraging deep user research, I crafted a seamless onboarding journey that empowered small business owners to effortlessly bring their vision to life — ensuring every site felt uniquely theirs.
>
> **After:** The first version started building straight away and asked questions later. People felt the site was being made without them. I moved the questions before the build. It got slower, and people said the site felt like theirs.

> **Before:** Trust: The Foundation of Community. So how do you build trust in a high-value network?
>
> **After:** Owners add their car's registration and insurance, and a person checks every application before the app opens.
