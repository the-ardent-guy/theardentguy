# A website builder that asks before it builds

Produsa builds a small business a website through a chat, on the web or on WhatsApp. I designed how it talks to owners and taught its agents to design.

- **Role:** Product designer. I designed the onboarding, the studio and how the chat behaves, and shipped those UI changes to production myself. I wrote the agents' skill files, handoffs and design guardrails, and set what our design judge and test set check.
- **Team:** Two of us. One engineer led the build pipelines. I designed the WhatsApp flow and he connected it.
- **Timeline:** February to October 2026. Launched in August 2026.
- **Constraints:** About six months from the first design to launch, with two people doing all of it. On WhatsApp the bot can't show or edit a site inside the chat, so every step that needs a screen has to hand over a link. [TODO: any other WhatsApp limits you designed around, such as message templates or the 24-hour reply window]
- **Outcome:** More than 500 builds and 290 live sites in the first two months.
- **Live:** [produsa.app](https://produsa.app)

Key decisions:
- Asked owners a few questions before building, though it made the build start later.
- Made the chat confirm a change only once it's live on the page.
- Wrote rules for what the agents must never do, and moved one check from the AI judge to a fixed rule.

## Nobody wanted a website for its own sake

I ran a design agency for 18 months before Produsa. Most people who came to us already knew what their site should say, but a freelancer cost more than they could spend and the tools they tried expected them to write code. To test whether that held beyond my own clients, I spoke to about 40 people, from homemakers with side businesses to a cafe owner and a corporate buyer.

- **No time, no budget.** The homemakers had no time to learn a tool and no money for a freelancer, even for a single page. The cafe owner had a paper brochure and only wanted people nearby to find him.
- **Paying twice.** The corporate buyer had paid for Framer and then paid again for a designer to build on it.
- **Lost in AI builders.** People who had tried building with AI didn't know what to ask for, and one of them told me, "AI will take you on a ride if you go in the web-coding direction."
- **No templates.** A 3D designer paid about ₹2,500 for a Claude subscription and learned new tools because he refused to use a template. We left fully custom creative work out of version one, because it slows every build down, but his rule became a rule for everyone: nothing Produsa makes can look like a template.

That quote about AI taking you on a ride, and the people who had given up on other builders, convinced me that an empty prompt box would produce weak sites, because owners would type one vague line and get a generic page back. I decided Produsa had to interview the owner the way a designer interviews a client.

### Getting the brief from people who can't write one

## I moved the questions before the build and kept the slower version

The first version started building the moment someone typed a prompt and asked its questions later, inside the studio, which meant people saw a site sooner. In my sessions, though, owners treated that first site as something made without them, and they spent their first edits correcting basics that a single question would have settled. [TODO: one thing an owner said, or a count of sessions where this happened]

Now owners answer a few questions before anything is built, such as who their customers are and the one thing a visitor should do, and then add whatever they already have, like a logo or their own photos. While they answer, Produsa shows the research it is doing on their field and their competitors. The build starts later than before, and I kept it that way because owners were more willing to stay with a site they had helped shape. [TODO: share of owners who finish the questions]

Owners who already have a brochure can do all of this on WhatsApp by sending the brochure to the bot and answering the same questions there. The bot replies with a prototype link and then a studio link, since editing and publishing need a screen that WhatsApp doesn't give us.

### What the alpha showed, and what I changed before launch

## We put Produsa in front of 55 to 60 owners before launch

Before the August launch we gave Produsa to 55 to 60 test users from different trades [TODO: two or three example trades]. I watched their sessions and ran a feedback board inside the product, and the fixes in the rest of this part came out of what they did and posted there.

Two problems came up more than any others. The progress bar stuck at 92% on long builds, and owners were sending their customers the preview link instead of publishing, which left their real site unpublished and unpaid for. Previews now lock after ten days, and payment starts ten days after a site goes live. [TODO: publish rate before and after the preview lock]

## The chat only says "done" once the change is live

My read from the alpha sessions was that most owners didn't feel able to judge a layout themselves, so they took the chat's word for whether a change had worked. In testing, the first version said "done" before the page had changed. I redesigned the chat's behaviour around four habits.

- It confirms a change only after the change shows on the page.
- When it has to fill in a detail the owner never gave, such as opening hours or a price, it says so and asks before publishing.
- It repeats the request back first, so a misunderstanding shows up before any work is done.
- For people who don't know what to ask for next, it suggests a next step after each change.

## The progress bar follows the real build

A build takes about 15 minutes, which is a long time to watch a screen, and when the bar stuck at 92% people assumed the build had crashed and left. I rebuilt it so it moves only when the build does and names the step it's on, such as "designing the footer". Owners can also minimise it or turn on a desktop notification and come back when the site is ready.

## An Images button for the edit chat couldn't handle

All editing used to happen through the chat, for text and images alike. That worked for text, but in the alpha owners mostly wanted to swap our photos for their own, and they struggled to tell the chat which picture they meant. I added an Images button: with it on, every picture on the site becomes clickable, and the owner picks one, replaces it from their files, Google Drive or a link, and saves.

### Teaching the AI to design

## Designs improved once I told the agents what not to do

My agency always worked in the same order, from research to niche to brand to prototype to website, and Produsa's agents follow that order with one agent per step. Each agent has a skill file describing its job, its inputs, what it passes on and what good work looks like, and each one hands the next a short brief of what it decided and why, so nothing downstream has to guess.

We first gave the agents a large library of reference sites, and the designs didn't get better. They improved once I wrote down what each agent must never do and why, with different standards for, say, a bakery and a law firm. Some of the rules:

- **Facts.** Never invent people, reviews, scores or prices; when something is missing, show sample content the owner can replace.
- **Numbers.** Every phone or WhatsApp number the owner gives must appear and work. Never add a number the owner didn't give.
- **Dark and gold.** Most AI-made sites end up with a dark background and gold text, so it's banned unless the business is nightlife or luxury.
- **Layout.** The big centred heading over three cards and a testimonial row is out, and neighbouring sections must look different from each other.

## I moved one check from the AI judge to a fixed rule

After each build, an AI judge scores screenshots on desktop and phone for how distinct, consistent and well made the site looks, and the weakest sections go back to be redone. We also kept 20 test businesses with known facts, and every time we changed the agents we ran all 20 to check whether the designs got better and whether anything had been made up. I decided what the judge scores and what the tests check.

The judge kept getting one thing wrong, which was whether the main heading on a photo could be read. It passed white text on a light photo and failed text that was fine, and across the 20 businesses its readability scores moved for no reason, which made the whole test set harder to trust. Contrast has a measurable standard in WCAG, so I took that check away from the judge and replaced it with a rule that measures real contrast, and we added a dark layer behind text on photos. The judge kept the calls that need judgement, like whether a site looks distinct. [TODO: readability failures on the 20 businesses before and after the rule]

## What happened

290 of the more than 500 builds went live in the first two months [TODO: exact build count, so the publish rate is a real figure]. [TODO: one result tied to a decision, for example publish rate before and after the preview lock, question completion, or judge scores on the 20 businesses before and after the guardrails] It's too early to say how many owners will keep paying for hosting.

## What I'd take from it

I set out to remove steps, but owners preferred the version that asked questions before building. My guess is that they wanted a say because the site would carry their name.

The agents still make mistakes I haven't written a rule for yet, and the one I see most is [TODO: the failure you still see most, for example a detail invented despite the rules, or sections that look alike].

If I rebuilt the judge, I'd go through its other scores and hand every one that can be measured to a rule, because readability only became reliable once a rule measured it.
