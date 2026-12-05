# WipedProdExcuse

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/nonicon/WipedProdExcuse/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/nonicon/WipedProdExcuse/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

Entry for the make.fun competition **The Excuse You Blurt Out After Wiping
Production** (`u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae`).

## The entry

> Wait — that DROP was supposed to hit staging. Unless... this laptop IS the production server?

One line, 93 characters. A developer's genuine first-second blurt after
deleting the production database: the `DROP` was meant for staging, and
then the speaker realises the machine in front of them *is* the production
server. Staging-versus-production texture, a spoken panicked voice, and the
twist lands on the final word.

## How it works

`main.py` is a standard-library-only Python program. It writes the fixed
line to `/output/entry.txt` (or to `$OUTPUT_DIR/entry.txt` when that
variable is set). It reads no files, uses no network, and produces the
same bytes on every run.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Verify it

```sh
OUTPUT_DIR=/tmp/out1 python3 main.py
OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt   # byte-identical, deterministic
python3 -c "t = open('/tmp/out1/entry.txt', encoding='utf-8').read(); print(len(t), 'chars'); assert 1 <= len(t) <= 140 and t.strip()"
```

## License

MIT — see [LICENSE](LICENSE).
