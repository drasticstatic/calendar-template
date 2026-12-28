<div align="center">

# Calendar template

*A calendar any of the homes can host itself: one file per event, feeds for every other site, and nothing fetched
from elsewhere.*

![Template](https://img.shields.io/badge/Template-calendar-800020?style=flat-square)
![Changed](https://img.shields.io/badge/Changed-2026--12--20-5c1a2b?style=flat-square)
![Needs](https://img.shields.io/badge/Needs-Python_3.11+_only-1a1a2e?style=flat-square)

**You are here:** drasticstatic › `calendar-template` · a GitHub template repository · `main` is the working branch

</div>

## TL;DR

1. **One Markdown file per event** (`events/2026/2026-12-20-sunday-gathering.md`): time, zone, place, repeat rule,
   summary, flyer, `ticketing_url`, `more_url`, tags, a stable `uid`, and the public page it was read from
   ([`SCHEMA.md`](SCHEMA.md)). A bad file stops the build with its name and the reason.
2. **`python3 -I tools/calgen.py check`** builds a static site into `dist/` with the Python standard library alone:
   the page (upcoming first, a month view, a tag filter, a search field, times in the visitor's zone with the event's own beside it,
   adding one event or the whole calendar, Google first), `calendar.ics`, one `.ics` per event, `feeds/events.json`,
   `feeds/rss.xml` and `.nojekyll`. It then reads every `.ics` back and compares it with the JSON, event by event.
3. **`publish.yml`** builds, tests, checks and deploys to GitHub Pages, and fires **one** optional webhook
   (`CALENDAR_WEBHOOK_URL`) only when the set of events changed. Every other service reads the feeds on its own side:
   [`DOWNSTREAM.md`](DOWNSTREAM.md) (WordPress, Discord, Telegram, n8n or Make, social, Signal, Zeffy).
4. **A new home's calendar:** `sh scripts/new-calendar.sh <org> "<name>" tones/<home>.toml` lays it out in
   `~/<org>/calendar` in that home's tones and its porch's links. **To make it live**, Christopher runs
   `sh scripts/create-on-github.sh <org>` (try `--look` first).
5. **A home that keeps its events in a public Google Calendar** keeps doing so: `python3 -I scripts/sync.py` reads it
   again from the community's public page and shows the changes as a diff of event files (`--write` applies them).
6. **Events that are not open to everyone** go in a second repository that is always private and never published:
   [`PRIVATE-LANE.md`](PRIVATE-LANE.md). The check refuses one of its files in a public calendar.
7. **The page remembers one thing** (the view last chosen), says so in its foot, and keeps nothing under Global
   Privacy Control. No trackers, no cookies, no request to any other address.

## What is in it

| Path | What |
| --- | --- |
| `events/` | one file per event, by year; `events/retired/` for those that ended (the build skips it) |
| `assets/` | flyers, served at `/assets/` |
| `calendar.toml` | the calendar's name, address, zone, words and links |
| `theme/` | the home's look: `theme.css` (its tokens), `header.html`, `footer.html`, `head.html`, `tones.css` where it follows its porch, and an optional `after-board.html` (a home's own section under the events: never in a feed or the .ics) |
| `tools/calgen.py` | validate, build, check, expand a rule, make the webhook's payload |
| `tools/page.py`, `tools/web/` | the human pages, their stylesheet and their one script |
| `tools/stamp.py`, `scripts/new-calendar.sh` | lay a calendar out for a home |
| `scripts/create-on-github.sh` | the one line that makes it live (Christopher's) |
| `PRIVATE-LANE.md`, `private-lane/`, `tools/private_lane.py` | the private lane: how it works, its empty skeleton, and the tool that lays one out |
| `scripts/sync.py`, `sync.example.toml` | follow a public calendar, as a diff |
| `scripts/follow-porch.py` | take a porch's own tones (for porches built from the gift-home template) |
| `tones/` | one tones file per home made so far (my-template's TONES.md shades and the porch's links) |
| `tests/` | the generator's own tests: `python3 -I -m unittest discover -s tests -v` |

## calendar.toml

| Key | What |
| --- | --- |
| `name`, `home`, `description` | the page's title, whose calendar it is, and one line about it |
| `base_url` | where it is served, ending `/`: `https://<org>.github.io/calendar/` |
| `default_timezone` | the zone of an event that names none |
| `id_domain` | the end of every event's `UID` in `.ics` (the site's host) |
| `storage_prefix` | the start of the one name the page keeps in the browser (`<prefix>view`) |
| `theme_key` | the porch's own name for the visitor's chosen light, read and never written (empty: the system's) |
| `join_note` | one line under the title: where to find how to join |
| `kept_by` | who keeps the calendar, said in the foot (no full stop). Unset: "<home> keeps this calendar on GitHub". Set it where the home did not set the calendar up itself |
| `[window]` | how many days back and ahead the page and feeds expand repeating events (7 and 400) |
| `[privacy] join_links` | `true` only where a public meeting's own link may stand in `join_url`, with its source ([`SCHEMA.md`](SCHEMA.md#the-one-exception-a-public-meetings-own-link)); otherwise every join link is refused |
| `[privacy] forbid` | patterns no event may carry, on top of the template's (join links, passcodes, email addresses, phone numbers) |
| `[words]` | any of the page's words in the home's own voice (`online`, `add`, `tickets`, `more`, `subscribe`, `find`, `find_hint`, `clear`, …) |
| `[[links]]` | links in the foot |

## Wearing a home's site

A calendar is served at `https://<home>.github.io/calendar/`, the same address as the home's porch, so it can be a
page of that site rather than a separate tool. `[site] mode` in `calendar.toml` says how:

- **`kit`: the home's own files, linked, never copied.** For a porch that carries the arrival kit (ORG, PIR,
  Psanctuary Church, THEF, Psanctuary). `theme/head.html` links `/arrival/arrival.css`, `/arrival/org.css`,
  `/arrival/org.js` and `/arrival/arrival.js` from the home's own address, the bar holds the kit's `<arrival-nav>`
  and `<arrival-controls>`, the foot its `<arrival-footer>`. The page tells the kit its own name
  (`window.ARRIVAL_SITE`), so no file of the home's is changed. The visitor gets the home's menu, search, welcome
  guide, light and motion, and the home's colour tokens, which `tools/web/calendar.css` uses by the kit's names.
  **Chosen because it cannot drift:** a change to the home's bar is on the calendar the moment the home publishes it.
  Nothing is fetched from another address (the kit's icon font and web fonts are the porch's own choice and are not
  loaded here; the menu's words stand without them). A plain bar with the same links sits under the kit's and shows
  only where the kit is missing (a local preview).
- **`copy`: a small local copy, checked.** For a porch built by Next.js or by hand (Entheo, TMade Alex, Rhebekah,
  Find Your Feathers, Market Athlete, Taylor'd Wraps, Wilson's Lawn). Their stylesheets are hashed per build, so they
  cannot be linked from another repository. `theme/header.html` and `theme/footer.html` copy the bar's links and
  look, `theme/tones.css` takes the porch's own tones (`scripts/follow-porch.py`, before every build), and
  `scripts/porch-drift.py` reads the home's page on every build and says which links differ. **Chosen over copying at
  build time** because a copy made by parsing another site's built page at each build breaks silently when that
  page changes; a small copy that is checked says so, and still builds.
- **`own`:** the template's own bar, for a home without a porch.

## Find a gathering

At the top of the board, one field: as a visitor types, the list and the month show only the gatherings whose title,
description, place, tags or home hold every word typed (capitals and accents do not count, so "cafe" finds "Café").
It works with the tag filter (both apply) and in both views; in the list it reaches ahead, two weeks at a time, to
the next matching date, and in the month it turns to the month of the next match. A line under the field says how
many match ("7 of 23 gatherings match"), in a polite live region, and the status line stays quiet meanwhile, so a
screen reader hears one sentence once typing pauses. Escape or the Clear button empties it. A link may ask for a
search (`?q=walk`); the page never writes what is typed into the address, never keeps it and never sends it.
Without JavaScript the field is not shown and the whole list shows. Its words are `find`, `find_hint` and `clear` in
`[words]`; its look is the home's tokens. The `.ics` feeds and the JSON are not touched by it.

## Add this calendar to yours: Google first

Every page and every event offers, in this order: **Google Calendar**, **Apple Calendar**, **Outlook**, then **any
other app: the .ics feed**, with one plain note that the .ics feed works in Apple Calendar, Outlook, Thunderbird and
most mail apps, not only on Apple devices. Each step is the one the provider's own help gives (read Dec 17, 2026):

| For | The whole calendar | One event |
| --- | --- | --- |
| Google | Other calendars › Add › From URL, paste the address; the page links Google's own "From URL" settings page (`calendar.google.com/calendar/u/0/r/settings/addbyurl`), as Google's help "Subscribe to someone else's calendar" does | "Add to Google Calendar", a `calendar/render?action=TEMPLATE` link. **Google's help does not document this link**; the documented way is to import the event's `.ics` (Settings › Import & export), which the next button gives |
| Apple | on iPhone or iPad, tap a link to the `.ics` or Add Calendar › Add Subscription Calendar ("Set up multiple calendars on iPhone") | the event's `.ics` |
| Outlook | Add calendar › Subscribe from web, paste, Import ("Import or subscribe to a calendar in Outlook.com or Outlook on the web"); Outlook refreshes roughly every 3 to 6 hours, sometimes more than 24 | the event's `.ics` (Add calendar › Upload from file) |
| any app | `calendar.ics` | `ics/<uid>.ics` |

No undocumented deep link (Google's `cid=`, Outlook's `addfromweb`) is used.

## Neighbouring calendars

`[[neighbours]]` in `calendar.toml` (each a `name`, an `https://` `url` and an optional `note`) puts a short row of
other homes' calendars under the subscribe box: a rapid way across for people who join more than one home's calls.

## The uniform way to keep events

**Each home keeps one public calendar where its keeper already works, and the home's page follows it.** For most
people that is Google Calendar: make one calendar for the home's public gatherings (for ORG, "ORG gatherings"), set it
public ("Make available to public"), and copy its public address in iCal format. Then:

1. Put that address only in `sync.local.toml` (git ignores it; it is never committed or printed), as a source with
   `feed = "<address>"`, an `only` list of the titles that are the home's own gatherings, and a `never` list.
2. `python3 -I scripts/sync.py` shows the change as a diff of event files; `--write` applies it. Everything else
   (consultations, other communities' events, anything that names a person) stays out, by the allowlist and by the
   script's own rules.
3. The calendar's feeds then carry it to every app and site downstream.

A home whose calendar is already on a public page (PIR, Entheo) uses `sync.toml` and `page = ` instead: the script
finds the public address on that page each time. An Apple "published" calendar works the same way through
`sync.local.toml`; Google is the uniform choice because most people already have it.

## Following the canonical calendar from GitHub Actions (off until switched on)

`.github/workflows/follow.yml` lets a home's calendar follow its canonical calendar (its public Google calendar)
without anyone running the sync by hand: three times a day, and by hand from the Actions tab.

- **Off until the secret exists.** The secret `CALENDAR_SYNC_LOCAL` holds the content of the home's untracked
  `sync.local.toml`. Without it, each run says so in a notice and stops.
- **The addresses stay secret.** At run time the secret is written to a private temporary file, every address in it
  is masked in the logs (`scripts/mask-addresses.py`), and nothing prints it; it is never committed or built into a
  page. A `sync.local.toml` entry that names a source of `sync.toml` gives only that source's address (`name`,
  `feed`): everything else, the citation included, stays the public source's own.
- **Read, check, commit, publish.** `scripts/follow.sh` runs the sync and then `tools/calgen.py check`, the privacy
  tripwire. If the check fails, nothing is committed or published and the run fails, naming each file and the kind of
  thing found, cut short. If it passes and an event changed, the Actions bot commits the event files and the same
  workflow publishes to Pages (a push with the workflow's own token does not start `publish.yml`).
- **A source that cannot be read retires nothing:** its events stay as they were until it can be read again.
- **Not live until seen:** no page says the calendar follows anything automatically until a home's first run has
  been seen green.

To switch it on for a home (Christopher's lines):

```sh
gh secret set CALENDAR_SYNC_LOCAL -R <org>/calendar < ~/<org>/calendar/sync.local.toml
gh workflow run follow.yml -R <org>/calendar
```

## How a community keeps its calendar

- **Here:** someone edits an event file in GitHub's editor, or a helper does, and opens a pull request. The check
  runs; the merge publishes.
- **Where they already are:** a community that keeps a public Google Calendar keeps it. Someone runs
  `python3 -I scripts/sync.py`, reads the diff, runs it with `--write`, checks and commits. The sync finds the
  calendar's address on the community's public page every time, so no feed address is ever committed (a Google feed's
  address can be an email address). It copies the title, the times, "online" or the city, and description lines
  with no join detail; it never copies a meeting link, a passcode, a phone number, an email address or a street
  address, and with `style = "recovery"` no line that may name a person.

## Checks

`python3 -I -m unittest discover -s tests -v` (the rules, the files that must fail, the iCalendar writer and reader,
the time zones, a whole build), then `python3 -I tools/calgen.py check` on the calendar itself.

## Suggest a change

Open an issue or a pull request here. A change to the schema or the feeds raises `FEED_VERSION` in `tools/calgen.py`
and says so in [`FEEDS.md`](FEEDS.md).
