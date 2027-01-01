# A website builder that asks before it builds

Produsa lets small businesses and service providers get their own website by chatting, on the web or on WhatsApp, without hiring anyone or learning a tool. I designed the product and shipped most of its interface to production myself, working with coding agents.

- **Role:** Product designer, leading UI/UX and product design. I designed the onboarding, the studio, the chat's behaviour and the WhatsApp conversation, and shipped those changes to production. I wrote the agents' skill files and design rules, and set what our design judge and test set check.
- **Team:** Five people: the founder, me, a graphic designer, an AI engineer and a full-stack developer.
- **Timeline:** Built from February 2026 and launched gradually in October and November 2026.
- **Constraints:** A build takes about 15 minutes, and every edit in the studio costs the owner tokens. On WhatsApp we could only send messages, so progress had to be told in words and editing had to move to the studio.
- **Outcome:** 455 owners have made 620 builds, and 295 of them have published their site, close to two in three.
- **Live:** [produsa.app](https://produsa.app)

Key decisions:
- Asked owners four or five questions before building, though it made the build start later.
- Made progress and the chat report only what had happened on the page.
- Wrote rules for what the agents must never do, and moved one check from the AI judge to a fixed rule.

## Small businesses needed a website without hiring anyone

I ran a design agency for 18 months before Produsa, and most people who came to us already knew what their site should say, but a freelancer cost more than they could spend and the tools they tried expected them to write code. I then spoke to about 40 people, from homemakers with side businesses to a cafe owner and a corporate buyer.

- **No time, no budget.** The homemakers had no time to learn a tool and no money for a freelancer, even for a single page.
- **Lost in AI builders.** People who had tried AI builders didn't know what to ask for. One told me, "AI will take you on a ride if you go in the web-coding direction."
- **No templates.** A 3D designer paid about ₹2,500 for a Claude subscription because he refused to use a template. We left fully custom creative work out of version one, because it slows every build down, but his rule became a rule for everyone: nothing Produsa makes can look like a template.

The pattern I took from these conversations was that owners knew their business well but couldn't describe a website, so an empty prompt box would get one vague line and return a generic page. Produsa had to interview the owner the way a designer interviews a client, and then build from the answers.

## I designed with coding agents and shipped to production

For each screen I drew a low-fidelity wireframe, had coding agents build the first visual design from it, and then reworked that design in code until it was right. The early studio carried the marks of what AI tools usually produce, in the layout and in the copy. Much of my work was taking those out and tightening what stayed, inside a visual language I set up so new screens matched the old ones. Most of the interface changes in this case study I made, tested and pushed to production myself.

### What we changed after the alpha

## We tested the first version with 40 to 45 owners

On the first working version, a teammate and I ran an alpha with 40 to 45 owners: cafe owners, home bakers, other small businesses and a few companies that needed a one- or two-page site. We watched their sessions and read their posts on a feedback board inside the product, and two changes came straight out of it.

## I moved the questions before the build and kept the slower version

The first version started building the moment an owner typed a prompt and asked its questions later in the studio, so owners spent edit after edit, and tokens with each one, fixing details the build had guessed. I moved the questions in front of the build because every answer the pipeline has up front makes the first draft more personal, and every edit it saves the owner is tokens they keep.

The questions came from the discovery sessions I used to run with agency clients. We cut them from seven or eight to four or five, keeping only those that steer what the site says and lists or how it looks and feels. Nearly everyone who starts the questions finishes them. The build now starts later, a cost I kept for the results described at the end.

## The same interview runs on WhatsApp

Owners with a brochure can start on WhatsApp instead. I designed which questions the bot asks and how each one reads in a chat, and we ran it through AiSensy. While the site builds, the bot sends updates such as "researching your niche", then a prototype link and a studio link for editing, since a chat can't show a site being edited. The studio opens with an account already made from the owner's WhatsApp number and the build waiting in it, so nobody has to sign up halfway through.

## The progress bar moves in four real stages

The old bar was paced to look busy: it climbed at a set speed to 92% and then sat there while the rest of the work finished, so alpha owners watched it freeze and assumed the build had crashed. I replaced it with four stages, each tied to a real step of the build, so it moves only when a stage is done and names the stage it's on. If a build fails, the card says so and suggests what to try next, and no credits are taken.

### What we changed after launch

## The chat only says "done" once the change is live

Once real owners were using Produsa, we found the chat saying a change was done before the page had changed. My read was that most owners can't check a layout change themselves, so they take the chat's word for it. I reworked how the chat handles a change from start to finish.

- Before it starts, it repeats the request back, so a misunderstanding shows up early.
- While the change runs, it shows its own progress bar and a notify button, so the owner can leave the screen.
- It says "done" only once the change shows on the page.
- If the change fails, it says what went wrong and what the owner can do next.
- When it fills in a detail the owner never gave, such as opening hours or a price, it flags it and asks before publishing.

## An Images button for photos the chat couldn't pin down

Owners could always change images through the chat. After launch we found 7 or 8 builds where an owner got stuck doing this, mostly because they couldn't tell the chat which section they meant, and many of them already had their own photos ready. I added an Images button: with it on, every picture in the studio becomes clickable, and the owner picks one and replaces it from their computer or Drive.

## Previews lock after ten days

Some owners were sending customers the preview link instead of publishing, which left their real site unpublished and unpaid for. We made previews lock after ten days, with payment starting ten days after a site goes live.

### Teaching the AI to design

## Designs improved once I told the agents what not to do

The first pipeline had 10 to 12 agents and builds took too long. We merged their skills into four or five agents, one for each step of the order my agency worked in: research, niche, brand, prototype and website. A single agent couldn't hold every step's instructions and checks. I wrote each agent's skill file and the short brief it hands the next one, saying what it decided and why.

We still keep a large library of reference sites and templates for the agents. The designs only started to improve, though, once I wrote down what each agent must never do, with different standards for a bakery and a law firm. Several rules target the same AI habits I had removed from the studio.

- **Facts.** Never invent people, reviews, scores or prices; show sample content the owner can replace.
- **Numbers.** Every phone or WhatsApp number the owner gives must appear and work. Never add a number the owner didn't give.
- **Dark and gold.** Most AI-made sites end up with a dark background and gold text, so it's banned unless the business is nightlife or luxury.
- **Layout.** The big centred heading over three cards and a testimonial row is out, and neighbouring sections must look different from each other.

## I moved one check from the AI judge to a fixed rule

After each build, an AI judge scores desktop and phone screenshots for how distinct and well made the site looks, and sends the weakest sections back. Every agent change also ran against 20 test businesses with known facts, checked for design quality and for anything made up.

The judge kept getting one thing wrong, which was whether the main heading on a photo could be read. It passed white text on a light photo and failed text that was fine, and across the 20 businesses its readability scores moved for no reason, which made the whole test set harder to trust. Contrast has a measurable standard in WCAG, so I took that check away from the judge and replaced it with a rule that measures real contrast, with a dark layer behind text on photos.

## What happened

Both results I can tie to a decision come from our analytics board. Owners who answered the questions before the build asked the chat for fewer changes afterwards and reached a finished site faster than owners who had built from a single line. The preview lock lowered the share of owners who published, but the ones who did started paying the monthly fee to keep their site up, and it's too early to say how many will keep paying.

## What I'd take from it

I set out to remove steps, but owners preferred the version that asked questions before building. My guess is that they wanted a say because the site would carry their name.

Language is still a gap. A few owners prompted the WhatsApp bot in Hindi and got a working site, but once they reached the studio everything around the chat was in English. Until the studio speaks their language too, I wouldn't call Produsa a local-language product.

If I rebuilt the judge, I'd go through its other scores and hand every one that can be measured to a rule, because readability only became reliable once a rule measured it.
