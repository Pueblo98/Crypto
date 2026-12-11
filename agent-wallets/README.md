# Who earns when an AI agent gets a wallet?

**A 12-slide cryptography seminar with a 9½-minute script, a public Base data analysis and a reproducible agent-economy simulation.**

[Open the PowerPoint](presentation/agent-wallets.pptx) · [Open the slide PDF](presentation/agent-wallets.pdf) · [Read the speaker script and Q&A](docs/speaker-script.md)

## What the class can say

Five receipt-linked purchases from one monitoring service show that software can pay for a digital service at half-cent prices. In a separate sample of **880** Base authorization calls submitted by listed Coinbase relayers, the median request was **0.005386 USDC**. The intended recipient with the largest requested value accounted for **56.6%**. The archive omits execution receipts, so this figure describes amounts requested. Public addresses do not tell us who ultimately owns a business.

In the base-case simulation, 100 agents earn **$44.30** over 30 model days. Existing manual suppliers lose **$34.35** in margin, leaving **$9.95** of additional producer income. The ten initially richest households receive about **70%** of agent profit when they own 70 agents and about **10%** when everyone owns one. The model shows how ownership could determine the distribution of gains. Actual agent owners’ prior wealth remains unmeasured. [Full analysis](docs/research.md)

## Materials

| If you need to… | Open |
|---|---|
| Present or change the slides | [Editable PowerPoint](presentation/agent-wallets.pptx) or [PDF](presentation/agent-wallets.pdf) |
| Rehearse or prepare for questions | [Timed speaker script](docs/speaker-script.md) |
| Understand the protocol, numbers, economics and limitations | [Research report](docs/research.md) |
| Compile or submit the written paper | [LaTeX source](paper/research-paper.tex) (same text as the research report; figures are read from `figures/`) |
| Reuse a figure or explain its axes | [Figure guide with all six PNG and SVG links](docs/figure-guide.md) |
| Check the hashes, sample selection, units and bibliography | [Data sources and dictionary](data/SOURCES.md) |
| Inspect individual records or compare scenarios | [On-chain call table](results/calls.csv), [payment results](results/payment_summary.csv), [simulation summary](results/simulation_summary.csv) |
| Explain the proposed live experiment | [Two-USDC purse protocol](docs/purse-experiment.md) and [offline rehearsal](scripts/purse.py) |

## Reproduce the analysis

Run from this directory. The payment and economy scripts use only Python’s standard library. The frozen inputs are included. Running the following commands regenerates the result CSVs and reconciles the fictional example without network access.

```bash
python3 scripts/payments.py
python3 scripts/simulate.py
python3 scripts/purse.py --closing 2.06
```

To regenerate the six PNG and SVG figures, run the following in a Python environment containing Matplotlib. Use `python3 -m pip install -r requirements.txt` in a virtual environment if needed. The supplied figures are ready to use.

```bash
python3 scripts/figures.py
```

The simulator measures 300 random 30-day paths for each of three market conditions and applies two ownership structures to each path. The file `results/simulation_runs.csv` therefore has 1,800 rows. Within each market and seed, the two ownership rows share the same transactions. Treat these observations as paired. Percentiles summarize variation across seeds within one scenario. The following two optional commands are for independent verification on a machine with network access.

```bash
python3 scripts/fetch_archive.py /tmp/wallets-pinned-sources
python3 scripts/verify_receipts.py --sample matched --limit 5 --output /tmp/base-receipt-audit.csv
```

`fetch_archive.py` retrieves the three pinned GitHub files and reconstructs the relayer list before checking their SHA-256 digests. It needs a new destination directory. `verify_receipts.py` makes only read-only Base JSON-RPC requests. Use `--sample monitor` to check the nominal USDC amount for the five monitor hashes or omit `--limit` to audit every row in the selected sample. RPC availability and rate limits affect live verification. The supplied research uses the source’s confirmation of the monitor examples and the archived inputs for the historical sample. The live RPC replay was unavailable during preparation.

The PowerPoint has editable text, tables, charts and embedded chart data, with a timed script and references in its speaker notes. The PDF contains the projected slides. To regenerate the PowerPoint with the local Codex presentation runtime and companion presentation skill, choose a new output file. `ARTIFACT_DEPENDENCIES` and `PRESENTATIONS_SKILL` can point to those installations. The delivered PPTX can be edited directly in presentation software without that runtime.

```bash
python3 presentation/make_slides.py /tmp/agent-wallets-rebuilt.pptx
```

The project treats a funded experiment as a proposal pending instructor approval. The ledger in `data/illustrative_purse.csv` contains invented transactions to show how to account for a refund, external compute and the owner’s time.
