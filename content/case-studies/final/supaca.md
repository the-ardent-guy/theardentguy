# An app where every member is verified

Supaca is an app where verified supercar owners in India join clubs, sign up for drives with the car they're bringing, and trade parts and cars among themselves. I designed its structure and interface between 2023 and the end of 2024, and worked with the developers when it was finally built and launched in 2026.

- **Role:** Lead UI/UX designer. I designed the information architecture and the interface, which covered what goes where, the sign-up for each kind of user, the club dashboard and the event pages, and I made the call to cut five kinds of user to three.
- **Team:** One person on outreach and onboarding, me, a graphic designer and two developers.
- **Timeline:** Designed from 2023 to the end of 2024. The project paused, then was built and launched in 2026, when I worked with the developers.
- **Constraints:** The design waited more than a year for two developers to build it, and only people who own a supercar or run a club could join, so the pool was small.
- **Outcome:** By December 2026, about 80 owners had been verified and more than 10 clubs had joined. Three drives ran through the app, with about 30 RSVPs.
- **Live:** [supaca.club](https://supaca.club)

Key decisions:
- Cut five kinds of user to three, trading growth for an app of owners only.
- Checked every owner's car papers by hand before letting them in.
- Let clubs form by choice instead of grouping owners automatically.

## Clubs ran on WhatsApp groups and trust

Supercar owners in India already had clubs, but nothing had been built for them, so each club ran on scattered WhatsApp groups and drives were organised through forwarded messages. Nobody could check who owned which car, which meant expensive cars changed hands on trust alone. Many of those cars sat parked for weeks.

## We spoke to 30 owners

I was creative director and visual lead at Boit Club, a supercar club, and owners often dropped by our office, so we already knew many of them and heard what annoyed them. For Supaca the graphic designer and I wrote a questionnaire and ran short, informal interviews with 30 owners, booked around their time. I also mapped the four ways existing clubs decide who gets in: open, private, referral-only and women-only.

We turned the conversations into five archetypes and checked each screen against them. They ranged from Xavier, a collector who wants the rarest cars without hassle, to Nico, who wants a strong badge at a fair price and fears buying a damaged car. Bharath flips cars and wants to sell quietly because everyone knows his collection, and Sameer is a CEO who can finally afford a supercar but is new to the scene. I sketched the main flows on paper and drew grey wireframes before any visual design.

What owners told us:

- **Status among peers.** Owners described a kind of class system, where the car you own decides where you stand, and all five archetypes wanted to stand out within it. They were careful about it too, wanting other owners to know them while staying private outside the scene.
- **Trust.** Bharath avoided dealers and agents, and both he and Sameer named trust as what decides a purchase.
- **Privacy.** Sellers like Bharath wanted to sell without the scene finding out, and owners wanted to meet other owners rather than an audience.
- **Drives.** Events were where Bharath networked and where Sameer hoped to learn the lifestyle. Members also asked for a way to keep the group together on the road.
- **Clubs already exist.** They had members and rules, and the app had to bring them in.

## I cut five kinds of user down to three

The first plan had five ways in, for explorers, enthusiasts, owners, club owners and partners, each with its own price. Explorers and enthusiasts would have scrolled through past drives and their photos without taking part. Owners had told us they wanted a space of their own, and a feed watched by fans would have cost them the privacy they cared about, so I cut both. I kept owner, club owner and vendor. Growth is slower because most Indians who love supercars will never own one. In return, everyone a member meets owns a car or runs a club, which is why an owner would join.

Vendors aren't built yet, so the marketplace went live for owners alone. They use it to list parts, spare stock and their own cars, which suits sellers like Bharath, who want to sell without the wider scene watching.

## Each kind of user gets a different sign-up

Sign-up asks whether someone owns a car or runs a club and changes the form to match, so an owner never sees a GST field.

- **Owners** add their car and upload its registration certificate (RC) and insurance, and the app stays locked until an admin has checked them, which usually takes a day. The upload screen says the RC is private and used only to verify ownership.
- **Club owners** add their club with proof that it's real, such as a GST number or the club's Instagram. A car is optional, because plenty of clubs we looked at are run by people who don't own a supercar.
- **Invites** come only from owners, so most new members arrive already vouched for by someone in the app before their papers are checked.

## Club owners run their club from their own profile

Many club owners also own a supercar, and two accounts would have split their time, so I put the club dashboard inside their own profile. A "You run a club" card opens it, and from there they manage members, events, settings and offers. They can start a club or claim an existing one, which our admins approve. Their owner badge shows under the club's badge, so members can see that the organiser owns a car too.

## Home opens on the next drive

Drives were what the owners we spoke to came back for, so Home opens on a member's next drive and then on their clubs. Of the five tabs, You holds the garage, bookings and club dashboard, because those are about the member and nobody browses them.

## The event page asks which car a member is bringing

When members RSVP they pick the car they're bringing, and the "Who's coming" list shows each person with a verified badge and a colour tag for their car's brand. Every archetype cared about standing out among peers, and this list is where owners see each other before a drive. For someone new like Sameer it's also the easiest way in. A club can make an event open to everyone or to members only. Members had asked for a way to stay together on the road, and in the 2026 build our engineers added a live map for it: when the club owner running a drive switches it on, up to about 15 owners on that drive see each other and their speed.

## Nobody gets put in a club they didn't pick

Putting every Porsche owner in a city into one Porsche club would have filled the app on day one. I decided against it because the clubs I'd seen through Boit formed around an area and around who knows whom, so members join by choice or with the club owner's approval. Where verified and unverified people meet, names stay hidden until someone chooses to share theirs, and sellers can stay anonymous, as the flippers we spoke to wanted.

## No fake members

Early on I flagged that an empty app looks dead, and that the risk was higher for one that turns most supercar fans away. We still agreed never to fake a member, an attendee or a listing, because one invented profile would undercut the point of checking every car by hand.

## What happened

About 80 owners have been verified, and three drives have run through the app with about 30 RSVPs between them. Nearly every owner who signed up uploaded their papers, and because only owners can invite, most arrived through someone already inside.

We contacted seven or eight clubs ourselves, and those clubs invited two more, which is what letting clubs start or claim their own page was for. The 2026 build followed the structure and interface from 2024, and I worked with the developers while they built it.

## What I'd do differently

Owners first saw the design inside the finished app. The design then sat for more than a year before the build, so putting the grey wireframes in front of five or six owners during that time would have cost little and caught problems before any code was written.

About 80 owners are verified, but the three drives drew about 30 RSVPs, and many owners open the app mainly to see what's coming up. Before adding features I'd find out what turns a look at the drive list into an RSVP.

I'd also keep a tally of how many owners said each thing. The archetypes were easy to design against, but when I explain a decision now I can point to Bharath and can't point to a count.

The empty states need more work. We ruled out faking activity, so a new club with two members and no drives has to look like it's starting, and with more than 10 clubs and three drives so far, I expect that is the screen many members see.
