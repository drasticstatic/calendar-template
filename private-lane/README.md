# {{name}}

*Private. {{home}}'s meetings and events that are not open to everyone. Nothing here goes to a public place.*

**You are here:** {{home}} › `calendar-private` · a private repository · its public neighbour is `calendar`

## In short

1. **One file per event** in `events/<year>/`. The fields, and the four more this lane has: [`PRIVATE-LANE.md`](PRIVATE-LANE.md).
2. **Members get a file, not a page:** [`for-members/calendar.ics`](for-members/calendar.ics), and one file for each event
   in the [list](for-members/README.md). There is no address to follow: a keeper puts the file where the event's own
   people already are.
3. **After every change,** run both, and commit `for-members/` with the change:

   ```sh
   python3 -I tools/calgen.py check
   python3 -I tools/calgen.py guard --public ../calendar
   ```

4. **No names, phone numbers, email addresses or home addresses,** even here. A way in is added only when the event's own
   keeper gives it for this purpose.

Everyone who can read this repository on GitHub can read every event in it. Check who that is before adding a way in.
