# How to present the six figures

The PNGs are sized for slides. Use the SVGs when resizing for print. Each caption below can stand on its own. Figures 2 and 3 use the public Base sample. Figures 4 through 6 use simulated model dollars. The editable PowerPoint translates several figures into native charts or tables for projection. Its footnotes and speaker notes identify the evidence.

## 1. How an agent pays for one API result

[PNG](../figures/01-x402-payment.png) · [SVG](../figures/01-x402-payment.svg) · Slide 2

**Caption.** In an illustrative x402 v2 exact payment, the seller sends terms in a 402 response, the buyer signs an authorization, and a facilitator can verify and submit settlement on Base. The seller then returns a result and receipt.

**How to read it.** Follow time from top to bottom. Each vertical line is a participant. Arrows label messages, so the first arrow from the buyer is a request for information. The actual change in token balances occurs during settlement. Point out that the wallet can sign within the owner’s policy and that a public observer usually sees only the blockchain part. Some x402 schemes settle later or use different mechanisms. [HTTP headers](https://docs.x402.org/core-concepts/http-402) · [Exact scheme](https://docs.x402.org/schemes/exact)

## 2. Most calls asked for less than 0.01 USDC

[PNG](../figures/02-request-sizes.png) · [SVG](../figures/02-request-sizes.svg) · Slide 4

**Caption.** Across three archived Base windows in 2026, 657 of the 880 Coinbase-relayer-matched authorizations requested less than 0.01 USDC. They constituted 74.7% of matched calls and 9.1% of the 30.168768 USDC requested.

**How to read it.** Green divides the number of calls in each band by 880. Copper divides their summed requested amounts by 30.168768 USDC. Each color sums to 100% before rounding. Six calls in the last band accounted for 61.3% of value. An amount equal to 0.01, 0.10 or 1 goes in the band beginning at that boundary. These are calldata amounts. The 880 rows have no archived execution receipts. [Four underlying rows](../results/amount_bands.csv) · [Sampling and matching](../data/SOURCES.md)

## 3. The busiest address ranked second by value

[PNG](../figures/03-recipient-concentration.png) · [SVG](../figures/03-recipient-concentration.svg) · Slide 5

**Caption.** The most frequent payee appeared in 393 calls requesting a combined 3.147094 USDC. The payee ranked first by value appeared in 33 calls requesting 17.084 USDC.

**How to read it.** Compare green and copper within one address. The two displayed addresses were selected because one led on call count and the other on value. All 71 payees remain in both denominators. A payee can pool money for other parties and an owner can operate several addresses. If the class wants to test the headline, remove calls for at least 1 USDC and re-rank. The new leading address accounts for 27.0% of the restricted total. [All 71 recipients](../results/recipients.csv) · [Sensitivity table](../results/payment_summary.csv)

## 4. Who gained from cheaper service?

[PNG](../figures/04-income-and-surplus.png) · [SVG](../figures/04-income-and-surplus.svg) · Slide 8

**Caption.** Relative to serving the same customers manually, simulated entry generates $44.30 in agent profit and costs manual sellers $34.35 in margin. Buyers gain $64.07 of surplus. Means cover 300 paired runs of 30 days each.

**How to read it.** The vertical zero line marks the manual-only comparison. Add the two producer bars to get $9.95, the increase in combined producer income. Add the buyer bar to obtain modeled total surplus, $74.01 using unrounded values. Buyers’ surplus includes newly affordable services and savings on jobs they would have bought anyway. The class cannot read off labor earnings, job losses or GDP from this exhibit. [Means and percentiles](../results/simulation_summary.csv) · [Model](../scripts/simulate.py)

## 5. Who owns the agents changes who gains

[PNG](../figures/05-ownership-and-wealth.png) · [SVG](../figures/05-ownership-and-wealth.svg) · Slide 9

**Caption.** The initially wealthiest ten of 100 households capture about 10% or 70% of agent operating profit, depending on how many assets they own. Their wealth share moves from 52.63% to 51.66% under equal ownership, or to 53.03% under concentrated ownership.

**How to read it.** The left panel shows shares of a *30-day flow*. The right panel shows shares of an *end-of-period stock*. Its dashed vertical line marks the initial share and its horizontal axis is zoomed to 51–54%. The top ten’s absolute wealth rises in both base cases. Losing wealth share can simply mean that others grow faster. The assumed owners are independent of who pays for services in the observed archive. [Ownership outputs](../results/simulation_summary.csv)

## 6. The same agents can lose money

[PNG](../figures/06-profit-sensitivity.png) · [SVG](../figures/06-profit-sensitivity.svg) · Slide 10

**Caption.** The fleet earns $44.30 over 30 model days in the base case. With 40 potential requests per day instead of 160 its mean profit is −$10.51. At $0.035 per job instead of $0.015, mean profit is −$15.14.

**How to read it.** Each bar is a 300-run average. Whiskers cover the central 90% of simulated runs. Random variation is small here because each run includes many customers. Changing the assumed business conditions moves the answer much more. The intervals describe this model’s random draws and do not estimate uncertainty about the real market. [Scenario results](../results/simulation_summary.csv)
