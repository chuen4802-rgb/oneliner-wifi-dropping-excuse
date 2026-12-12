# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/chuen4802-rgb/oneliner-wifi-dropping-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/chuen4802-rgb/oneliner-wifi-dropping-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

An entry for the make.fun bounty "The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping": one funny line, at most 200 characters, in the router's own voice.

## The line

> I didn't drop you — every router on this street squeezed onto channel 6, so I left the group chat mid-movie, right before the kiss.

Channel congestion is the most honest router excuse there is: when every neighbouring network piles onto the same 2.4 GHz channel, the airtime fight drops your stream — so the router frames it as quitting an overcrowded group chat at the worst possible moment.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It creates `/output` if needed and writes the single line to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
