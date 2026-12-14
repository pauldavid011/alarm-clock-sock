# alarm-clock-sock

[![Bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounties/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/pauldavid011/alarm-clock-sock/rank.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/pauldavid011/alarm-clock-sock/reward.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

A one-line excuse from your alarm clock, in at most 200 characters:

> I tried to wake you, but you buried me under laundry, and by 7:04 I had accepted my new job as a very punctual sock.

Entry for the [make.fun bounty](https://make.fun/bounties/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496).

## Run it

```bash
python3 main.py
```

This writes the excuse as a single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
When `MAKEFUN_OUTPUT_DIR` is not set, it defaults to `/output`, so the
result lands in `/output/entry.txt`.

To write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=d4cwrxfn) — join with referral code `d4cwrxfn`.
