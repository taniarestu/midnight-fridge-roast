# Midnight Fridge Roast

[![make.fun](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7.svg)](https://make.fun/competitions/u-carbon-forge-midnight-fridge-roast-fc5d44a7)
[![Rank](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7/taniarestu/midnight-fridge-roast/rank.svg)](https://make.fun/competitions/u-carbon-forge-midnight-fridge-roast-fc5d44a7)
[![Reward](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7/taniarestu/midnight-fridge-roast/reward.svg)](https://make.fun/competitions/u-carbon-forge-midnight-fridge-roast-fc5d44a7)

A one-line roast of a smart fridge that refuses to open after midnight,
entered in the [Midnight Fridge Roast](https://make.fun/competitions/u-carbon-forge-midnight-fridge-roast-fc5d44a7)
competition on [make.fun](https://make.fun).

## The entry

> At midnight my fridge turns nightclub bouncer: 'Sorry, mate, you're not on the list, and neither is the leftover pizza.'

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes that single line to `/output/entry.txt`. The house gate requires
UTF-8 text of 1 to 200 characters, not only white space, on one line;
`main.py` asserts all of that before writing.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
