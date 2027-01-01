# A website builder that asks before it builds

Produsa builds a small business a website through a chat, on the web or on WhatsApp. I designed how it talks to owners, and I taught its agents how to design.

- **Role:** Product designer. I designed the onboarding, the studio and how the AI chat behaves, and I shipped those UI changes to production myself. I wrote the agents' skill files, their handoffs and the design guardrails, and I decided what our design judge and test set check.
- **Team:** One engineer led the build pipelines. I designed the WhatsApp flow and he connected it to the pipeline.
- **Timeline:** February to October 2026. Launched in August 2026.
- **Outcome:** More than 500 builds and 290 live sites in the first two months.

## Nobody wanted a website for its own sake

Before Produsa I ran a design agency for 18 months, and I kept having the same conversation. Someone needed a website and roughly knew what it should say. But every way of getting one was too expensive, too slow or meant learning to code.

I then spoke to about 40 people from very different kinds of work. They included a 3D designer, several homemakers with side businesses, a cafe and stall owner, people who wanted portfolios, and one corporate buyer.

- They wanted to be taken seriously and to be easy to find. The website was just how they'd get there.
- The homemakers had no time to learn a tool and no budget for a freelancer, even for one page. The cafe owner had a paper brochure and just wanted people to find him.
- The corporate buyer had paid twice, once for Framer and once for a designer to build on it.
- People who tried building with AI got lost because they didn't know what to ask for. One of them said, "AI will take you on a ride if you go in the web-coding direction."
- The 3D designer paid about ₹2,500 for a Claude subscription and learned new tools just to avoid a template. We left fully custom creative work out of version one because it slows everything down. But his rule applied to everyone: the result can't look like a template.

An empty prompt box leads to bad sites, because people don't know what to type. So Produsa had to ask questions, the way a designer interviews a client.

## I put the questions back before the build, and it got slower

You start by typing what you want. Produsa shows you what it's doing, like researching your field and looking at competitors. Then it asks a few questions only you can answer, such as who your customers are and the one thing a visitor should do. Then you add anything you already have, like a logo, photos or the pages you want. Only after that does it open the studio.

It didn't start this way. The first version started building straight away and asked the questions later, inside the studio. Fewer steps meant you saw a site sooner. People didn't like it. They felt the site was being made without them.

When I moved the questions back to before the build, people felt it was their own site. The build takes longer to start now, and I kept it that way.

Owners who already have a brochure can do all of this on WhatsApp. They send the brochure to the bot and answer the same questions. The bot sends back a prototype link, and then a studio link to edit and publish.

## The chat only says "done" once the change is live

Owners can't judge a design, so they believe whatever the chat tells them. I designed the chat around that.

- It only says a change is done once it shows up on the page. In testing, the first version said "done" before anything had changed.
- When it has to guess a detail the owner didn't give, it says so and asks before publishing.
- It repeats back what you asked for, so a misunderstanding shows up early.
- After a change it suggests a next step, for people who don't know what to ask for.

*[Screenshot] The owner types "publish it". The chat stops to flag the pricing, hours and WhatsApp number it filled in, and asks before shipping.*

## A stuck progress bar looked like a crash

A build takes about 15 minutes, which is a long time to watch a screen. In our alpha the progress bar got stuck at 92%, and people assumed the build had crashed.

I rebuilt it so it only moves when the build does, and it names the step it's on, like "designing the footer". You can also minimise it, or turn on desktop notifications and come back when your site is ready.

## Describing a photo to the chat didn't work, so I added an Images button

In the studio, the chat is on the left and your site is in the middle. I kept it close to other chat-to-build tools on purpose, so nobody has to learn a new layout to make a website.

All editing happened through the chat, for text and for images. That worked well for text. It didn't work for images. Most people wanted to swap our photos for their own, and they struggled to tell the chat which picture they meant.

So I added an Images button. Turn it on and every picture on the site becomes clickable. You click one, replace it from your files, Google Drive or a link, and save.

## Designs got better when I told the agents what not to do

My agency worked in a fixed order: research, niche, brand, prototype, website. Produsa's agents follow the same order, one agent per step. I could only write them because I had worked this way for 18 months.

- **Skill files.** Each agent has a written guide to its job, what it receives, what it passes on and what good work looks like.
- **Handoffs.** Each agent gives the next one a short brief of what it decided and why, so the next one doesn't have to guess.

We first gave the agents a big library of reference sites, and the designs didn't improve. They improved once I wrote down what each agent must never do and why, with different standards for, say, a bakery and a law firm. Some of the rules:

- Never invent people, reviews, scores or prices. If something is missing, show sample content the owner can replace.
- Every phone number or WhatsApp number the owner gives has to appear on the site and work. Never add one they didn't give.
- No dark background with gold text unless the business really is nightlife or luxury. Most AI-made sites end up with this look.
- No big centred heading followed by three cards and a row of testimonials. Each section has to look different from the one next to it.

## I took one check away from the AI judge

After every build, the system takes screenshots on desktop and phone, and an AI scores how distinct, consistent and well made the site looks. The weakest sections go back to be redone. We also kept a fixed set of 20 test businesses, each with true facts. Whenever we changed the agents, we ran all 20 and checked whether the design got better and whether anything got made up. I decided what the judge scores and what the tests check.

One thing the judge checked was whether the heading on the main photo was readable. It got this wrong a lot. It passed white text on a light photo and failed text that was fine. Across the 20 test businesses, readability scores moved around for no reason, which made the whole test set less useful.

Readability has a standard, WCAG contrast, and it can be measured exactly. So I took that check away from the AI and replaced it with a rule that measures the real contrast. We also added a dark layer behind text on photos, so headings stay readable on any photo. The AI judge kept the calls that need judgement, like whether a site looks distinct and consistent.

## What the alpha changed

We gave Produsa to 55 to 60 test users from different trades. I watched sessions, and there was a feedback board inside the product. Two problems came up most. One was the stuck progress bar.

The other was that owners sent their customers the preview link instead of publishing. Now previews lock after ten days, and payment starts ten days after a site goes live.

## What happened

In the first two months, owners made more than 500 builds and 290 sites went live. It's too early to say how many will keep paying for hosting.

## What I'd take from it

I started out trying to remove steps, and the version people liked had more of them. My guess is that when a site has your name on it, you want a say in how it gets made.
