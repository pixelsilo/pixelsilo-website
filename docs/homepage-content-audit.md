# Homepage content audit

11 Dec 2026. Live homepage at pixelsilo.net, read as the buyers we want: high-end London contractors and developers, investment and finance houses, law firms and miners. These people have money and little time. They don't think about their own website, but they judge everyone else's.

## The short version

The thinking is right. There's just too much of it on one page.

The homepage has **about 2,150 words in ten numbered sections**. The core idea (your firm is better than its site, and buyers judge before they read) turns up four times in four different wordings: in the hero line, the "situation" intro, the paragraph above the work and Luke's note. By the time a buyer reaches the work, they've read 300 words about how the studio thinks and seen no pictures.

The site makes the argument it should be proving. It tells a buyer that structure, restraint and typography do the persuading, and then uses 2,000 words of copy to say so. A partner at a law firm will take the page itself as the evidence. If our message isn't clear, they've no reason to think theirs will be.

The fix is mostly cutting and moving things, with very little new writing:

1. Say the idea **once**, near the top, in two sentences.
2. Let the **work carry the page**: big images, one line each about what the client needed people to believe.
3. Move process, dashboard, Adapt features and FAQs to the pages where people go looking for them.
4. Promote Luke's note. It's the best writing on the page, and it's at the bottom.

Target: **under 400 words** on the homepage. The new local build comes in at about 380.

## Section by section

| Section | Words | Verdict | Why |
|---|---|---|---|
| Hero | 25 | Keep, tighten | "Perception, engineered." works. "Strategy, design and application for brands that have to stand up to scrutiny" is vague ("application"?) and says "brands" where these buyers think "firms". |
| [01] A situation, not a sector | 60 | Keep the idea, change how it's shown | The framing still matters most: it's what makes a varied set of clients look like evidence. What doesn't work is a section explaining the framework before showing anything. Don't attach the conditions to named clients, though. Labelling a firm "quality that's hard to see" says something about them they may not want said. Keep the conditions as our own words, in the idea section and on the Studio page, and let the captions say what each firm needed people to believe. |
| [02] Selected work, intro | 110 | Cut | Two paragraphs before any image. The second one explains Adapt, which has a section of its own further down. |
| [02] Case study cards | 130 | Rebuild | The work is shown small, behind "+" toggles, and every card is numbered "02". The captions lead with the sector ("Alternative investment platform", "B Corp manufacturing"), which goes against the situation framing. Each one should say what the firm needed people to believe. |
| Testimonials | 90 | Keep two | Regenta (with real figures) and Eschler are strong. "Unbeaten" from Tidywork is the kind of praise this audience skims past. |
| [03] What we do | 110 | Cut to one line | 16 bullets read like an agency menu. "Built to perform, not just launch" is the "not just" tic. What actually sets us apart is "one pair of hands", and that gets lost in the list. |
| [04] Eight stages | 260 | Move to Studio | Useful once someone is seriously considering us, not on a first visit. "Roughly six weeks" is a timing promise on the front page, so check we want to keep making it. |
| [05] Dashboard | 40 | Move to Studio | "Your own AI powered dashboard" as a headline puts AI front and centre. For law and finance buyers, that raises data questions before it reassures. |
| [06] Adapt + 8 features | 330 | One line + link | The plan idea is good. The eight feature tiles are product detail for the Adapt page. |
| [07] FAQs | 600 | Move | The biggest block on the page. Ownership and "we already have a brand" could go near the enquiry form on the Enquiries page. |
| [08] Note from Luke | 140 | Promote, shorten | The strongest writing on the page. "What does someone need to believe about you in the first five seconds, before they have read a word?" should be near the top, not section eight. |
| [09] Enquiries | 70 | Keep | "If your business has outgrown your site, we should talk" is good. "Scoping projects for early 2027" states real capacity, which is fine. The First impressions offer is the best call to action on the site, so make it the main one. |

## Audience fit

- **The work shown doesn't match the buyers you want yet.** Eschler, Torre and Crown Mayfair fit well (capital, private equity, super-prime property). Met Foods and Throda (dairy-free manufacturing, skincare) are good work, but next to them a developer or law firm reads "consumer studio". Lead with the first three. Keep the other two lower down on the homepage, or only on /work.
- **There's no law, mining or contracting work to show.** Don't fake it. The situation framing is what covers the gap ("judged before they're met" applies to all of them), so the captions need to sell it.
- **The agency-side logos (Arm, Intel, Nvidia, AMD, Mubadala) do a lot of work** with exactly these buyers. They're currently a small strip under the hero video. Give them a line of their own.
- **Say "firm", not "brand" or "business".** These buyers call themselves firms, practices and houses.
- **Ten numbered sections ([ 00 ] to [ 09 ]) tell a buyer the page is long** before they've scrolled. Five sections need no numbers.

## Wording to fix wherever it appears

- "Brands that have to stand up to scrutiny" becomes "firms that are judged before they're met".
- "Built to perform, not just launch" and "built to be maintained, not just demonstrated": two "not just"s on one page.
- "Zoe and I run the studio": fine on the Studio page. On the homepage, "we" reads better to someone who hasn't met Zoe.
- "Every project comes with your own AI powered dashboard": move it, and lead with what it does for the client ("see where everything is up to"), not the AI.
- Every case study card is numbered "02". That's a template bug.

## What the new homepage does (dev/redesign/home.html)

Five beats, about 380 words:

1. **Pull-back intro.** "Perception, engineered." on the pixel field, then one line once the silo is in view.
2. **The idea, said once.** Two sentences in a band of open space.
3. **The work.** Each case study is a pinned scroll: a framed plate grows to full bleed, then three supporting images drift past. One sentence per client about what they needed people to believe.
4. **One pair of hands.** Luke's portrait, the note's opening question, the agency logos and a single line covering brand, web and imagery.
5. **Enquiry.** First impressions as the main action, with Adapt in one line.

**Breathing room.** Open bands sit between the beats. The grid lines keep running through them, with a small mono marker, so the space looks deliberate rather than unfinished. There are three sizes (small, medium and large) so the rhythm can be tuned.
