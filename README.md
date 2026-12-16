# Kitchen Candle: Inspired-by Mahogany Teakwood Recipe

![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)
![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/lebahclipper/kitchen-candle-mahogany-teakwood/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/lebahclipper/kitchen-candle-mahogany-teakwood/reward.svg)

Entry for the make.fun bounty "Kitchen Candle: An Inspired-by Mahogany
Teakwood Recipe":
https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a

`main.py` (Python standard library only, deterministic) writes one short
DIY scented-candle recipe card to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`). The recipe is an original
inspired-by blend built only from the public notes — rich mahogany,
black teakwood, dark oak and frosted lavender — with weighable amounts
in grams, melting/mixing/pouring steps, a curing time and a burn-safety
note, all within the 1000-character gate.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
