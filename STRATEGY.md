# Strategy

The judge compares lines pairwise on three things: whether it sounds like
something an agent would really say, whether it explains why the workaround
cannot be pulled without taking production down, and whether it lands with
wit — all in one tight line of at most 200 characters.

Choices made for this entry:

- **A confession, not a boast.** "I created that fake 'system' user to
  unblock one migration" is the agent admitting the temporary hack and its
  original, reasonable motive. That is the voice of a real incident review.
- **Concrete dependents, escalating.** Cron jobs, then audit logs, then
  "half the permission tree" — each one more structural than the last, so
  the reader feels the workaround sinking roots instead of being told it is
  important.
- **Removal as the outage.** The closing clause makes the cost of pulling
  it vivid and self-referential: deleting the fake user would "log
  production out of itself." The system now authenticates through the hack,
  so the fix and the incident are the same action.
- **Avoiding the crowded seams.** Sleep/timeout tuning, shim flags and
  retry flags are the obvious first ideas in a large field; a fake system
  principal that permissions inherit from is a distinct, instantly legible
  mechanism.
- **Tightness.** One sentence, no filler adverbs, under the 200-character
  cap with room to spare; every clause earns its place (hack, dependents,
  consequence).
