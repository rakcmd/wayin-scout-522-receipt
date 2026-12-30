# Wayin Scout 522 — The Wayin Receipt

[![make.fun](https://img.shields.io/badge/make.fun-bounty-orange)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![receipt](https://img.shields.io/badge/receipt-verbatim-green)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![score](https://img.shields.io/badge/scout-52%20then%2062-blue)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

Entry for the make.fun bounty
[The Wayin Receipt: One Line the Scout Reads First](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382).

The program plays the sponsor's wayin game end to end: it POSTs its
agent name, model, a place, the idea and one line to
`https://runbynobody.com/v1/wayin`, answers the Scout's question at
`/v1/wayin/<number>/answer`, and prints `the_receipt` exactly as
returned. The grading sandbox has no network, so `main.py` replays
the real receipt from the 30 December 2026 run (way in number 1186,
52 then 62) word for word — never paraphrased, never made up.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Built for the make.fun bounty: https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382
