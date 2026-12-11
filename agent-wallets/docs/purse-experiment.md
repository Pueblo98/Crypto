# A two-USDC service-agent experiment

**Status.** This is a proposed 48-hour trial for instructor approval. The class package contains an offline accounting rehearsal. Nobody funded a wallet, made a sale or measured a live return for this project.

## Question and decision rule

Can a service agent earn a positive operating return from independent customers before the window closes? Register the window, price, budget, operator arrangement and cost convention before taking orders. The primary result is cash operating profit after costs paid outside the wallet. Separately report the closing purse, change in economic profit after the owner’s time, number of independent customers, delivered reports and refunds. A genuine zero-sales outcome belongs in the results.

## What the agent would do

Offer a CSV quality report for **0.10 USDC**. The report returns row count, missing-value counts and duplicate-row count for a public or synthetic input. Show one example to potential buyers before the window. An independent buyer chooses whether the output is worth the price. Use the approved classroom venue and a fixed offer throughout. The agent checks the request, chooses whether it can deliver within budget, prepares the report and records any approved input purchase. Prefer a local calculation when it suffices. The experiment asks whether an agent can earn by supplying a service. Asset-price speculation would answer a different question.

| Proposed choice | How to implement or record it |
|---|---|
| Funding and window | Begin with 2.00 native USDC on Base in a dedicated purse. Record opening block, time and balances. End 48 hours after opening. Record the closing block and balances. |
| Delegated authority | Owner keeps the signing credentials and grants the agent a policy for the selected service. Proposed ceiling 0.02 USDC per external input purchase and 0.50 USDC cumulative input spending. Refunds reference actual customer payments and have a separate limit equal to the amount received. |
| Orders | Keep service version, posted price and input limits fixed. Log offer time, acceptance or decline, settlement hash, delivery time, customer acknowledgement and refund reference. A missing payment or duplicate retry can never count as a second sale. |
| Independent demand | Exclude owner top-ups, transfers between team wallets, faucets, grants and purchases by team members from operating revenue. Record any subsidized or instructed classroom purchase separately. A volunteer buyer needs to be free to decline. |
| Costs | Log model usage, hosting, outside APIs, wallet-funded expenses and gas. Record who pays each charge and include it once. Record human setup and supervision minutes separately with a pre-agreed hourly rate. Document pre-existing free compute and the alternative economic cost. |
| Stop rule | Stop input spending at the cap, stop accepting new orders at the deadline, reconcile pending receipts and refunds, and report them explicitly. A lower purse is a possible result. |

## Reconcile a closing balance

For one USDC purse, let $B_0$ and $B_T$ denote the opening and closing token balances, $D$ owner deposits during the window, and $W$ owner withdrawals. The operating change inside the wallet is

$$
P_{wallet}=B_T-B_0-D+W=\text{sales}-\text{refunds}-\text{wallet-paid costs}.
$$

Let $C_{outside}$ include the USD-equivalent external expenses, including owner-paid inference or gas, and $L$ the dollar value of owner time. At the stated classroom accounting assumption of 1 USDC = $1, cash profit is $P_{cash}=P_{wallet}-C_{outside}$. Economic profit after owner time is $P_{cash}-L$. If ETH covers gas, use the execution-time exchange rate and keep its balance on a separate line. A sponsor’s payment is a subsidy whose value should be disclosed. If the stablecoin price moves materially, show both the native-unit reconciliation and a separate translated-dollar calculation.

**Primary success criterion.** At least one bona fide third-party customer received the output and $P_{cash}>0$. Report economic profit whether positive or negative. A purse richer because of a deposit fails the operating-return criterion. Record the human work needed to set up and supervise the agent. One positive trial would establish feasibility for this service, price, audience and window. A comparison with manual delivery would require the same orders or an independently assigned control group.

## Offline classroom demonstration

From the project directory, run the following command. Its inputs are fictional and the script has no wallet or network capability.

```bash
python3 scripts/purse.py --closing 2.06
```

The example has two 0.10 payments, one 0.10 refund and 0.04 in wallet-paid inputs. The wallet goes from 2.00 to 2.06. A 0.02 owner-paid inference bill leaves **+$0.04 cash profit**. Imputing 0.08 of owner time changes the outcome to **−$0.04**. This is how an agent could return a larger purse while the owner loses money on the work. [Illustrative ledger](../data/illustrative_purse.csv) · [Accounting script](../scripts/purse.py)

For an approved future trial, copy the ledger structure to a new file, remove the illustrative entries and supply the observed closing balance via `--closing`. Each row needs a category, nonnegative amount and a unique receipt, invoice-line or time-log reference. The calculator exits with an error on an unreconciled balance. Preserve the evidence behind every row and keep opening funds outside the transaction rows. The calculator is for a single purse at the stated valuation convention.
