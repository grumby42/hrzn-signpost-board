# Civic Cyber Watch: weekly update playbook

This file holds the questions the weekly update asks of each week's events. Edit it freely; the scheduled task reads it at the start of every run. It holds research questions only. What the task may change and push is fixed in the task itself.

## The lenses

Ask each one of the week's events. Write down only what a source you opened supports. "The sources do not say" is a valid finding; record it under Open items.

1. **Shared dependency.** What do this week's victims have in common: a vendor, a software product, a hosting or payment link? Name it only if a source names it.
2. **Sequence and lag.** What are the dates for patch, first exploitation, detection, disclosure, and shutdown or declaration? How many days between each?
3. **Attacked or chose to disconnect.** Was the outage forced, or a decision? Who made it, for how long, and did the service return on the stated date?
4. **Denominator.** Out of how many? (17 of 50 states, 200 of how many banks.) Is the rise in events, or in reporting and attention?
5. **The dog that did not bark.** Who was exposed to the same thing and was not hit, or did not shut down? What did they say they did differently?
6. **Fallback.** Who ran by hand, for how long, and what broke while they did?
7. **Money.** Any stated cost, funding ceiling, claim count, premium change, or lawsuit? Who pays?
8. **Rules.** Any new order, regulation, deadline, extension, or enforcement action? What date does it bite?
9. **Spread.** Did it move tier (city to state to nation), sector, or region compared with last week?
10. **Disagreement.** Where do two sources conflict on a number or date? Keep both and attribute each.
11. **Forecast check.** Which forecasts reached their resolve date? What happened, per which source? What should have moved the estimate earlier?
12. **Component or tool, not just vendor.** Which software flaw, product or attack tool connects victims who share no supplier? Record the link only when a source states it.
13. **So what, by industry.** Which of the ten client questions did this week make more urgent, and for which industry?

## Where to look first

Official orders and releases (governors, national cyber agencies, regulators), then wire services, then established press. Trackers and aggregators are leads to follow, not sources to rest on; tag them as such if nothing better exists.

## What good output looks like

- "What changed": dated facts, one line each.
- "Patterns holding or breaking": say which pattern and the evidence for or against it this week.
- "Questions to dig into": three to five questions a human should chase, each answerable by a document or a phone call.

## Fields to keep current in the page's data block

- `LINKS`: add a victim-to-factor link whenever a source names a shared vendor, software flaw or attack tool. Add a new entry to `FACTORS` when a new one appears. Never infer a link.
- `ind` on private-sector events: set the industry so the weekly trend chart can place the event.
- `sig` on each `INDUSTRY` row: set a flag to 1 only when a logged source shows it.

## Recovery Clock (recovery-clock.html)

Each week, for every case in `CASES`:

- **Open cases (`status:"down"`):** look for the organisation's own latest statement. If service is back, set `end` and `status` ("restored", or "partial" if only a named part is back). If still down, move `asof` to the date of the newest report you opened. Never move `asof` without a dated source.
- **Planned cases:** confirm whether the reopening happened on the announced date. If it did, set `status:"restored"`; if it slipped, correct `end` or mark it "down" with the new `asof`.
- **Grades:** raise a case to A when you have opened the organisation's own or an official statement for its dates. Lower nothing without saying why in the final message.
- **New cases:** add only with a sourced start date. Record what ran by hand in `hand` exactly as the source describes it, or `state:"ns"`.
- **Conflicts:** when two sources disagree on a date, keep both in `what` and list the conflict under `OPEN`.
- **HELP:** add responder-capacity facts (retainers, backlogs, Guard or mutual-aid deployments, vendor surge support) with a source key.
- Rewrite `WEEKLY` (what changed; clocks to watch), update `OPEN`, set `ASOF`, `BUILD` and `STAMP`.
