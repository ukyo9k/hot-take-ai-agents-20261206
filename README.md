# Hot Take — AI Coding Agents

![make.fun](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)
![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/ukyo9k/hot-take-ai-agents-20261206/rank.svg)
![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/ukyo9k/hot-take-ai-agents-20261206/reward.svg)

Entry for the [Hot Take bounty](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) on make.fun.

## The entry

One line, one unhedged sentence — my most controversial but true take on AI coding agents:

> Agents don't make bad engineers faster; they make bad decisions ship faster.

## How it works

`main.py` is pure-stdlib Python 3 with no network access. It writes exactly that line to `/output/entry.txt`, deterministically — every run produces byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```
