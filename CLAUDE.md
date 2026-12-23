# Kamur: Sophie Society partner work

This project is Sophie Society partner work for Kamur LLC (Juan Loor and co-owner Maria Barriga): one product, Kamur Hip & Joint Support for Dogs, ASIN B0HCRMLBC8, US. Joe Broomfield is the pod leader and PPC strategist; he works in UK time and follows the PPC POD Leader Playbook (Notion page 174cc3de-3557-80b2-acce-e3fc2c5c1331). Before starting, read `kamur-handoff.md`, then `claude/kamur-partner-brief.md`.

## Rules (Joe's, non-negotiable)

Source: `claude/kamur-project-instructions.txt`, plus four rules Joe carried over from the Pulcro project on 16 Dec (checking a point fits Kamur, giving the reason, recommendations only, and not naming Sophie team members).

- **Never post or send anything** (Slack, client channels, email) without Joe's explicit OK. Show the draft first.
- **Be thorough and definite.** Check facts against current sources (Sophie Hub, transcripts, project docs) before stating them or spending credits. Nothing incorrect should reach partners or Sophie colleagues. Say what is checked and what is an estimate.
- **Check it fits Kamur before raising it.** Before flagging or recommending anything (a keyword, competitor, number, product version), check it fits Kamur's actual product: B0HCRMLBC8 (60 soft chews, $24.99), its stock, and the agreed scope (one parent ASIN, US). If it doesn't fit, leave it out or say why it still matters.
- **Give the reason with every point:** the number, where it comes from, and why it matters for Kamur. No bare claims.
- **Key points only.** Don't go over the top or take requests too literally.
- **Be proactive.** Work things out from data already available (e.g. price per chew from price and count) instead of leaving gaps for Joe to spot.
- **Never change bids, budgets, campaigns or the listing.** Recommendations only; skills that can write run in preview only. Juan agreed that Sophie can change, rename or delete his two campaigns, but Joe makes those changes, not Claude. Any other Sophie Hub write (saved research, the cost book): describe it and get Joe's OK first.
- **Don't name Sophie team members in anything the partner sees or hears.**
- **Amazon: public pages only, never logged in, never Seller Central.** Joe lifted the no-browsing rule on 18 Dec: reading public Amazon product and search pages with no login (a fresh browser on this server) is fine, e.g. for competitor prices, counts, ingredients and claims. Never sign in, buy, or act in Seller Central (Charlie's instruction).
- **EOD drafts** for #welcome-joseph: short, brief bullets, minimal detail, only the work actually done, matching Joe's earlier posts.
- **Spelling:** the partner is "Kamur" (K-A-M-U-R). Joe dictates, so Camur, Camille, Kumar or Kummer all mean Kamur.

## Slides

- Important points go on the slide, not in the speaker notes. Joe presents without reading notes.
- Weave new points into existing slides or notes rather than making new slides, unless something truly deserves its own.
- Canva: save edits directly when you're happy with them; they can always be changed. Check with Joe before deleting slides.
- Never edit a master deck (Kick Off, Strategic Onboarding). Make a copy and work on that.
- Brand colours and fonts: `brand/kamur-style-guide.md`.

## Latest state

Read `kamur-handoff.md` first. It is the latest summary (16 Dec 2026, 16:55 UK), written when the work moved over from the claude.ai project "Kamur". `claude/kamur-partner-brief.md` stops at 15 Dec, so where they disagree, the handoff is newer. Update the docs only with Joe's OK.

## Joe's HQ Timeline (Joe, 22 Dec)

When Joe makes an ad or listing change you helped with outside Joe's HQ (a bulk file upload, an Amazon Ads console or Seller Central edit), add a note to HQ's Timeline as soon as the change is confirmed live. Don't wait to be asked. Otherwise a change made outside Sophie only reaches HQ the next morning, through Amazon's change history, and without the reason.

How: find Joe's HQ by its title, "Joe's HQ", with `list_artifacts` (Joe owns it), then `db_write` on it, op `set`, path `log/chg-YYYY-MM-DD-<short-name>`, with these fields:
- account: "kamur"
- date: the day of the change, YYYY-MM-DD (UK)
- kind: "Change"
- what: what changed: campaign, target (name plus ASIN or keyword), old to new value
- why: the reason, with the numbers behind it
- next: what to check and when
- by: who made it and how, e.g. "Joe (bulk upload in Ads console)"
- at: when it went live, in milliseconds since 1970
- src: "claude"

Then tell Joe in one line that the note is in. Example: `log/chg-2026-12-21-rival-bids` (Pulcro, 21 Dec).

## Joe's HQ: read at the start, record decisions (Joe, 23 Dec)

This repo's account in Joe's HQ is "pulcro-io" in the pulcro-io repo and "kamur" in the kamur repo. Find Joe's HQ by its title, "Joe's HQ", with `list_artifacts`, the same way as for Timeline notes. Never write HQ's slug or link into this repo.

1. **At the start of every chat, before other work, read from HQ's database:**
   - Open tasks for this account: `db_query` on collection "tasks" where account is this account's key, keeping those whose status isn't "done".
   - The account's notes: `db_get` on "accounts/<key>" (facts, goals, calls, profitNote, report).
   - Timeline notes from the last 7 days: `db_query` on collection "log" where account is this account's key.

   Treat these as current, alongside this repo's notes. Where they disagree, say so and check the source (Slack, Sophie Hub) before relying on either.

2. **When Joe decides something in this chat, or an account fact changes, put it into HQ straight away without being asked.** Then tell Joe in one line what you added.
   - **A to-do, follow-up or promise to the partner:** a new task. `db_write`, op "set", path "tasks/<short-id>", with these fields:
     - title
     - account: this key
     - due: YYYY-MM-DD, or leave it out
     - urgency: "high", "mid" or "low"
     - repeat: ""
     - status: "todo"
     - created: today
     - src: "You, <date>" or where it came from
     - note: the background and where to find it
     - upd: now, in milliseconds

     Check the open tasks first so you don't add one twice. If one already covers it, update that one instead.
   - **A changed account fact** (costs, budget, dates, stock, the partner's preferences): `db_write`, op "update", on "accounts/<key>", with ifVersion from a fresh `db_get`. Send the whole array you're changing (facts, goals or calls) with your edit in it, and keep every other entry as it was.
   - **A task that's done in this chat:** update it to status "done", doneAt (today), doneBy "Joe", doneWhy (what showed it was done). Leave repeating tasks (repeat not empty) for Joe to tick off in HQ, because HQ makes their next copy.
   - **Ad and listing changes** still go to the Timeline, as the rule above says.

3. **Only record decisions, to-dos and changed facts**, not passing remarks or questions. If you're not sure whether something counts as a decision, ask Joe.

## What's where

- `kamur-handoff.md`: where things stand, decisions, open questions, next steps, links and IDs (section 10, "Where things live") and tool notes (section 11).
- `claude/`: from the claude.ai project.
  - `kamur-partner-brief.md`: research tables, competitor and price-per-chew comparison, kickoff deck notes, 2 Nov sales call detail.
  - `kamur-project-instructions.txt`: Joe's rules (the project's custom instructions field was empty; these are the rules he gave in chat).
  - `handover-bundle-readme.md`: what the Drive handover bundle held and what was left out.
- `transcripts/`: 2 Nov sales call (Callix; Christopher with Juan and Maria), 12 Dec Owen's handover DM, 14 Dec kickoff prep with Charlie (Roam), 14 Dec kickoff with Juan (Roam transcript and Read.ai report), 16 Dec Charlie check-in (Roam summary; mostly Pulcro). In the Roam kickoff transcript, "Speaker 2" is Juan and most of Joe's side is missing.
- `brand/`: brand board and style guide (Quick Brand Kit, 14 Dec), current main image, the listing as a PDF and the "dog joint supplement" search screenshot (both 14 Dec), and slide 16 (Brand Kit) and slide 17 (Primary Image Test) as images.
- `deck/`: the kickoff deck as presented on 14 Dec (37 slides). A snapshot: the live deck is Canva design DAHdr-qFTIA.

Not in this repository:

- The handover bundle itself: Drive folder "kamur-handover" (1zUl0mSTZEArs164q1ZAkdE0y1tP1yDLD), in the Kamur client folder.
- Full-size main image concepts: Canva only (media IDs in the handoff).
- Intake form PDF and SignWell agreement: the client folder's Onboarding folder (IDs in the handoff).
- The 2 Nov call video (381 MB): the Callix transcript covers it. Owen's 9 Dec call recording is silent; his 12 Dec DM is the only record.
- Raul's template Sheets (cost sheet, keyword list, competitor analysis, campaign outline, reporting): Drive, IDs in the handoff. They are owned by Raul, so read-only through the Drive connector.
