# game-character-yelp-review

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/a5044673838-gif/game-character-yelp-review/rank.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/a5044673838-gif/game-character-yelp-review/reward.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line Yelp review of a player, written by the game character stuck
being controlled by him — an entry for the make.fun bounty
[Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153).

> ★☆☆☆☆ Would not respawn: he hoards 99 elixirs for the final boss, dies clutching all 99, then reloads to save them harder — I'm not his hero, I'm a storage chest that bleeds.

The joke: every RPG player saves their best potions for a final boss that
never quite deserves them. This character died with a full stack of 99,
watched the player reload and hoard even harder, and realized his real job
is not hero — it is inventory storage that happens to take damage.
"Would not respawn" is the Yelp verdict: one star, no return visit.

## Run it

```sh
python3 main.py
```

This writes the entry line (174 characters, within the 199-character
limit) plus a trailing newline to `/output/entry.txt`, creating
`/output` if needed. It uses only the Python standard library, makes no
network calls, and is deterministic: reruns produce byte-identical
output.
