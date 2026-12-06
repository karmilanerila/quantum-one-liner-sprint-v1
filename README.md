# Quantum One-Liner Sprint

[![Quantum One-Liner Sprint](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![Rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/karmilanerila/quantum-one-liner-sprint-v1/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![Reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/karmilanerila/quantum-one-liner-sprint-v1/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

A one-line comedy entry for the [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676) on make.fun: something a quantum computer would say, about entanglement between two ordinary kitchen appliances and what happens next.

## Entry

> I entangled my toaster with the office kettle at 8:47. When the toast burned, the kettle boiled itself dry in sympathy. Facilities now bills them as one appliance.

## How it works

`main.py` writes exactly that one line (163 characters) to `entry.txt` in the
output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`). Deterministic,
standard library only, no network, no randomness.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/q-out python3 main.py
cat /tmp/q-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for the [Quantum One-Liner Sprint bounty](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?ref=h379tqrk).
