# Sources, scope and data dictionary

The project freezes the public evidence examined on December 8, 2026. `raw/SHA256SUMS` records the bytes used by the analysis. Rebuilding the package from these inputs requires no API key or network connection. Public wallet addresses serve as pseudonymous identifiers.

## Block records

- **Original data.** The three gzip archives are byte-for-byte copies of all three per-call samples in `savecharlie/x402-census` at commit `6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87`. The publisher dedicates the measurements to the public domain under CC0. We retrieved the original binary contents using GitHub’s repository file service and checked the compressed bytes. The sample dates are file labels for windows spanning the preceding approximately 24 hours. [Files at the pinned revision](https://github.com/savecharlie/x402-census/tree/6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87/samples) · [Collection method](https://github.com/savecharlie/x402-census/blob/6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87/x402_census.py)
- **Network and contract.** Base mainnet, chain ID 8453, native USDC `0x833589fcd6edb6e08f4c7c32d4f71b54bda02913`, six decimals. Recorded `sel` values come from direct calls of the EIP-3009 authorization family. Each archived `payments` entry describes transaction calldata. A transaction can enter a block and revert. [Circle USDC contract addresses](https://developers.circle.com/stablecoins/usdc-contract-addresses) · [EIP-3009](https://eips.ethereum.org/EIPS/eip-3009)
- **Facilitator cross-check.** We extracted the factual address and first transaction date pairs from the `[Network.BASE]` section of x402scan’s Coinbase configuration at commit `131a5d3ca9f71f145b6da4a40334c0b52544194c`. Exact matches use a normalized hex address and require the first transaction date to precede or equal the call’s UTC date. The list includes deprecated historical addresses. `raw/coinbase_base_relayers.csv` has 40 pairs. The match sorts calls by the relayer’s attribution, irrespective of where either end user keeps their wallet. [Pinned x402scan file](https://github.com/Merit-Systems/x402scan/blob/131a5d3ca9f71f145b6da4a40334c0b52544194c/packages/external/facilitators/src/facilitators/coinbase.ts)
- **Execution status.** Sample inputs omit the receipt, token logs and HTTP response. The empirical charts describe intended amounts and addresses. Use the independent read-only auditing script to compare `status` and native-USDC `Transfer` events if an archive-capable Base RPC is available. It checks chain ID, transaction hash, block, relayer, token contract, payer, payee and amount for matched calls. A missing receipt is marked unavailable. An event match confirms a token movement and still leaves the HTTP exchange and beneficial ownership unresolved. [Audit script](../scripts/verify_receipts.py)

| Field in `results/calls.csv` | Meaning |
|---|---|
| `window_end`, `utc`, `block` | Archive label, row timestamp in UTC and Base block height |
| `tx_hash` | Unique direct-call transaction hash. Append to `https://basescan.org/tx/` to inspect. |
| `relayer` | Outer transaction sender that submitted the signed call |
| `payer`, `payee` | Authorizer and requested recipient, both decoded from calldata |
| `selector` | First four calldata bytes identifying the called contract method |
| `requested_usdc` | Nominal native USDC amount requested, in decimal token units |
| `coinbase_match` | `True` for a match to the historical registry |

## Receipt-linked service examples

`raw/receipt_examples.csv` transcribes the five visible rows of the source’s “Latest settled transactions” table captured for this project. The display showed December 7, 2026 at 12:02 UTC for all five. We followed each seller-receipt link to retain its full BaseScan hash. Vet402 reports independently re-reading the transfers. The CSV preserves the USD amount as displayed, the endpoint text and the attribution to the seller’s receipt. The live page rolls forward, so use the frozen hashes for a stable reference. The monitor paid to test these endpoints. Count and sum only the five displayed records, separately from the historical archive. The packaged analysis did not independently verify them through a Base node. [vet402 table and methods](https://vet402.com/impact) · [Description of measurement levels](https://vet402.com/llms.txt)

## Household assets and published studies

- `raw/us_equity_ownership.csv` transcribes the 2026 Q2 shares from the Federal Reserve’s quarterly US Distributional Financial Accounts. The selected asset class is *corporate equities and mutual fund shares*, and groups are ranked by household wealth. We used the rounded group percentages as published. They sum to 100.1% because of rounding. Top decile = 50.9% + 37.2% = 88.1%. This file does not describe crypto ownership. [FRED release table](https://fred.stlouisfed.org/release/tables?eid=813804&rid=453) · [DFA methodology and group definitions](https://www.federalreserve.gov/releases/z1/dataviz/dfa/)
- Ling, Zhou, Wu and Wang, *How Agentic Is Agentic Commerce?* (arXiv preprint, July 2026). We cite the authors’ Base results from §§3.1 and 4.2 and their scope cautions in §6.1. Their 280-day dataset and their address-clustering results are published benchmarks. Our scripts analyze a different sample. [Paper](https://arxiv.org/html/2607.12575v1)
- Valerie Laturnus, *Agentic Commerce and the Economics of Machine-to-Machine Payments* (working paper, October 2026). Cross-protocol evidence on services, prices and limits of account attribution. [Paper](https://durham-repository.worktribe.com/output/6120178)
- Daron Acemoglu and Pascual Restrepo, *Automation and New Tasks* (Journal of Economic Perspectives, 2019). Economic framework for displacement and new tasks. [Peer-reviewed paper](https://www.aeaweb.org/articles?id=10.1257/jep.33.2.3)

## Product and protocol sources

- May 6, 2025, launch of x402 and payment use cases. [Coinbase](https://www.coinbase.com/developer-platform/discover/launches/x402)
- October 23, 2025, Payments MCP, an earlier wallet and payment integration. [Coinbase](https://www.coinbase.com/developer-platform/discover/launches/payments-mcp)
- February 11, 2026, named Agentic Wallets release, plus product specifications on key isolation and limits. [Launch announcement](https://www.coinbase.com/ru/developer-platform/discover/launches/agentic-wallets) · [Product](https://www.coinbase.com/developer-platform/products/agentic-wallets)
- May 7 and August 18, 2026, preview and general availability of AWS AgentCore Payments. [AWS preview](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/) · [AWS launch](https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/)
- x402 v2 messages and EVM authorization details. [x402 HTTP headers](https://docs.x402.org/core-concepts/http-402) · [Exact payment scheme](https://docs.x402.org/schemes/exact) · [EIP-712](https://eips.ethereum.org/EIPS/eip-712) · [EIP-3009](https://eips.ethereum.org/EIPS/eip-3009)

## Model and illustration

All model prices, costs, valuations, capacities and ownership rules are author assumptions. The simulation makes no statistical fit to the Base sample. `illustrative_purse.csv` is a fictional rehearsal ledger. Neither source contributes rows to a measured-payment table. The cover in `presentation/cover.jpg` is a conceptual illustration made with the built-in ImageGen tool. Its prompt asked for an editorial still life of a steel two-finger gripper placing a plain copper coin in a dark-teal purse on a warm ivory background. All analytical figures come from the supplied plotting script.
