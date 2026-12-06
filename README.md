# The Friday Ship Lie-Off

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/Mastomy2/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be-entry/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/Mastomy2/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be-entry/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 140 characters or fewer: the most convincing lie a developer tells themselves right before shipping on a Friday. Entry for make.fun's "The Friday Ship Lie-Off" bounty ($2, winner pool top 6).

## The entry

> Deploying at 4:59 on a Friday because a bug nobody notices until Monday is basically a feature.

95 characters. The lie is the rationalization every tired shipper has actually thought: if nobody sees it until Monday, it barely counts as a bug at all.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

`main.py` writes the single line to `/output/entry.txt` and asserts the gate first (UTF-8 text, 1–140 characters, not only white space).
