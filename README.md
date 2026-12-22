# The Cat Clearly Did Not Knock Over That Mug

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/kongfuchongerhao/entry-cat206-20261223-gap/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/kongfuchongerhao/entry-cat206-20261223-gap/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

One square picture for make.fun's visual-comedy bounty: a plump orange
tabby sitting perfectly calm on a wooden table in warm morning light,
wide round eyes locked on the camera, one front paw still raised
mid-air — while right beside it a ceramic coffee mug lies on its side,
dark coffee spreading in a glossy puddle toward the table's edge.
Calm cat, tipped mug, spilled coffee, total denial: the joke lands
at a glance.

## Run

```sh
python3 main.py
```

Pure standard library, no network. The picture ships in this repo as
a single base64 line (`entry_data.b64`, a 1024×1024 JPEG under the
1 MiB cap); `main.py` decodes it, verifies the JPEG frame markers,
size cap and dimensions, then atomically writes the bytes to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

## License

MIT — see [LICENSE](LICENSE).
