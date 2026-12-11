"""Reconcile a single-token classroom purse ledger. This program never connects to a wallet."""
import argparse
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
from payments import ROOT, read_csv

KINDS = {'sale', 'refund', 'wallet_cost', 'outside_cost', 'labor_cost', 'contribution', 'withdrawal'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ledger', type=Path, default=ROOT / 'data/illustrative_purse.csv')
    parser.add_argument('--opening', type=D, default=D('2.00'))
    parser.add_argument('--closing', type=D, help='independently observed closing balance for reconciliation')
    args = parser.parse_args()
    for balance in (args.opening, args.closing):
        if balance is not None and (not balance.is_finite() or balance < 0):
            parser.error('Balances must be finite and nonnegative')
    references = set()
    sums = Counter()
    for row in read_csv(args.ledger):
        kind, amount = row['kind'], D(row['amount'])
        if kind not in KINDS or not amount.is_finite() or amount < 0 or not row['reference'].strip():
            parser.error('Each entry needs a recognized kind, nonnegative amount and reference')
        reference = row['reference'].strip()
        if reference in references:
            parser.error(f'Duplicate ledger reference: {reference}')
        references.add(reference)
        sums[kind] += amount
    cash = sums['sale'] - sums['refund'] - sums['wallet_cost']
    expected = args.opening + sums['contribution'] - sums['withdrawal'] + cash
    full = cash - sums['outside_cost']
    print('Illustrative offline ledger' if args.ledger == ROOT / 'data/illustrative_purse.csv' else 'Submitted ledger')
    print(f'Opening purse {args.opening:.6f}  |  expected closing purse {expected:.6f} USDC')
    print(f'Operating change inside purse {cash:+.6f} USDC')
    print(f'Cash profit after outside expenses {full:+.6f}  |  after imputed time {full-sums["labor_cost"]:+.6f} USD equivalent')
    if args.closing is not None and args.closing != expected:
        raise SystemExit(f'Unreconciled difference {args.closing-expected:+.6f} USDC')
    if args.closing is not None:
        print('Closing balance reconciles to the ledger.')


if __name__ == '__main__':
    main()
