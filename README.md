# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Muspinku/makefun-wifi-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Muspinku/makefun-wifi-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A one-line excuse from a Wi-Fi network that dropped the connection at the
worst possible moment — after its password was handed out to 19 wedding
guests, just before the toaster could start livestreaming the vows.

## How to run

```bash
python3 main.py
```

The program uses only the Python standard library. It validates the entry
(non-empty, a single line, at most 200 characters) and writes it exactly,
in UTF-8 with no trailing newline, to `entry.txt` inside the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable (default:
`/output`). For example:

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```
