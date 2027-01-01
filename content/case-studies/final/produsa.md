# A website builder that asks before it builds

Produsa builds a small business a website through a chat, on the web or on WhatsApp. I designed how it talks to owners and taught its agents to design.

- **Role:** Product designer. I designed the onboarding, the studio and how the chat behaves, and shipped those UI changes to production myself. I wrote the agents' skill files, handoffs and design guardrails, and set what our design judge and test set check.
- **Team:** One engineer led the build pipelines. I designed the WhatsApp flow and he connected it.
- **Timeline:** February to October 2026. Launched in August 2026.
- **Outcome:** More than 500 builds and 290 live sites in the first two months.
- **Live:** [produsa.app](https://produsa.app)

Key decisions:
- Asked owners a few questions before building, though it made the build start later.
- Made the chat confirm a change only once it's live on the page.
- Wrote rules for what the agents must never do, and moved one check from the AI judge to a fixed rule.

## Nobody wanted a website for its own sake

I ran a design agency for 18 months and kept hearing the same thing. People knew what their site should say, but every way to get one cost too much, took too long or needed code. I then spoke to about 40 people, from homemakers with side businesses to a corporate buyer.

- **No time, no budget.** Homemakers couldn't learn a tool or pay a freelancer, even for one page. A cafe owner with a paper brochure only wanted to be found.
- **Paying twice.** The corporate buyer paid for Framer, then for a designer to build on it.
- **AI builders got people lost.** They didn't know what to ask for. One said, "AI will take you on a ride if you go in the web-coding direction."
- **No templates.** A 3D designer paid about ₹2,500 for Claude to avoid one. We left custom creative work out of version one but kept his rule: nothing can look like a template.

A blank prompt box leads to bad sites. Produsa had to interview the owner, the way a designer interviews a client.

### Getting the brief from people who can't write one

## I moved the questions before the build and kept the slower version

The first version started building at once and asked questions later, inside the studio. It was faster, but people felt the site was being made without them.

Now owners answer a few questions first: who their customers are and the one thing a visitor should do. Then they add what they already have, like a logo or photos. Produsa shows its research on their field while they answer. People felt the site was theirs. The build starts later, and I kept it.

Owners with a brochure can do the same on WhatsApp. The bot asks the same questions and sends back a prototype link, then a studio link to edit and publish.

### Keeping owners' trust while the AI works

## The chat only says "done" once the change is live

Owners can't judge a design, so they trust whatever the chat says. In testing, it said "done" before the page had changed.

- It confirms a change only once it shows on the page.
- When it guesses a detail, it says so and asks before publishing.
- It repeats the request back, so a misunderstanding shows early.
- After a change, it suggests a next step.

## The progress bar follows the real build

A build takes about 15 minutes. In the alpha the bar stuck at 92%, and people assumed it had crashed. I rebuilt it to move only when the build does and to name the current step, like "designing the footer". Owners can minimise it or get a desktop notification when the site is ready.

## An Images button, because describing a photo didn't work

Editing is chat-only. That works for text, but owners couldn't tell the chat which photo they meant. With the Images button on, every picture on the site becomes clickable. Pick one, replace it from your files, Google Drive or a link, and save.

### Teaching the AI to design

## Designs improved once I told the agents what not to do

The agents follow my agency's order: research, niche, brand, prototype, website. Each has a skill file with its job, inputs, outputs and what good work looks like. Each hands the next a short brief of what it decided and why.

A big library of reference sites didn't improve the designs. Rules about what never to do did, with different standards for a bakery and a law firm. Some of them:

- Never invent people, reviews, scores or prices. Show sample content the owner can replace.
- Every phone or WhatsApp number the owner gives must appear and work. Never add one.
- No dark background with gold text unless the business is nightlife or luxury.
- No big centred heading over three cards and a testimonial row. Neighbouring sections must look different.

## I moved one check from the AI judge to a fixed rule

After each build, an AI judge scores desktop and phone screenshots for how distinct, consistent and well made the site is. The weakest sections get redone. Every agent change ran against 20 test businesses with known facts. I set what the judge and the tests check.

The judge kept getting one thing wrong: whether the main heading on a photo was readable. Its scores on the 20 businesses moved at random. Contrast has a measurable standard, WCAG, so I replaced that check with a rule and added a dark layer behind text on photos. The judge kept the calls that need judgement.

### After launch

## Previews lock after ten days

We gave Produsa to 55 to 60 test users from different trades. I watched sessions and ran a feedback board inside the product. Apart from the stuck progress bar, owners were sending customers the preview link instead of publishing. Previews now lock after ten days, and payment starts ten days after a site goes live.

## What happened

In the first two months, owners made more than 500 builds and 290 sites went live. It's too early to say how many will keep paying for hosting.

## What I'd take from it

I set out to remove steps. The version people liked had more of them. When a site carries your name, you want a say in how it's made.
