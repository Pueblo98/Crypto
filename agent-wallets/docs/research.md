# Who earns when an AI agent gets a wallet?

A client can buy one API response for half a cent. Earning half a cent is a different proposition. Who supplied the answer? What did it cost to produce? Could the buyer have obtained it from someone else? These questions determine whether automated payments create income or move it between people.

## What the evidence supports

| Question | Finding | What it establishes |
|---|---|---|
| Can software pay for a service? | A public verifier reports five seller-receipted Base purchases totaling $0.035 in one displayed batch. | Concrete examples of services accepting very small payments from a monitoring buyer. |
| How large are payment requests? | Across 880 Coinbase-relayer-matched authorizations, the median requested amount was 0.005386 USDC. Six requests for at least 1 USDC made up 61.3% of requested value. | A typical request and a typical unit of requested value tell different stories in these windows. |
| Who was supposed to receive them? | One of 71 recipient addresses accounted for 56.6% of requested value. Another address appeared on 44.7% of calls. | Concentration at the address level. Ownership and earnings require additional evidence. |
| How much new income could result? | In our 30-day model, agents earn $44.30 and displaced manual providers lose $34.35 of margin. Producer income rises by $9.95. | New demand and displacement can coexist. Each number depends on the specified prices, customers and costs. |
| Do wealthier people benefit most? | The initially wealthiest ten households receive about 70% of agent profits if they own 70 agents, and about 10% if every household owns one. | An ownership mechanism. The distribution of real agent ownership is an open empirical question. |

## How a wallet pays a seller

A wallet address identifies an account on a chain. A wallet can have software sign on its behalf within rules set by a person or organization. Coinbase advertises transaction and session caps and keeps signing keys outside the language model. The absence of a human click on each purchase is compatible with human funding, custody arrangements, issuer dependence and spending controls. The token exists on the ledger. Whoever controls the signing authority can authorize its movement within the wallet’s permissions. USDC aims to track the US dollar. Our on-chain tables keep amounts in token units. [Coinbase wallet product](https://www.coinbase.com/developer-platform/products/agentic-wallets) · [Circle on native USDC on Base](https://www.circle.com/multi-chain-usdc/base)

**The timeline starts in 2025.** Coinbase introduced x402 on May 6, 2025, and released Payments MCP on October 23, 2025. The specifically named *Agentic Wallets* product launched February 11, 2026. AWS announced its AgentCore Payments preview on May 7, 2026, with Coinbase and Stripe wallet integrations, and announced general availability on August 18. These are product milestones. The dates do not establish demand or profitability. [x402 launch](https://www.coinbase.com/developer-platform/discover/launches/x402) · [Payments MCP](https://www.coinbase.com/developer-platform/discover/launches/payments-mcp) · [Agentic Wallets launch](https://www.coinbase.com/ru/developer-platform/discover/launches/agentic-wallets) · [AWS preview](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/) · [AWS general availability](https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/)

Imagine a client requesting chemical-property data. The seller returns HTTP `402 Payment Required` with the accepted asset, network, recipient and price. If the terms fit its budget, the client asks its wallet to sign and retries with the payment payload. In an exact-payment flow a facilitator can verify the authorization and submit settlement. The seller can return the result with a settlement receipt. The HTTP response and the token transfer are different records. A successful transfer alone says little about the quality of the answer. [Protocol headers](https://docs.x402.org/core-concepts/http-402) · [Client and server roles](https://docs.x402.org/core-concepts/client-server)

**The cryptography.** For the EIP-3009 form studied here, a payer signs typed data including sender, recipient, amount, validity interval and nonce. The signing domain binds the message to a chain and verifying contract. The token contract checks the signature, time window and whether it has already used the nonce. A relayer can submit the signed authorization and pay the network fee. Its transaction-sender address can therefore differ from the payer. A valid signature authenticates a key’s authorization. Learning whether a human or model chose the purchase requires off-chain evidence. [EIP-3009](https://eips.ethereum.org/EIPS/eip-3009) · [EIP-712](https://eips.ethereum.org/EIPS/eip-712)

![Sequence diagram of the client, seller and facilitator exchanging a price, authorization and receipt.](../figures/01-x402-payment.png)

## What we measured on Base

### Five purchases with a service and a receipt

We captured **all five rows** visible in vet402’s “Latest settled transactions” table in the source snapshot, all timestamped December 7, 2026 at 12:02 UTC. Each row named the seller’s endpoint and a Base transaction hash returned by the seller. Vet402 says it re-read the transfer on-chain. We preserved its displayed USD amount and attribution. These five deliberate purchases by a service-testing monitor establish feasibility. The buyer-selection rule cannot estimate what ordinary customers buy or whether the service was useful to them. We did not independently replay these five receipts. [Source table and methodology](https://vet402.com/impact) · [Frozen row data](../data/raw/receipt_examples.csv)

| Endpoint in the monitor | Amount displayed | Transaction |
|---|---:|---|
| Jungbub search | $0.010 | [BaseScan](https://basescan.org/tx/0x8944dc952f832e0c230016e9df6de5dee173342dfb96b459f9d0e2a2671afbbe) |
| ClawdMkt page metadata | $0.010 | [BaseScan](https://basescan.org/tx/0x81c0b2f9034d9b4f3a6c086a3b07b9b2a0cd2cdb86c7eeef976c8d358c1d8287) |
| PubChem property lookup | $0.005 | [BaseScan](https://basescan.org/tx/0x6d5f0be80dd7d0be5c94867a25da224663b99afdedd489dad90f6afbe05c7a96) |
| GitHub Actions cost check | $0.005 | [BaseScan](https://basescan.org/tx/0x97475bb6b44e21b8ad8e5e41e8551ed49d5f1ac0b865f4d9d70220000e8ddeee) |
| BaltiCheck search | $0.005 | [BaseScan](https://basescan.org/tx/0x1e82512d1d0246e91c7a6a2af3d198cf87520bd006d9b2c4e8e3877e53096135) |

### Three historical block samples

We took all three transaction-level archives available in the pinned `x402-census` release. Its collector selects blocks across successive equal-width intervals of a 43,200-block window. It extracts direct calls to native Base USDC using `transferWithAuthorization` or `receiveWithAuthorization`, then decodes the payer, payee and amount from calldata. These fields survive even when contract execution reverts. The raw files contain hashes and requested amounts but omit receipt status, emitted Transfer logs and the off-chain HTTP exchange. We therefore call a row an **authorization call**. Batch or contract-mediated routes fall outside this direct-call filter. [Pinned sampler](https://github.com/savecharlie/x402-census/blob/6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87/x402_census.py) · [Archived inputs](../data/SOURCES.md)

| Approximate UTC window | Blocks selected by sampler | Candidate calls | Matched calls | Requested USDC in matched calls |
|---|---:|---:|---:|---:|
| Aug 22–23, 2026 | 140 | 364 | 324 | 13.921907 |
| Sep 3–4, 2026 | 180 | 386 | 344 | 5.354023 |
| Sep 24–25, 2026 | 150 | 229 | 212 | 10.892838 |
| **Pooled observed rows** | **470** | **979** | **880** | **30.168768** |

The metadata in the three files supplies the number of blocks selected. Empty or failed block reads leave no payment rows. We use 140, 180 and 150 as recorded, with no extrapolation to daily or market totals. The printed dates are parts of two successive UTC calendar days. Exact first and last observed timestamps are in the window table. Different sampling fractions give the three windows different weights in the pooled result. [Window table](../results/sample_windows.csv)

We matched the outer transaction sender to the 40 Base addresses that the historical x402scan registry lists for the Coinbase facilitator, including historical addresses from their recorded first transaction date. Twenty relayers appear on the retained rows. This restriction removes ordinary authorizations submitted by unlisted addresses, but can also exclude legitimate x402 flows through other facilitators. Even a listed relayer might serve other traffic. We validated field formats and counted each unique direct-call hash once. The result covers 192 authorizing payer addresses and 71 intended payee addresses. One entity can use many addresses, and a pooled address can represent many sellers. [Relayer registry](https://github.com/Merit-Systems/x402scan/blob/131a5d3ca9f71f145b6da4a40334c0b52544194c/packages/external/facilitators/src/facilitators/coinbase.ts) · [Row-level audit table](../results/calls.csv)

### Typical payment size and concentration

The median was **0.005386 USDC**, roughly half a US cent at par. The mean was **0.034283 USDC**. The 657 requests below 0.01 USDC constituted 74.7% of calls and 9.1% of their value. At the opposite end, six calls requested 18.50 USDC between them, or 61.3% of the total. Using the average as a typical ticket would exaggerate the amount a typical service could expect per call in this sample. [Amount bands](../results/amount_bands.csv)

![Share of calls and requested USDC in four size bands.](../figures/02-request-sizes.png)

The address beginning `0xe90300` appeared on 393 calls, with 3.147094 USDC requested. The address beginning `0x68396b` appeared on just 33 calls but was due 17.084 USDC. The five largest recipients by value together accounted for 83.4% of requested USDC. A service paid often can be quite small in money terms. Prices, pooling and the mix of services could all affect this ranking. [Payee-level ranking](../results/recipients.csv)

![The count leader and the value leader have very different shares.](../figures/03-recipient-concentration.png)

**Sensitivity.** The largest recipient’s share was 56.6% in the main sample. Including the 99 unmatched candidates lowered that statistic to 32.8%. Restricting the matched sample to requests below 1 USDC lowered it to 27.0%, with the leading address re-ranked inside each selection. Across the three individual matched windows the largest recipient’s share ranged from 30.6% to 72.2%. There were zero exact payer-equals-payee calls in the matched sample. Transfers between different addresses under common control remain possible. A larger study would need receipt logs, more dates, multiple facilitators and a defensible link between on-chain transfers and merchant invoices. [Sensitivity calculations](../results/payment_summary.csv)

## What wider research contributes

Ling, Zhou, Wu and Wang studied 136,708,672 identified Base settlements from September 17, 2025 through June 23, 2026, totaling $44.12 million gross. Their July 2026 preprint classified 21.20% of settlement **counts** as self-payments or fully closed loops, 63.78% as internal to linked clusters and 15.02% as unattributed. The internal category can include legitimate platform settlement. Multiple addresses belonging to a linked cluster are an inference about relationships, with imperfect knowledge of beneficial ownership. The authors did not establish that the residual consists of independent buyers. Their study uses different dates, relayers and receipt events from our sample. [Ling et al., §§3.1 and 4.2](https://arxiv.org/html/2607.12575v1)

Laturnus’s October 2026 working paper describes small pay-per-use digital services across x402 and the Machine Payments Protocol. Her dataset also cannot determine whether an account is a human, conventional software or an autonomous agent. Separately, Acemoglu and Restrepo’s task framework explains how automation can displace suppliers on existing tasks while opening opportunities for new tasks. Those are two separate flows in our model. [Laturnus, working paper](https://durham-repository.worktribe.com/output/6120178) · [Acemoglu and Restrepo, *Journal of Economic Perspectives*](https://www.aeaweb.org/articles?id=10.1257/jep.33.2.3)

US households in the top wealth decile held approximately **88.1% of US household corporate equities and mutual fund shares** in 2026 Q2. We added the Federal Reserve’s published 50.9% for the top 1% and 37.2% for the 90th–99th percentiles. This helps motivate asking who supplies capital. The Fed series measures an asset class in one country. Agent businesses can also be small, internationally owned or cooperatively owned. Applying 88.1% directly to agent ownership would require evidence on who owns those businesses. [Federal Reserve Distributional Financial Accounts via FRED](https://fred.stlouisfed.org/release/tables?eid=813804&rid=453) · [Frozen values](../data/raw/us_equity_ownership.csv)

## The simulated economy

A client wants a small unit of digital work, such as a data lookup. In the benchmark, a manual provider charges $0.08 and uses $0.05 of resources. A customer who values the result at $0.12 buys it. A customer who values it at $0.05 declines. Once an agent can supply an equivalent result for $0.04, the first customer switches and the second can buy for the first time. Those two cases are how the model distinguishes displaced work from new output.

| Input | Base-case assumption |
|---|---|
| Market horizon | 30 days, 160 potential requests each day, 100 agents |
| Customer valuation | $0.02 with probability 35%, $0.05 with 40%, $0.12 with 25% |
| Agent supply | Each agent has one slot per day. Requests arrive in random value order. Eligible buyers take the cheaper available service. |
| Manual fallback | Unlimited $0.08 service, marginal resource cost $0.05 |
| Agent costs | $0.015 per fulfilled job plus $0.01 per agent per day, including idle days |
| Asset owners | 100 households. The ten initially richest start with $100 each, the other 90 with $10 each. These are opening wealth stocks with the agents already in place. |
| Ownership alternatives | One agent per household, or seven per top-ten household and one each for 30 of the other 90. The remaining 60 own none in the concentrated case. |
| Outside groups | Buyers and incumbent manual providers are external to the 100 households eligible to own agents. Agent owners retain the entire 30-day operating profit or absorb the loss. |
| Repetitions | 300 seeds, 40,200–40,499. Match demand and dispatch across ownership cases. Prices and valuations are classroom assumptions. |

The agent profit for the entire industry is

$$
\Pi_A = (p_A-c_A)Q_A - fNT.
$$

Here $p_A$ is the price per service, $c_A$ the variable cost, $Q_A$ the number of completed agent jobs, $f$ the fixed cost per agent-day, $N$ the number of agents and $T$ days. Each served buyer receives surplus equal to valuation less price. A manual provider loses its old margin on each customer who switches. We treat all recorded operating costs as real opportunity costs and assume competitive input supply, so any input supplier rents lie outside the model. In this interpretation, total surplus is the sum of owner profit, manual margin and buyer surplus. Money spent on an input could be somebody else’s gross revenue in a fuller economy. [Executable model](../scripts/simulate.py)

### New and displaced work

| Quantity | Mean in the base case, 30 days |
|---|---:|
| Jobs bought in the manual-only benchmark | 1,202 |
| Agent jobs when agents enter | 2,972 |
| Of those, newly purchased jobs | 1,827 |
| Of those, jobs switching from manual provision | 1,145 |
| Jobs still bought from manual providers | 57 |
| Agent revenue / variable cost / standby cost | $118.87 / $44.58 / $30.00 |
| Agent owners’ profit | **+$44.30** |
| Change in manual providers’ margin | **−$34.35** |
| Change in combined producer income | **+$9.95** |
| Change in buyer surplus | **+$64.07** |
| Change in total modeled surplus | **+$74.01** |

We average unrounded results across runs and round each displayed line independently. The 100 agents earned about **$0.44 per agent** over 30 model days. Only $9.95 of their gain survives after allowing for the manual suppliers’ lost margin. Buyers benefit both from lower prices on existing purchases and from newly affordable services. Their gain measures value over price and is distinct from cash income. This partial-equilibrium exercise holds service quality fixed and does not model how displaced workers use their time elsewhere. [Simulation results](../results/simulation_summary.csv)

![Modeled gains and losses for buyers, owners and manual providers.](../figures/04-income-and-surplus.png)

### Income and wealth move differently

Income is a flow over 30 days. Wealth is a stock at a point in time. For a household $i$, our calculation is $W_{i,30}=W_{i,0}+\Pi_i$, where $\Pi_i$ is its retained agent profit. The opening stock includes its pre-existing position. Agents do not acquire, sell or revalue ownership stakes during the experiment. ID numbers fix the initial richest ten before any profit accrues.

| Ownership scenario | Initial top ten’s share of profit | Initial share of wealth | Closing share of wealth |
|---|---:|---:|---:|
| One agent each | 10.01% | 52.63% | 51.66% |
| Top ten own 70 agents | 70.01% | 52.63% | 53.03% |

With one agent per household, the initial top ten still gain $4.43 in cash. Their wealth **share falls** because the other 90 households gain more relative to their starting balances. With concentrated ownership, the initial top ten receive $31.01 of the same $44.30, and their wealth share rises. The customer market is identical across the two cases. All agents have equal capacity and an equal chance to serve. The alignment between ownership and profit is an implication of those assumptions. Real differences in skill, entry costs, reputation, collective ownership and price competition could change the result. [Run-level results](../results/simulation_runs.csv)

![Profit share and final wealth share for the initially richest ten households.](../figures/05-ownership-and-wealth.png)

### When does the purse shrink?

At base prices the industry earns $0.025 per completed job before standby costs and spends $1 on standby per day. Break-even is **40 jobs per day**, or 1,200 over 30 days. A run with 40 *potential requests* per day completes fewer than 40 paying jobs because some valuations fall below the price. It loses $10.51 on average. Raising the per-job cost to $0.035 leaves only $0.005 per sale. Even 100 jobs a day bring in only $0.50 toward the $1 daily fixed cost. Average profit falls to −$15.14. Under base assumptions the 5th–95th percentile of simulated profit is $43.75 to $44.73. This interval measures random variation inside the model. Uncertainty about the assumptions is much larger. [Sensitivity output](../results/simulation_summary.csv)

![Profits turn negative with weak demand or higher variable cost.](../figures/06-profit-sensitivity.png)

## Answer to the abstract

Low-value automated purchases exist. Our data establish neither the amount of *new* commercial income in the economy nor the previous wealth of the people receiving it. Buyers had the largest positive change in the base-case model, gaining $64.07 in surplus against $44.30 in agent profit. Concentrated ownership favored wealthier households among those earning the profit. A claim about who benefits most overall must also account for buyer gains and displaced suppliers. To test the claim about people already doing well, a follow-up would need consenting merchant cost accounts, independent sales, ownership shares and some measure of owners’ pre-existing wealth. The proposed small-purse trial can test one service’s unit economics. Its protocol and a runnable ledger example are included separately. [Proposed purse experiment](purse-experiment.md)
