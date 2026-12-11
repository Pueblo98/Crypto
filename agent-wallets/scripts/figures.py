"""Build all six handout figures from the frozen analysis, as PNG and SVG."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
from payments import ROOT, OUT, read_csv

FIG = ROOT / 'figures'
PAPER, INK, GRAY = '#FAF8F3', '#143935', '#4A625B'
TEAL, COPPER, LIGHT = '#146F65', '#A8512F', '#D6DDD6'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 13, 'text.color': INK,
    'axes.labelcolor': INK, 'xtick.color': GRAY, 'ytick.color': GRAY,
    'axes.edgecolor': LIGHT, 'figure.facecolor': PAPER, 'axes.facecolor': PAPER,
    'svg.fonttype': 'none', 'svg.hashsalt': 'agent-wallets-class-2026', 'savefig.dpi': 175})


def canvas(title, subtitle, foot):
    fig = plt.figure(figsize=(11.5, 6.4))
    fig.text(.055, .918, title, size=23, weight='bold')
    fig.text(.056, .85, subtitle, size=13, color=GRAY)
    fig.text(.056, .04, foot, size=9.6, color=GRAY)
    return fig


def axis(fig, pos):
    ax = fig.add_axes(pos)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_axisbelow(True)
    return ax


def save(fig, name):
    for ext in ('svg', 'png'):
        fig.savefig(FIG / f'{name}.{ext}', metadata={'Date': None} if ext == 'svg' else {})
    plt.close(fig)


def protocol():
    fig = canvas('How an agent pays for one API result', 'Illustrative x402 v2 exchange for an exact USDC payment on Base',
                 'Source: x402 Foundation, HTTP 402, Client / Server and Exact. The facilitator can be a separate service.')
    ax = axis(fig, [.05, .13, .90, .60]); ax.set(xlim=(0, 1), ylim=(0, 1)); ax.axis('off')
    xs = [.12, .51, .88]
    for x, name in zip(xs, ['Buyer’s wallet / client', 'Seller’s API', 'Facilitator and Base']):
        ax.text(x, 1, name, ha='center', va='bottom', weight='bold', size=14)
        ax.plot([x, x], [.06, .94], color=LIGHT, lw=2)
    def message(start, end, y, label, col):
        ax.annotate('', xy=(xs[end], y), xytext=(xs[start], y), arrowprops={'arrowstyle':'-|>', 'lw':2.3, 'color':col, 'mutation_scale':16})
        ax.text((xs[start]+xs[end])/2, y+.027, label, ha='center', va='bottom', size=11.4, color=col)
    message(0, 1, .83, '1   Request a resource', TEAL)
    message(1, 0, .66, '2   HTTP 402 with price and payee', COPPER)
    message(0, 1, .49, '3   Retry with signed authorization', TEAL)
    message(1, 2, .40, '4   Verify, then submit payment', TEAL)
    message(2, 1, .23, '5   Report settlement result', COPPER)
    message(1, 0, .08, '6   Return the resource and receipt', COPPER)
    save(fig, '01-x402-payment')


def grouped(name, title, subtitle, foot, categories, series):
    fig = canvas(title, subtitle, foot)
    ax = axis(fig, [.10, .19, .85, .49]); ax.grid(axis='y', color=LIGHT, lw=.8)
    ax.set_ylim(0, 100); ax.yaxis.set_major_locator(MultipleLocator(20))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{x:g}%'))
    for i, (label, values, color) in enumerate(series):
        b = ax.bar([j + (i-.5)*.32 for j in range(len(values))], values, .29, label=label, color=color)
        ax.bar_label(b, labels=[f'{v:.1f}%' for v in values], padding=4, size=12, color=color, weight='bold')
    ax.set_xticks(range(len(categories)), categories)
    ax.legend(loc='lower left', bbox_to_anchor=(-.01, 1.03), ncol=2, frameon=False, handlelength=1.1)
    save(fig, name)


def receipts():
    bands = read_csv(OUT / 'amount_bands.csv')
    grouped('02-request-sizes', 'Most calls asked for less than 0.01 USDC',
            '880 authorizations sent through listed Coinbase relayers on Base, three sampled windows in 2026',
            'Source: x402-census calldata and the x402scan relayer list. Amounts are requested. Middle ranges include their lower endpoint.',
            ['<0.01 USDC', '0.01 to <0.10', '0.10 to <1', '1 USDC or more'],
            [('Share of calls', [float(r['call_share_pct']) for r in bands], TEAL),
             ('Share of requested USDC', [float(r['value_share_pct']) for r in bands], COPPER)])
    ranks = read_csv(OUT / 'recipients.csv')
    r = [max(ranks, key=lambda x: int(x['calls'])), ranks[0]]
    grouped('03-recipient-concentration', 'The busiest address ranked second by value',
            'Two recipient addresses out of 71 in the matched Base sample',
            'Source: x402-census and x402scan. Value means USDC requested. The address owners and their costs are unknown.',
            [f"Most calls  ({r[0]['payee'][:8]}…)" ,f"Most value  ({r[1]['payee'][:8]}…)"],
            [('Share of all 880 calls', [float(x['call_share_pct']) for x in r], TEAL),
             ('Share of all 30.168768 USDC', [float(x['value_share_pct']) for x in r], COPPER)])


def simulation_figures():
    rows = read_csv(OUT / 'simulation_summary.csv')
    stats = {(r['market'],r['ownership'],r['metric']):r for r in rows}
    def stat(key, market='Base case', owner='Concentrated ownership', field='mean'):
        return float(stats[market,owner,key][field])
    fig = canvas('Who gained from cheaper service?', 'Change relative to manual-only service, mean over 300 paired 30-day model runs',
                 'Class simulation. Buyer surplus measures willingness to pay less price. Model dollars, with input prices treated as resource costs.')
    ax = axis(fig,[.30,.20,.63,.54]); ax.axvline(0,color=GRAY,lw=1.1); ax.grid(axis='x',color=LIGHT)
    labels = ['Buyers’ surplus', 'Agent owners’ profit', 'Manual providers’ margin']
    for i, key in enumerate(['buyer_gain','agent_profit','displaced_manual_margin']):
        v = stat(key); col = TEAL if v >= 0 else COPPER
        ax.barh(i,v,color=col,height=.43); ax.text(v+(1.3 if v>0 else -1.3), i, f'{v:+.2f}', va='center',ha='left' if v>0 else 'right',color=col,weight='bold')
    ax.set_yticks(range(3),labels); ax.invert_yaxis(); ax.set_xlim(-50,82); ax.set_xlabel('Change in model dollars'); save(fig,'04-income-and-surplus')
    fig = canvas('Who owns the agents changes who gains', 'The same 100 agents serve the same customers in both ownership scenarios',
                 'Class simulation, 300 paired runs. The initially wealthiest 10 of 100 households retain all their agent profits. Buyers and manual sellers are external.')
    a = axis(fig,[.22,.19,.28,.52]); b = axis(fig,[.68,.19,.26,.52]); a.set_title('Profit share of the initial top 10%',fontsize=13.2,pad=13,weight='bold'); b.set_title('Their share of ending wealth',fontsize=13.2,pad=13,weight='bold')
    for i, owner in enumerate(['One agent each','Concentrated ownership']):
        col = TEAL if i==0 else COPPER; frac=stat('top_profit_share_pct',owner=owner)
        a.barh(i,frac,color=col,height=.34); a.text(frac+2,i,f'{frac:.1f}%',va='center',weight='bold',color=col)
        v=stat('top_end_wealth_pct',owner=owner); start=stat('top_start_wealth_pct'); b.plot([start,v],[i,i],color=col,lw=3); b.scatter([v],[i],s=75,color=col,zorder=4); b.text(v,i-.22,f'{v:.2f}%',ha='center',weight='bold',color=col)
    a.set_yticks([0,1],['One agent each','Top 10 own 70 agents']); a.set_xlim(0,102); a.set_xticks([0,50,100],['0%','50%','100%']);a.grid(axis='x',color=LIGHT)
    b.set_yticks([]); b.axvline(start,color=GRAY,lw=1,ls='--');b.set_xticks([51,52,53,54],['51%','52%','53%','54%']);b.set_xlim(50.85,54.1); b.set_xlabel(f'Initial share {start:.2f}% (dashed line)',fontsize=11)
    for panel in [a,b]: panel.set_ylim(1.55,-.58)
    save(fig,'05-ownership-and-wealth')
    fig = canvas('The same agents can lose money', '30-day profit of all 100 agents. Whiskers cover the 5th to 95th percentile of 300 runs.',
                 'Class simulation. Weak demand cuts daily requests from 160 to 40. Higher running cost raises variable cost from \\$0.015 to \\$0.035 per job.')
    ax=axis(fig,[.25,.20,.67,.53]); ax.axvline(0,color=GRAY); ax.grid(axis='x',color=LIGHT); cases=['Base case','Weak demand','Higher running cost']
    for i, case in enumerate(cases):
        v,lo,hi=[stat('agent_profit',market=case,field=t) for t in ('mean','p05','p95')];col=TEAL if v>0 else COPPER
        ax.barh(i,v,height=.36,color=col); ax.errorbar(v,i,xerr=[[v-lo],[hi-v]],fmt='none',ecolor=INK,capsize=6,lw=1.4)
        ax.text(v+(1.8 if v>0 else -1.8),i,f'{v:+.2f}',ha='left' if v>0 else 'right',va='center',color=col,weight='bold')
    ax.set_yticks(range(3),cases);ax.invert_yaxis();ax.set_xlim(-29,55);ax.set_xlabel('Agent profit in model dollars');save(fig,'06-profit-sensitivity')


if __name__ == '__main__':
    FIG.mkdir(exist_ok=True)
    protocol(); receipts(); simulation_figures()
