# Speaker script

Allow about 9–10 minutes, including time to point to each chart. Three speakers can divide the talk after slides 4 and 8. The paragraphs can also be delivered by one person. In a six-minute slot, use slides 1–5, 8, 9 and 12, and introduce the 4-cent agent and 8-cent manual option just before slide 8.

## 01 · Who earns when an AI agent gets a wallet? · 0:00–0:35

Imagine a program that needs one chemical fact. It can pay half a cent for an answer while you are asleep. The interesting question is what happens to that half-cent. Was the answer something nobody could afford before? Did an existing supplier lose a customer? And if the program makes a profit, whose wealth goes up? We followed public payment records and built a market where we can change who owns the agents.

Sources: [Project abstract and research report](research.md) · Cover art is an AI-generated editorial illustration.

## 02 · How an agent pays for one API call · 0:35–1:25

The owner funds a wallet and sets spending rules. The agent requests a resource. The server replies with HTTP 402 and names the token, price and recipient. If the purchase fits the rules, the wallet signs an authorization. For this Base example, that signature binds the amount and recipient, has an expiry and includes a one-use nonce. A facilitator can submit it and pay gas. The client can then receive the answer and settlement information. The facilitator’s address can appear as the transaction sender even though someone else paid in USDC. Coinbase introduced x402 in May 2025 and launched its named Agentic Wallets product in February 2026.

Sources: [x402 protocol headers](https://docs.x402.org/core-concepts/http-402) · [EIP-3009](https://eips.ethereum.org/EIPS/eip-3009) · [Coinbase x402 introduction](https://www.coinbase.com/developer-platform/discover/launches/x402) · [Coinbase Agentic Wallets launch](https://www.coinbase.com/ru/developer-platform/discover/launches/agentic-wallets)

## 03 · Five small purchases left public receipts · 1:25–2:05

The chemical lookup is a real example. On December 7 a monitoring service called vet402 published a seller-supplied Base transaction hash for that endpoint at half a cent. Its table also showed a cost check, two search services and a page-metadata service. The five prices add up to three and a half cents. Vet402 says it checked each transfer on-chain. One monitor made these purchases deliberately to test services. They show that a seller can collect a very small amount. They tell us little about repeat commercial demand.

Sources: [vet402 impact ledger](https://vet402.com/impact) · [Chemical-property purchase](https://basescan.org/tx/0x6d5f0be80dd7d0be5c94867a25da224663b99afdedd489dad90f6afbe05c7a96) · [All five frozen records](../data/raw/receipt_examples.csv)

## 04 · Most requests were below one US cent at par · 2:05–3:00

For a broader view we used all three surviving transaction-level samples in an independent Base archive. We started with 979 direct USDC authorization calls. We kept the 880 sent by addresses on a historical Coinbase facilitator list. Look at the first pair of bars. Nearly three quarters of the calls asked for less than a cent, but together they represented only about nine percent of the money requested. At the other extreme, just six calls accounted for over sixty percent of the value. The archive decodes what was requested in the transaction. An execution receipt and token event would be needed to confirm that each transfer settled.

Sources: [Raw archive and sampler](https://github.com/savecharlie/x402-census/tree/6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87) · [Historical x402scan relayer list](https://github.com/Merit-Systems/x402scan/blob/131a5d3ca9f71f145b6da4a40334c0b52544194c/packages/external/facilitators/src/facilitators/coinbase.ts) · [Size bands](../results/amount_bands.csv)

## 05 · The busiest address ranked second by value · 3:00–3:45

Two addresses illustrate why a transaction count is a poor proxy for a business. The busiest one appeared on 393 of 880 calls, yet those calls requested only 3.15 USDC. Another address appeared only 33 times and accounted for 17.08 USDC. That second address had 56.6% of the requested value. The ranking is sensitive to large amounts. If we keep only requests below one USDC and rank again, the largest address has 27%. We have address identifiers. We still need costs to calculate profit and ownership records to connect any profit to a household.

Sources: [Recipient-level results](../results/recipients.csv) · [Alternative selections](../results/payment_summary.csv) · [Pinned sample source](https://github.com/savecharlie/x402-census/tree/6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87)

## 06 · Who is behind the addresses? · 3:45–4:35

A larger preprint traced 136.7 million Base settlements. The authors classified about a fifth as self-payments or closed loops. Another 63.8% stayed inside linked clusters, which can include legitimate platform bookkeeping. Even the residual group has uncertain ownership. Now compare that with a source that actually measures household assets. US Federal Reserve data put 88.1% of corporate equities and mutual fund shares with the richest tenth of households in 2026 Q2. That makes concentrated ownership a reasonable scenario to examine. Neither dataset identifies the wealth of these particular agent owners.

Sources: [Ling et al., §§3–4](https://arxiv.org/html/2607.12575v1) · [Federal Reserve Distributional Financial Accounts, corporate equities and mutual fund shares](https://fred.stlouisfed.org/release/tables?eid=813804&rid=453)

## 07 · Which customers buy because agents enter? · 4:35–5:30

Picture two customers who want the same lookup. One values it at five cents, the other at twelve. The manual service costs the customer eight cents. Only the second customer buys. When an equally good agent offers a four-cent lookup, the first customer enters and the second can switch. We simulate 30 days of those choices. There are 100 agents, each with a single slot per day. Once slots fill, customers who value a manual lookup enough can still buy one. We compare the same customers with and without agents and then change ownership without changing who gets served. The prices and customer valuations are assumptions for this experiment.

Sources: [Model and assumptions](research.md) · [Simulation code](../scripts/simulate.py) · [Acemoglu and Restrepo on new and displaced tasks](https://www.aeaweb.org/articles?id=10.1257/jep.33.2.3)

## 08 · Agents earn $44.30 as manual suppliers lose $34.35 · 5:30–6:30

The agents serve about 2,972 jobs. About 1,827 are purchases the manual market would have missed. The other 1,145 switch from manual providers. Start with the owners. Their revenue is $118.87. Paying for inputs and keeping the agents available leaves $44.30. The incumbent providers lose $34.35 of margin on the customers who switch. Add those producer changes and the net increase is $9.95. Buyers gain $64.07 in surplus because some pay less and others finally get a service they value. That buyer benefit measures economic value over and above what buyers paid.

Sources: [Base-case means over 300 runs](../results/simulation_summary.csv) · [Accounting identities](../scripts/simulate.py)

## 09 · Ownership changes who gets the profit · 6:30–7:25

Suppose each household owns one agent. The ten initially richest households get about a tenth of the profit. Their cash holdings rise but their share of total wealth falls from 52.63% to 51.66%. Now give the same ten households seventy of the agents. All the same jobs are served. This time their wealth share rises to 53.03%. The two cases have exactly the same total agent profit. The difference comes from who owns the productive assets. That link is built into this equal-productivity model. Measuring it in the real world would require identifying the owners and how wealthy they were before they entered.

Sources: [Ownership scenarios and resulting wealth](../results/simulation_summary.csv) · [Owner accounting](../scripts/simulate.py)

## 10 · Demand and costs can erase the profit · 7:25–8:05

At four cents per sale and one and a half cents of variable cost, a job contributes two and a half cents toward fixed costs. Keeping 100 agents online costs one dollar per day, so the break-even point is 40 completed jobs. With only 40 people asking each day, some still walk away, and the fleet loses $10.51 over a month. Raise variable cost to three and a half cents instead, and even full capacity cannot pay for standby. The mean loss is $15.14. A wallet makes it possible to charge, but customer demand and cost still determine profit.

Sources: [Sensitivity scenarios](../results/simulation_summary.csv) · [Model inputs](../scripts/simulate.py)

## 11 · Would a two-dollar agent purse grow? · 8:05–8:50

Here is the proposed trial, subject to instructor approval. Give a service agent two USDC, offer a small CSV quality report at a posted price, and record independent customer orders during a fixed window. The agent can choose whether to buy an approved input and must deliver an actual report. At the end, reconcile the balance and separately charge owner-paid inference and human time. In the illustrated ledger, two apparent sales include a refund. The purse ends at 2.06, but after external compute and time the economic result is minus four cents. That is a fictional rehearsal. We have no live-agent return to report.

Sources: [Proposed protocol](purse-experiment.md) · [Illustrative ledger](../data/illustrative_purse.csv) · [Offline ledger calculator](../scripts/purse.py)

## 12 · What can we say about wealth? · 8:50–9:30

Software can buy a digital service at a price that looks almost too small to bill. We found many tiny authorizations and a few larger ones that dominate value. In the model, adding agents creates some new business and takes some business from other suppliers. Buyers gain more surplus than all agent owners earn in profit in our base case. Among owners, households that started wealthier receive most of the profit when they own most of the agents. Broader ownership reverses the direction of their wealth-share change. So the abstract’s conclusion is plausible and conditional. The most informative next evidence would be merchant costs and ownership records tied to sales to independent customers.

Sources: [Research and limitations](research.md) · [Broader x402 measurement](https://arxiv.org/html/2607.12575v1) · [Ownership comparison](../results/simulation_summary.csv)

## Questions the class may ask

- **How do you know an AI initiated a transfer?** The chain shows a key authorized an operation. Human, scheduled script and agent can all use the same wallet. Controlled agent logs or trusted off-chain provenance would help establish who made the decision.
- **Is a stablecoin transfer equivalent to GDP?** Payment volume includes intermediate purchases, treasury moves and recycled funds. A GDP claim would require value added and a defined economic boundary. We report authorizations, receipts, and modeled profits separately.
- **Did you build inequality into the answer?** Yes, ownership is deliberately varied. With identical agent productivity, profit follows ownership on average. The experiment quantifies the consequences and provides a case where the richest group’s wealth share falls.
- **What else could change the result?** Easier entry or sharing profits with users could spread gains. Preferential discovery or economies of scale could concentrate them. Neither effect is estimated in the model.
- **Why use a stablecoin or blockchain at all?** The signature and public settlement record let a seller accept and audit payment without a card checkout for each request. Prepaid off-chain credits can also serve tiny purchases. Our comparison measures the assumed economics of automated provision and does not isolate a causal blockchain advantage.
- **What does “modest” mean here?** The model earned $0.44 per agent across 30 days under the chosen scale. The project makes no estimate of economy-wide real-world earnings.
