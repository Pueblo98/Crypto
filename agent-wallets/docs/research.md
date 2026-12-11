# Who Earns When an AI Agent Gets a Wallet?

### Evidence from x402 payments on Base and a simulated agent economy

**Research paper** · Blockchain and Cryptocurrency, IE University, Fall 2026 · Professor Gael Sánchez Smith

**Group members:** *add names*

**Submitted:** 13 December 2026 · **Word count:** 2,881 (abstract to conclusion, including tables and figure captions; excluding this title block, references and appendices)

---

## Abstract

AI agents can now hold stablecoin wallets and pay for single API calls. We ask who earns from those payments and whether the gains flow to people who are already wealthy. We combine five seller-receipted purchases, 880 USDC authorization calls submitted by Coinbase relayers on Base, and a 30-day simulation of 100 agents under two ownership structures. The median requested payment was 0.005386 USDC, and one address was due 56.6% of the requested value. In the model, agents earn $44.30, but $34.35 of that replaces margin lost by manual suppliers, and buyers gain the most ($64.07). Who receives the profit depends on who owns the agents, which public data cannot yet reveal.

## 1. Introduction

A software client can now buy one API response for half a cent, paying in USDC from a wallet it controls within limits set by its owner. Coinbase introduced the x402 payment protocol in May 2025 and its Agentic Wallets product in February 2026. Amazon Web Services made agent payments generally available in August 2026 (Amazon Web Services, 2026; Coinbase, 2025, 2026). A course reading lists agentic payments among eight areas where AI and crypto converge (Ndinga, 2026). Spending half a cent and earning it are different matters, however. Who supplied the answer? What did it cost to produce? Could the buyer have bought it elsewhere? The answers determine whether automated payments create income or move it between people.

This paper asks **who earns when an AI agent gets a wallet?** We divide the question into three parts:

1. Can software pay for a service, and how large are the payments?
2. Who receives the money on-chain?
3. How much agent profit is new income, and does it flow to households that are already wealthy?

The topic combines two areas from the brief, AI agentic payments and the effect of cryptocurrency on wealth inequality. Section 2 explains how an agent pays. Section 3 reviews related research and course concepts. Section 4 describes the data and model. Section 5 reports results, Section 6 discusses implications, Section 7 sets out limitations and Section 8 concludes.

## 2. How an agent pays

**Wallet, key and token.** Whoever holds a private key controls the funds, which Session 5 called the essence of blockchain (Sánchez Smith, 2026b, slide 27). Agent wallets split that control. In Coinbase's design, signing keys sit outside the language model, and the owner sets per-session and per-transaction spending caps (Coinbase, n.d.). The money is USDC. It is a *token* issued by a smart contract, unlike the chain's native cryptocurrency, which pays network fees (Sánchez Smith, 2026d, slides 6–7). USDC is a fiat-collateralised stablecoin, so its stability depends on a third-party custodian of reserves (Sánchez Smith, 2026d, slide 15).

**The x402 exchange.** When a client requests a paid resource, the server replies with HTTP `402 Payment Required`. A header names the accepted scheme, price, network and recipient. If the terms fit its budget, the client's wallet signs an authorization and the client retries with that payload. A facilitator verifies and settles the payment. The server then returns the resource with a settlement response (x402, n.d.). The HTTP response and the token transfer are separate records. A successful transfer says nothing about the quality of the answer.

![Sequence diagram of the client, seller and facilitator exchanging a price, authorization and receipt.](../figures/01-x402-payment.png)

*Figure 1. The x402 exchange between client, seller and facilitator.*

**The cryptography.** In the EIP-3009 form studied here, the payer signs typed data. The data contain the sender, recipient, amount, a validity window and a random 32-byte nonce. The signing domain binds the message to one chain and token contract (Bloemen et al., 2017; Kim et al., 2020). The token contract checks the signature, the time window and whether the nonce has been used. A relayer can submit the signed authorization and pay the network fee, so the address sending the transaction can differ from the payer. A valid signature proves that a key authorized the payment. It cannot show whether a person or a model chose to buy.

**Why Base.** Layer 2s are separate chains that extend Ethereum and inherit its security guarantees (Ethereum.org, 2026). Base is a Layer 2 built on the OP Stack, and its fees are typically a fraction of a cent (Base, n.d.-a, n.d.-b). Without fees that low, half-cent prices would not be viable. Session 11 presented scaling as a trade-off within the blockchain trilemma. Scaling happens off-chain, through sidechains, Layer 2s and centralised providers (Sánchez Smith, 2026c, slides 10–12). Base's own documentation lists its batch sender, output proposer and challenger as accounts managed by Coinbase Technologies (Base, n.d.-b).

## 3. Related research and course framework

**Measurement.** Ling et al. (2026) studied 136,708,672 x402 settlements on Base between 17 September 2025 and 23 June 2026, worth $44.12 million gross. They classified 21.20% of settlements by count as fictitious (self-payments or closed loops) and 63.78% as internal to linked address clusters, leaving 15.02% unattributed. Internal settlement can be legitimate platform activity. The authors also caution that shared funding alone does not prove single control. Even so, their figures warn against reading x402 volume as independent demand.

**New and displaced tasks.** Acemoglu and Restrepo (2019) show that automation displaces labour from existing tasks while creating new ones. Our model separates those two flows.

**Distribution.** Session 7 discussed Bindseil and Schaaf's (2024) argument that Bitcoin's price gains are redistributive. Because Bitcoin does not raise productive capacity, early holders gain at the expense of latecomers and non-holders (Sánchez Smith, 2026a, slides 57–58). Agents that sell services offer a useful contrast. Their output can be new, so their profit need not come from someone else. Whether it does is an empirical question, which our model makes explicit. Ownership also matters. In 2026 Q2, US households in the top wealth decile held about 88.1% of corporate equities and mutual fund shares. The top 1% held 50.9% and the 90th–99th percentiles 37.2% (Board of Governors of the Federal Reserve System, 2026). Those figures motivate asking who will own agents, but they describe one asset class in one country, not agent ownership.

**Ideology.** The cypherpunks set out to build anonymous systems with "digital signatures, and with electronic money" (Hughes, 1993; see also May, 1988; Sánchez Smith, 2026e, slides 8–9). Session 3 also noted that most early digital-money projects failed because they were centralised (Sánchez Smith, 2026e, slide 66). x402 keeps the signatures but runs through identifiable intermediaries, a tension Section 6 returns to.

## 4. Data and method

### 4.1 On-chain evidence

**Receipt-linked purchases.** We recorded all five rows of vet402's "Latest settled transactions" table, timestamped 7 December 2026 at 12:02 UTC (vet402, 2026). Each row names a seller's endpoint and the Base transaction hash that the seller returned (Table 1). vet402 states that it re-read each transfer on-chain. We did not replay them ourselves. A monitoring service made these purchases deliberately to test the endpoints, so they establish feasibility, not what ordinary customers buy.

*Table 1. Purchases displayed by the vet402 monitor*

| Endpoint | Amount displayed | Base transaction |
|---|---:|---|
| Jungbub search | $0.010 | [`0x8944dc…1afbbe`](https://basescan.org/tx/0x8944dc952f832e0c230016e9df6de5dee173342dfb96b459f9d0e2a2671afbbe) |
| ClawdMkt page metadata | $0.010 | [`0x81c0b2…1d8287`](https://basescan.org/tx/0x81c0b2f9034d9b4f3a6c086a3b07b9b2a0cd2cdb86c7eeef976c8d358c1d8287) |
| PubChem property lookup | $0.005 | [`0x6d5f0b…5c7a96`](https://basescan.org/tx/0x6d5f0be80dd7d0be5c94867a25da224663b99afdedd489dad90f6afbe05c7a96) |
| GitHub Actions cost check | $0.005 | [`0x97475b…8ddeee`](https://basescan.org/tx/0x97475bb6b44e21b8ad8e5e41e8551ed49d5f1ac0b865f4d9d70220000e8ddeee) |
| BaltiCheck search | $0.005 | [`0x1e8251…096135`](https://basescan.org/tx/0x1e82512d1d0246e91c7a6a2af3d198cf87520bd006d9b2c4e8e3877e53096135) |

**Historical block samples.** We used all three transaction-level archives in the pinned x402-census release (savecharlie, 2026). Each covers about 24 hours, ending on 23 August, 4 September and 25 September 2026. The sampler selected 140, 180 and 150 blocks from a 43,200-block window. It extracted direct calls to native USDC on Base (Circle, n.d.) using `transferWithAuthorization` or `receiveWithAuthorization`, then decoded the payer, payee and amount from calldata. The archives omit receipt status and Transfer logs. We therefore call each row an *authorization call* and report requested, not settled, amounts.

**Relayer filter.** We kept calls whose transaction sender matched one of 40 Base addresses that x402scan lists for the Coinbase facilitator (Merit Systems, 2026). This left 880 of 979 candidate calls, worth 30.168768 USDC requested. They came from 192 payer addresses, went to 71 payee addresses and were submitted by 20 relayers. The filter excludes other facilitators, and a listed relayer could serve other traffic. Appendix A gives the per-window counts.

### 4.2 Simulated agent economy

A client wants a small unit of digital work, such as a data lookup. A manual provider charges $0.08 and uses $0.05 of resources. An agent supplies an equivalent result for $0.04. Its variable cost is $0.015 per job, plus $0.01 per agent per day including idle days. A customer who values the result at $0.12 switches from the manual provider to the agent. A customer who values it at $0.05 buys for the first time. These two cases separate displaced work from new output.

Each day 160 potential requests arrive, valued at $0.02 (35%), $0.05 (40%) or $0.12 (25%). One hundred agents each serve one request a day, and manual supply is unlimited. The agents belong to 100 households. The ten richest start with $100 each and the other 90 with $10. In the *equal* case each household owns one agent. In the *concentrated* case each of the top ten owns seven, and 30 of the other 90 own one each. Buyers and manual providers are outside these households. We ran 300 random 30-day paths for each market condition, holding demand identical across ownership cases. Industry profit is

$$
\Pi_A = (p_A-c_A)Q_A - fNT,
$$

where $p_A$ is the price, $c_A$ the variable cost, $Q_A$ the number of completed agent jobs, $f$ the cost per agent-day, $N$ the number of agents and $T$ the number of days. Total surplus is owner profit plus manual providers' margin plus buyer surplus (valuation minus price). All prices and valuations are our assumptions, not estimates. Appendix B lists every parameter.

## 5. Results

### 5.1 Most payments are tiny, but a few large requests carry most of the value

The median request was 0.005386 USDC, about half a US cent at par. The mean was 0.034283 USDC. The 657 requests below 0.01 USDC made up 74.7% of calls but only 9.1% of value. Six requests of at least 1 USDC made up 61.3% of value (Figure 2). The mean therefore overstates what a typical service collects per call.

![Share of calls and requested USDC in four size bands.](../figures/02-request-sizes.png)

*Figure 2. Share of calls and of requested USDC by request size.*

### 5.2 One address was due most of the requested value

The address beginning `0x68396b` appeared on only 33 calls (3.8%) but was due 17.084 USDC, or 56.6% of requested value. The busiest address, beginning `0xe90300`, appeared on 393 calls (44.7%) but was due 10.4% of value. The five largest recipients were due 83.4% of the total (Figure 3).

![The count leader and the value leader have very different shares.](../figures/03-recipient-concentration.png)

*Figure 3. The most frequent recipient and the largest recipient by value are different addresses.*

The concentration figure is sensitive to the sample. Including the 99 unmatched calls lowers the top share to 32.8%. Restricting to requests below 1 USDC lowers it to 27.0%. Across the three windows it ranges from 30.6% to 72.2%. No matched call paid an address from itself. Transfers between addresses under common control remain possible, and Ling et al. (2026) find such loops common.

### 5.3 Most agent profit replaces existing income

*Table 2. Base-case results, means over 300 runs of 30 days*

| Quantity | Value |
|---|---:|
| Jobs bought in the manual-only benchmark | 1,202 |
| Agent jobs when agents enter | 2,972 |
| of which newly purchased | 1,827 |
| of which switched from manual providers | 1,145 |
| Jobs still bought from manual providers | 57 |
| Agent revenue / variable cost / standby cost | $118.87 / $44.58 / $30.00 |
| Agent owners' profit | **+$44.30** |
| Change in manual providers' margin | **−$34.35** |
| Change in combined producer income | **+$9.95** |
| Change in buyer surplus | **+$64.07** |
| Change in total modelled surplus | **+$74.01** |

Owners earn $44.30, about $0.44 per agent over 30 days. Manual providers lose $34.35 of margin, so combined producer income rises by only $9.95. Buyers gain the most, from lower prices on existing purchases and from newly affordable ones (Figure 4). Unlike Bindseil and Schaaf's Bitcoin case, total surplus rises because new output is created. Even so, more than three-quarters of agent profit is offset by what incumbent suppliers lose.

![Modeled gains and losses for buyers, owners and manual providers.](../figures/04-income-and-surplus.png)

*Figure 4. Modelled gains and losses for buyers, agent owners and manual providers.*

### 5.4 Ownership decides who receives the profit

*Table 3. Share of the initially richest ten households*

| Ownership | Share of agent profit | Wealth share at start | Wealth share after 30 days |
|---|---:|---:|---:|
| One agent each | 10.01% | 52.63% | 51.66% |
| Top ten own 70 agents | 70.01% | 52.63% | 53.03% |

With one agent each, the top ten receive $4.43 in cash. Yet their wealth share falls, because the other 90 households gain more relative to what they had. With concentrated ownership they receive $31.01 of the same $44.30, and their wealth share rises (Figure 5). Demand and dispatch are identical in the two cases, so only ownership differs. Every agent is equally productive in the model, so profit follows ownership by construction. Real differences in skill, reputation or entry costs could strengthen or weaken that link.

![Profit share and final wealth share for the initially richest ten households.](../figures/05-ownership-and-wealth.png)

*Figure 5. Profit share and closing wealth share of the initially richest ten households.*

### 5.5 Profit is fragile

At base prices each job contributes $0.025 toward standby costs of $1 a day for the industry. Break-even is therefore 40 jobs a day. With only 40 potential requests a day, fewer than 40 buyers value the service above its price, and the industry loses $10.51 on average. Raising the variable cost to $0.035 leaves $0.005 per job and a loss of $15.14 (Figure 6). Ownership cuts both ways. Under weak demand, concentrated owners absorb 70% of the loss, and their wealth share falls to 52.54%. The base-case 5th–95th percentile range of profit, $43.75 to $44.73, reflects only random variation within the model. Uncertainty about the assumptions is much larger.

![Profits turn negative with weak demand or higher variable cost.](../figures/06-profit-sensitivity.png)

*Figure 6. Agent profit turns negative with weak demand or a higher variable cost.*

## 6. Discussion: implications, challenges and opportunities

**Economic.** Headline agent profit overstates new income. In our base case, only $9.95 of the $44.30 is net new producer income. The rest replaces income that manual suppliers lose, and buyers capture the largest gain. Ling et al.'s (2026) finding that most x402 settlements are fictitious or internal adds a second warning: on-chain volume is a weak measure of income. There is also a real opportunity. Micro-pricing produced 1,827 purchases that customers would otherwise not have made, so cheap agent services can widen access to digital work.

**Technological.** The payment path is far less decentralised than the cypherpunk vision. USDC's stability rests on a fiat custodian. Session 9 noted that the US GENIUS Act requires stablecoin issuers to be able to seize, freeze or burn tokens when legally required (Sánchez Smith, 2026d, slide 26). On Base, Coinbase-managed accounts post batches and proposals. The facilitator is Coinbase, and the relayers we matched are on a Coinbase list. The trilemma trade-off is visible: fees are low partly because operation is centralised. That makes payments cheap, but it concentrates censorship power and operational risk in a few firms. Centralisation was also the weakness that sank earlier digital cash (Sánchez Smith, 2026e, slide 66). Signatures authenticate keys, not intentions, so liability for a bad purchase by an agent remains unclear.

**Societal.** Owning an agent is a form of owning capital. If agents are owned the way corporate equity is, their profits will flow to the households that already hold most of that equity. If ownership is spread widely, the same technology narrows wealth shares. Access to wallets, entry costs, and cooperative or employee ownership of agent services therefore matter more for distribution than the payment protocol does. This extends Session 7's debate over whether crypto creates wealth or only redistributes it.

## 7. Limitations

Our on-chain evidence records requested amounts. Settlement would require receipts and Transfer logs. An address is not an owner. One entity can control many addresses, and one pooled address can serve many sellers. The sample covers one facilitator's relayers, three windows of about 24 hours and direct calls only, and its windows are sampled at different rates. The five receipts are a monitor's test purchases, verified by vet402 rather than by us. No on-chain record shows whether a person or a model chose to buy. The model is a partial-equilibrium exercise with assumed prices and valuations. It holds quality fixed, gives every agent equal productivity, and ignores how displaced suppliers use their time. Its percentile ranges reflect simulation randomness only. Finally, we could not observe owners' prior wealth, so the ownership result is a mechanism, not a measurement.

## 8. Conclusion and recommendations

The evidence establishes that software can pay for services at half-cent prices. It does not establish how much new commercial income results, nor how wealthy the recipients were. In our model, buyers gain the most, and agent owners earn a modest profit that mostly replaces suppliers' margins. That profit follows ownership. Our answer is therefore conditional. An AI agent's wallet enriches whoever owns the agent. Whether that means the already wealthy depends on how ownership is distributed, not on the payment technology.

We make four recommendations:

1. **Researchers** measuring agent commerce should report settled transfers and exclude self-payments and internal flows. They should also cover several facilitators and dates before treating volume as income.
2. **A follow-up study** should link consenting merchants' costs and independent sales to their owners' prior wealth, to test the distributional claim directly.
3. **Platforms and policymakers** seeking broad benefits should lower the cost of owning and operating an agent, not only the cost of paying with one.
4. **Our proposed two-USDC trial** (Appendix C) would test one service's unit economics with independent customers.

---

## References

Acemoglu, D., & Restrepo, P. (2019). Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives, 33*(2), 3–30. https://doi.org/10.1257/jep.33.2.3

Amazon Web Services. (2026, August 18). *AgentCore payments is now generally available in Amazon Bedrock AgentCore*. https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/

Base. (n.d.-a). *Base documentation*. Retrieved December 11, 2026, from https://docs.base.org/

Base. (n.d.-b). *Base contracts*. Retrieved December 11, 2026, from https://docs.base.org/base-chain/network-information/base-contracts

Bindseil, U., & Schaaf, J. (2024). *The distributional consequences of Bitcoin* [Working paper, version of October 12, 2024]. SSRN.

Bloemen, R., Logvinov, L., & Evans, J. (2017). *EIP-712: Typed structured data hashing and signing* [Ethereum Improvement Proposal]. https://eips.ethereum.org/EIPS/eip-712

Board of Governors of the Federal Reserve System. (2026). *Distributional financial accounts: Corporate equities and mutual fund shares by wealth percentile, 2026 Q2* [Data set]. Federal Reserve Bank of St. Louis (FRED). https://fred.stlouisfed.org/release/tables?eid=813804&rid=453

Circle. (n.d.). *USDC on Base*. Retrieved December 8, 2026, from https://www.circle.com/multi-chain-usdc/base

Coinbase. (n.d.). *Agentic Wallets* [Product page]. Retrieved December 8, 2026, from https://www.coinbase.com/developer-platform/products/agentic-wallets

Coinbase. (2025, May 6). *Introducing x402: A new standard for internet-native payments*. https://www.coinbase.com/developer-platform/discover/launches/x402

Coinbase. (2026, February 11). *Introducing Agentic Wallets: Give your agents the power of autonomy*. https://www.coinbase.com/developer-platform/discover/launches/agentic-wallets

Ethereum.org. (2026). *What is layer 2?* Retrieved December 11, 2026, from https://ethereum.org/layer-2/learn/

Hughes, E. (1993). *A cypherpunk's manifesto*. Session 3 reading, Blockchain and Cryptocurrency, IE University.

Kim, P. J., Britz, K., & Knott, D. (2020). *ERC-3009: Transfer with authorization* [Ethereum Improvement Proposal, draft]. https://eips.ethereum.org/EIPS/eip-3009

Ling, S., Zhou, Y., Wu, L., & Wang, C. (2026). *How agentic is agentic commerce? A population-scale measurement of x402 adoption and authenticity* (arXiv:2607.12575). arXiv. https://arxiv.org/abs/2607.12575

May, T. C. (1988). *The crypto anarchist manifesto*. Session 3 reading, Blockchain and Cryptocurrency, IE University.

Merit Systems. (2026). *x402scan: Coinbase facilitator registry* [Source code, commit 131a5d3]. GitHub. https://github.com/Merit-Systems/x402scan/blob/131a5d3ca9f71f145b6da4a40334c0b52544194c/packages/external/facilitators/src/facilitators/coinbase.ts

Ndinga, E. (2026, September 2). *How AI and crypto are converging: Eight use cases for allocators*. 21Shares. https://www.21shares.com/en-eu/insights/ai-crypto-convergence-use-cases

Sánchez Smith, G. (2026a). *Bitcoin and macro* [Lecture 7 slides]. Blockchain and Cryptocurrency, IE University.

Sánchez Smith, G. (2026b). *Recap and practicum* [Lecture 5 slides]. Blockchain and Cryptocurrency, IE University.

Sánchez Smith, G. (2026c). *Scaling blockchain* [Lecture 11 slides]. Blockchain and Cryptocurrency, IE University.

Sánchez Smith, G. (2026d). *Tokenization* [Lecture 9 slides]. Blockchain and Cryptocurrency, IE University.

Sánchez Smith, G. (2026e). *The world of cypherpunks* [Lecture 3 slides]. Blockchain and Cryptocurrency, IE University.

savecharlie. (2026). *x402-census* [Source code and data, commit 6c9aaf7]. GitHub. https://github.com/savecharlie/x402-census/tree/6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87

vet402. (2026). *Impact: Latest settled transactions* [Web page, captured December 7, 2026]. https://vet402.com/impact

x402. (n.d.). *HTTP 402*. x402 documentation. Retrieved December 11, 2026, from https://docs.x402.org/core-concepts/http-402

---

## Appendix A. Sample windows

| Approximate UTC window | Blocks selected | Candidate calls | Matched calls | Requested USDC (matched) |
|---|---:|---:|---:|---:|
| 22–23 Aug 2026 | 140 | 364 | 324 | 13.921907 |
| 3–4 Sep 2026 | 180 | 386 | 344 | 5.354023 |
| 24–25 Sep 2026 | 150 | 229 | 212 | 10.892838 |
| **Pooled** | **470** | **979** | **880** | **30.168768** |

Each archive samples blocks across successive equal-width intervals of a 43,200-block window. Empty or failed block reads leave no rows. We use the recorded block counts without extrapolating to daily or market totals. Because the sampling fractions differ, the three windows carry different weights in the pooled result. Matching counts a relayer only from its first recorded transaction date, and each unique direct-call hash is counted once. Exact first and last timestamps are in [`results/sample_windows.csv`](../results/sample_windows.csv).

## Appendix B. Model parameters

| Input | Base-case assumption |
|---|---|
| Market horizon | 30 days, 160 potential requests a day, 100 agents |
| Customer valuation | $0.02 with probability 35%, $0.05 with 40%, $0.12 with 25% |
| Agent supply | One slot per agent per day. Requests arrive in random value order. Eligible buyers take the cheaper available service. |
| Manual fallback | Unlimited at $0.08, marginal resource cost $0.05 |
| Agent costs | $0.015 per fulfilled job plus $0.01 per agent per day, including idle days |
| Households | 100. The ten initially richest start with $100 each, the other 90 with $10 each. Agents are already in place. |
| Ownership cases | One agent per household, or seven per top-ten household and one each for 30 of the other 90 (60 own none) |
| Outside groups | Buyers and incumbent manual providers are not among the 100 households. Owners keep all 30-day operating profit or absorb the loss. |
| Sensitivity cases | Weak demand: 40 potential requests a day. Higher running cost: $0.035 per job. |
| Repetitions | 300 seeds (40,200–40,499) per market. Demand and dispatch are identical across ownership cases, so results are paired. |

Operating costs are treated as real opportunity costs with competitive input supply, so input suppliers earn no rents in the model. Household wealth evolves as $W_{i,30}=W_{i,0}+\Pi_i$, where $\Pi_i$ is the household's retained agent profit. Stakes are not bought, sold or revalued during the 30 days.

## Appendix C. Data, code and the proposed experiment

All inputs were frozen on 8 December 2026, with SHA-256 digests in [`data/raw/SHA256SUMS`](../data/raw/SHA256SUMS). Sources and a data dictionary are in [`data/SOURCES.md`](../data/SOURCES.md). Running `python3 scripts/payments.py` and `python3 scripts/simulate.py` from the project folder regenerates every result table without network access. Row-level calls are in [`results/calls.csv`](../results/calls.csv), and full transaction hashes for Table 1 are in [`data/raw/receipt_examples.csv`](../data/raw/receipt_examples.csv).

The proposed live test funds a dedicated purse with 2 USDC for 48 hours. It sells a CSV quality report for 0.10 USDC to independent buyers and reconciles cash and economic profit, including the owner's time. It awaits instructor approval, and no wallet has been funded. The protocol and an offline ledger rehearsal are in [`purse-experiment.md`](purse-experiment.md).
