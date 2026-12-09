# One Instant Noodle Pack, One Genius Upgrade

make.fun one-liner entry for competition
`u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993`.

## Entry

> Swirl a spoonful of peanut butter and a soft egg into the simmering broth with lime, and the packet turns into a rich, creamy bowl that tastes like it took all afternoon.

## How it works

`main.py` (Python 3.13, no dependencies, no network) writes the single
sentence above to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`),
validating it is one line, 1–180 characters, with no surrounding whitespace.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-noodle python3 main.py
cat /tmp/out-noodle/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
