# An app where every member is verified

Supaca is an app where verified supercar owners in India join clubs and sign up for drives with the car they're bringing. I designed its structure and interface between 2023 and the end of 2024, and worked with the developers when it was finally built and launched in 2026.

- **Role:** Lead UI/UX designer. I designed the information architecture and the interface, which covered what goes where, the sign-up for each kind of user, the club dashboard and the event pages, and I made the call to cut five kinds of user to three.
- **Team:** One person on outreach and onboarding, me, a graphic designer and two developers.
- **Timeline:** Designed from 2023 to the end of 2024. The project paused, then was built and launched in 2026, when I worked with the developers.
- **Constraints:** The design waited more than a year for two developers to build it, and only people who own a supercar or run a club could join, so the pool was small.
- **Outcome:** By December 2026, about 25 of the 80+ owners invited were active, and 3 to 4 real events ran through the app.
- **Live:** [supaca.club](https://supaca.club)

Key decisions:
- Cut five kinds of user to three, trading growth for an app of owners only.
- Checked every owner's car papers by hand before letting them in.
- Let clubs form by choice instead of grouping owners automatically.

## Clubs ran on WhatsApp groups and trust

Supercar owners in India already had clubs, but nothing had been built for them, so each club ran on scattered WhatsApp groups and drives were organised through forwarded messages. Nobody could check who owned which car, which meant expensive cars changed hands on trust alone. Many of those cars sat parked for weeks.

## We spoke to 30 to 40 owners

I was creative director and visual lead at Boit Club, a supercar club, so I spent much of my time with owners and organisers, and our members were open with us about what annoyed them. The graphic designer and I spoke to 30 to 40 owners [TODO: exact count and method], and I mapped the four ways existing clubs decide who gets in: open, private, referral-only and women-only.

We turned the conversations into five archetypes and checked each screen against them. They ranged from Xavier, a collector who wants the rarest cars without hassle, to Nico, who wants a strong badge at a fair price and fears buying a damaged car. Bharath flips cars and wants to sell quietly because everyone knows his collection, and Sameer is a CEO who can finally afford a supercar but is new to the scene. I sketched the main flows on paper and tested grey wireframes with owners before any visual design [TODO: what the wireframe tests changed].

What owners told us:

- **Status among peers.** All five archetypes wanted to stand out among other owners, and for four of them other people's opinions shaped what they did. [TODO: one owner quote on this]
- **Trust.** Bharath avoided dealers and agents, and both he and Sameer named trust as what decides a purchase.
- **Privacy.** Sellers like Bharath wanted to sell without the scene finding out, and owners wanted to meet other owners rather than an audience.
- **Drives.** Events were where Bharath networked and where Sameer hoped to learn the lifestyle. Members also asked for a way to keep the group together on the road.
- **Clubs already exist.** They had members and rules, and the app had to bring them in.

## I cut five kinds of user down to three

The first plan had five ways in, for explorers, enthusiasts, owners, club owners and partners, each with its own price. With explorers and enthusiasts in, a social wall would have filled with spotters and fans, which owners told us they didn't want. I kept owner, club owner and vendor, and only the first two can join today [TODO: how the marketplace will work for vendors]. Growth is slower because most Indians who love supercars will never own one. In return, everyone a member meets owns a car or runs a club, which is why an owner would join.

## Each kind of user gets a different sign-up

Sign-up asks which kind of user someone is and changes the form to match, so an owner never sees a GST field.

- **Owners** add their car and upload its registration certificate (RC) and insurance, and the app stays locked until a person has checked them [TODO: who checks, and how long it takes]. The upload screen says the RC is private and used only to verify ownership.
- **Club owners** add their club with proof that it's real, such as a GST number or the club's Instagram. A car is optional, because plenty of clubs we looked at are run by people who don't own a supercar.
- **Vendors** fill in their business details and never see a question about a car.

## Club owners run their club from their own profile

Many club owners also own a supercar, and two accounts would have split their time, so I put the club dashboard inside their own profile. A "You run a club" card opens it, and from there they manage members, events, settings and offers. They can start a club or claim an existing one, which our admins approve, and different clubs get different features [TODO: what decides which features a club gets]. Their owner badge shows under the club's badge, so members can see that the organiser owns a car too.

## Home opens on the next drive

Drives were what the owners we spoke to came back for, so Home opens on a member's next drive and then on their clubs. Of the five tabs, You holds the garage, bookings and club dashboard, because those are about the member and nobody browses them.

## The event page asks which car a member is bringing

When members RSVP they pick the car they're bringing, and the "Who's coming" list shows each person with a verified badge and a colour tag for their car's brand. Every archetype cared about standing out among peers, and this list is where owners see each other before a drive. For someone new like Sameer it's also the easiest way in. A club can make an event open to everyone or to members only. Members had asked for a way to stay together on the road, so during a drive everyone who RSVP'd shows on a live map with their speed [TODO: who can see the live map, and whether it shipped in 2026].

## Nobody gets put in a club they didn't pick

Putting every Porsche owner in a city into one Porsche club would have filled the app on day one. I decided against it because the clubs I'd seen through Boit formed around an area and around who knows whom, so members join by choice or with the club owner's approval. Where verified and unverified people meet, names stay hidden until someone chooses to share theirs, and sellers can stay anonymous, as the flippers we spoke to wanted.

## No fake members

Early on I flagged that an empty app looks dead, and that the risk was higher for one that turns most supercar fans away. We still agreed never to fake a member, an attendee or a listing, because one invented profile would undercut the point of checking every car by hand.

## What happened

When the developers built the app in 2026 I worked with them through the build [TODO: what changed between the 2024 design and the 2026 build]. On the club side, we invited more than 10 clubs, and more than 10 have registered on their own [TODO: how many we never invited], which is what letting clubs start or claim themselves was for.

The RSVP flow carried [TODO: exact number] events, with [TODO: number] sign-ups. On verification, [TODO: number] owners uploaded papers and [TODO: number] were approved, with a usual wait of [TODO: time]. The first 100 verified owners get their first year free [TODO: price after the free year].

## What I'd do differently

Checking every car by hand keeps the app honest but slows who gets in, and about 25 of the 80+ owners we invited are active [TODO: definition of active]. Before changing the check I'd find out whether the rest stalled while waiting for verification or lost interest after getting in, since each needs a different fix.

I'd also keep a tally of how many owners said each thing. The archetypes were easy to design against, but when I explain a decision now I can point to Bharath and can't point to a count.

The empty states need more work. We ruled out faking activity, so a new club with two members and no drives has to look like it's starting, and with about 25 active owners across more than 10 clubs, I expect that is the screen many members see.
