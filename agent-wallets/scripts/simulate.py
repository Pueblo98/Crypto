"""A 30-day service market with paired demand draws and two ownership maps.

All accounting inside a run is in integer thousandths of a model dollar.
Only the summaries convert money to dollars. No network or wallet is used.
"""
from collections import Counter
from dataclasses import dataclass
import random
from statistics import mean
from payments import OUT, write_csv

AGENTS = 100
DAYS = 30
RUNS = 300
FIRST_SEED = 40200
MANUAL_PRICE = 80
MANUAL_COST = 50
AGENT_PRICE = 40
STANDBY = 10
START_TOP = 10 * 100 * 1000  # 10 households, $100 each
START_REST = 90 * 10 * 1000  # 90 households, $10 each
VALUES = (20, 50, 120)


@dataclass(frozen=True)
class Market:
    name: str
    requests_per_day: int
    cost_per_agent_job: int


MARKETS = [Market('Base case', 160, 15), Market('Weak demand', 40, 15), Market('Higher running cost', 160, 35)]


def one_path(market, seed):
    # Separate random streams allow exact matching across ownership and cost cases.
    demands, dispatch = random.Random(seed), random.Random(seed + 100000)
    agent_jobs = [0] * AGENTS
    totals = Counter()
    for _ in range(DAYS):
        # Draw the same 160 potential buyers each day. The weak-demand case admits the first 40.
        values = demands.choices(VALUES, cum_weights=(35, 75, 100), k=160)[:market.requests_per_day]
        agents = list(range(AGENTS))
        dispatch.shuffle(agents)
        for value in values:
            if value >= MANUAL_PRICE:
                totals['baseline_manual_jobs'] += 1
                totals['baseline_consumer_surplus'] += value - MANUAL_PRICE
            if value >= AGENT_PRICE and agents:
                agent_jobs[agents.pop()] += 1
                totals['new_jobs' if value < MANUAL_PRICE else 'switched_jobs'] += 1
                totals['consumer_surplus'] += value - AGENT_PRICE
            elif value >= MANUAL_PRICE:
                totals['remaining_manual_jobs'] += 1
                totals['consumer_surplus'] += value - MANUAL_PRICE
    jobs = sum(agent_jobs)
    assert jobs == totals['new_jobs'] + totals['switched_jobs']
    assert totals['baseline_manual_jobs'] == totals['remaining_manual_jobs'] + totals['switched_jobs']
    earnings = [n * (AGENT_PRICE - market.cost_per_agent_job) - DAYS * STANDBY for n in agent_jobs]
    profit = sum(earnings)
    lost_manual_margin = totals['switched_jobs'] * (MANUAL_PRICE - MANUAL_COST)
    buyer_gain = totals['consumer_surplus'] - totals['baseline_consumer_surplus']
    welfare_gain = buyer_gain + profit - lost_manual_margin
    # An independent resource accounting check. All new jobs have value 50 mills.
    assert welfare_gain == (totals['new_jobs'] * (50 - market.cost_per_agent_job)
                            + totals['switched_jobs'] * (MANUAL_COST - market.cost_per_agent_job)
                            - DAYS * AGENTS * STANDBY)
    results = []
    for ownership, units_top in [('One agent each', 10), ('Concentrated ownership', 70)]:
        top_profit = sum(earnings[:units_top])
        end_wealth = START_TOP + START_REST + profit
        results.append(dict(market=market.name, ownership=ownership, seed=seed,
                            manual_only_jobs=totals['baseline_manual_jobs'], agent_jobs=jobs,
                            remaining_manual_jobs=totals['remaining_manual_jobs'], new_jobs=totals['new_jobs'],
                            switched_jobs=totals['switched_jobs'], agent_revenue=jobs * AGENT_PRICE / 1000,
                            variable_cost=jobs * market.cost_per_agent_job / 1000, fixed_cost=DAYS * AGENTS * STANDBY / 1000,
                            agent_profit=profit / 1000, displaced_manual_margin=-lost_manual_margin / 1000,
                            net_producer_gain=(profit - lost_manual_margin) / 1000,
                            buyer_gain=buyer_gain / 1000, total_surplus_gain=welfare_gain / 1000,
                            top_profit=top_profit / 1000, rest_profit=(profit - top_profit) / 1000,
                            top_profit_share_pct=100 * top_profit / profit if profit else None,
                            top_start_wealth_pct=100 * START_TOP / (START_TOP + START_REST),
                            top_end_wealth_pct=100 * (START_TOP + top_profit) / end_wealth))
    return results


def percentile(values, proportion):
    position = (len(values) - 1) * proportion
    lower = int(position)
    fraction = position - lower
    return values[lower] + fraction * (values[min(lower + 1, len(values) - 1)] - values[lower])


def main():
    OUT.mkdir(exist_ok=True)
    runs = [row for market in MARKETS for seed in range(FIRST_SEED, FIRST_SEED + RUNS)
            for row in one_path(market, seed)]
    write_csv(OUT / 'simulation_runs.csv', runs)
    summaries = []
    for market in MARKETS:
        for ownership in ('One agent each', 'Concentrated ownership'):
            block = [r for r in runs if r['market'] == market.name and r['ownership'] == ownership]
            for metric in list(block[0])[3:]:
                values = sorted(r[metric] for r in block if r[metric] is not None)
                if values:
                    summaries.append(dict(market=market.name, ownership=ownership, metric=metric,
                                          mean=mean(values), p05=percentile(values, .05), p95=percentile(values, .95)))
    write_csv(OUT / 'simulation_summary.csv', summaries)
    for r in summaries:
        if r['ownership'] == 'Concentrated ownership' and r['metric'] in ('agent_profit', 'top_end_wealth_pct'):
            print(f"{r['market']}, {r['metric']}: {r['mean']:.3f} [{r['p05']:.3f}, {r['p95']:.3f}]")


if __name__ == '__main__':
    main()
