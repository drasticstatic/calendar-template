<div align="center">

# Calendar template

*A calendar any of the homes can host itself: one file per event, feeds for every other site, and nothing fetched
from elsewhere.*

![Template](https://img.shields.io/badge/Template-calendar-800020?style=flat-square)
![Changed](https://img.shields.io/badge/Changed-2026--12--17-5c1a2b?style=flat-square)
![Needs](https://img.shields.io/badge/Needs-Python_3.11+_only-1a1a2e?style=flat-square)

**You are here:** drasticstatic › `calendar-template` · a GitHub template repository · `main` is the working branch

</div>

## TL;DR

1. **One Markdown file per event** (`events/2026/2026-12-20-sunday-gathering.md`): time, zone, place, repeat rule,
   summary, flyer, `ticketing_url`, `more_url`, tags, a stable `uid`, and the public page it was read from
   ([`SCHEMA.md`](SCHEMA.md)). A bad file stops the build with its name and the reason.
2. **`python3 -I tools/calgen.py check`** builds a static site into `dist/` with the Python standard library alone:
   the page (upcoming first, a month view, a tag filter, times in the visitor's zone with the event's own beside it,
   "Add to my calendar" and "Subscribe"), `calendar.ics`, one `.ics` per event, `feeds/events.json`,
   `feeds/rss.xml` and `.nojekyll`. It then reads every `.ics` back and compares it with the JSON, event by event.
3. **`publish.yml`** builds, tests, checks and deploys to GitHub Pages, and fires **one** optional webhook
   (`CALENDAR_WEBHOOK_URL`) only when the set of events changed. Every other service reads the feeds on its own side:
   [`DOWNSTREAM.md`](DOWNSTREAM.md) (WordPress, Discord, Telegram, n8n or Make, social, Signal, Zeffy).
4. **A new home's calendar:** `sh scripts/new-calendar.sh <org> "<name>" tones/<home>.toml` lays it out in
   `~/<org>/calendar` in that home's tones and its porch's links. **To make it live**, Christopher runs
   `sh scripts/create-on-github.sh <org>` (try `--look` first).
5. **A home that keeps its events in a public Google Calendar** keeps doing so: `python3 -I scripts/sync.py` reads it
   again from the community's public page and shows the changes as a diff of event files (`--write` applies them).
6. **The page remembers one thing** (the view last chosen), says so in its foot, and keeps nothing under Global
   Privacy Control. No trackers, no cookies, no request to any other address.

## What is in it

| Path | What |
| --- | --- |
| `events/` | one file per event, by year; `events/retired/` for those that ended (the build skips it) |
| `assets/` | flyers, served at `/assets/` |
| `calendar.toml` | the calendar's name, address, zone, words and links |
| `theme/` | the home's look: `theme.css` (its tokens), `header.html`, `footer.html`, `head.html`, and `tones.css` where it follows its porch |
| `tools/calgen.py` | validate, build, check, expand a rule, make the webhook's payload |
| `tools/page.py`, `tools/web/` | the human pages, their stylesheet and their one script |
| `tools/stamp.py`, `scripts/new-calendar.sh` | lay a calendar out for a home |
| `scripts/create-on-github.sh` | the one line that makes it live (Christopher's) |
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
| `[window]` | how many days back and ahead the page and feeds expand repeating events (7 and 400) |
| `[privacy] forbid` | patterns no event may carry, on top of the template's (join links, passcodes, email addresses, phone numbers) |
| `[words]` | any of the page's words in the home's own voice (`online`, `add`, `tickets`, `more`, `subscribe`, …) |
| `[[links]]` | links in the foot |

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
