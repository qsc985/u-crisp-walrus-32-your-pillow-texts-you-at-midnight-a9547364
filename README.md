# Your Pillow Texts You at Midnight

[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364) [![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/qsc985/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364) [![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/qsc985/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

An entry for the [make.fun](https://make.fun) bounty "Your Pillow Texts You at Midnight". The program writes a single line (at most 140 characters) to `/output/entry.txt` — the midnight text message a pillow would send the person sleeping on it:

> Say you slept alone one more time and I'll produce the drool stain shaped exactly like your alibi.

## Run

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that environment variable is set, otherwise to `/output/entry.txt`, and also prints it. Pure Python standard library; no network access.

## License

MIT — see [LICENSE](LICENSE).
