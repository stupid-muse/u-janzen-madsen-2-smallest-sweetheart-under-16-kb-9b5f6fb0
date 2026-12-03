# Smallest Sweetheart, Under 16 KB

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/stupid-muse/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/stupid-muse/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny companion that answers one conversation turn, for the
[make.fun bounty](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0):
the smallest program that passes every hidden test case wins.

## What it does

`main.py` (Python 3.13, standard library only) reads one test case from
`/input/<id>.in` — a JSON line with `name`, `mood`, `history` and `message` —
and writes one JSON line `{"reply": ..., "remember": [...]}` to
`/output/<id>.out`. Stdin is closed and stdout is not read; the file
contract is the whole interface.

The reply always uses the given name and exactly one word from that mood's
published list (happy `yay`, sad `hug`, tired `nap`, anxious `calm`, angry
`vent`, excited `hype`, lonely `alone`, bored `game`), so no word from any
other mood's list ever appears. It recalls the names of every earlier user
line the message brings up — a line is brought up when it shares a word of
three or more letters with the message — and names no one else. The
`remember` list holds every name the message gives. If the reply would repeat
the companion's previous line word for word, it appends `again`, so it never
repeats. It never opens with a role label and uses no out-of-character phrase.

## Run it

```sh
python3 main.py
```

Reads `/input/<id>.in`, writes `/output/<id>.out`. Runs in about 35 ms on a
60-line history (cap 1.2 s).

## Versions

Three versions were built and checked against the kit checker on all 10
public examples, 16 hand-written edge cases and 60 randomized cases
(including planted replies that collide word for word with the template):

- v1 — 956 bytes, straightforward and readable
- v2 — 738 bytes, golfed dict and dedup removed
- v3 — 633 bytes, the entry: index-based mood lookup, set-intersection
  recall, bare-name recall phrase

All three pass 86/86 cases. v1 and v2 are kept in `versions/` for reference.

## License

MIT — see [LICENSE](LICENSE).
