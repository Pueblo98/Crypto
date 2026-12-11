"""Describe archived Base authorizations. All token arithmetic uses decimal USDC."""
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
from decimal import Decimal as D
import gzip
import hashlib
import json
from pathlib import Path
import re
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw'
OUT = ROOT / 'results'
SELECTORS = {'0xe3ee160e', '0xef55bec6'}
MICRO = D('0.000001')
PRICE_BANDS = [(D(0), D('.01'), '<0.01'), (D('.01'), D('.1'), '0.01 to <0.10'),
               (D('.1'), D(1), '0.10 to <1'), (D(1), D('Infinity'), '1 or more')]


def read_csv(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def check_inputs():
    for line in (RAW / 'SHA256SUMS').read_text().splitlines():
        expected, name = line.split()
        actual = hashlib.sha256((RAW / name).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f'Raw data checksum mismatch for {name}')


def load_calls():
    relayers = {r['address']: r['first_tx_date'] for r in read_csv(RAW / 'coinbase_base_relayers.csv')}
    rows, windows, seen = [], [], set()
    for path in sorted(RAW.glob('x402_*.json.gz')):
        end = path.name[5:15]
        with gzip.open(path, 'rt') as f:
            sample = json.load(f, parse_float=D)
        group = []
        for r in sample['payments']:
            tx = r['hash'].lower()
            if not re.fullmatch(r'0x[0-9a-f]{64}', tx) or tx in seen:
                raise ValueError(f'Invalid or repeated direct-call hash {tx}')
            seen.add(tx)
            if not all(re.fullmatch(r'0x[0-9a-f]{40}', r[k]) for k in ('relayer', 'payer', 'payee')):
                raise ValueError(f'Invalid address in {tx}')
            amount = D(r['usdc'])
            if r['sel'] not in SELECTORS or amount < 0 or amount.quantize(MICRO) != amount:
                raise ValueError(f'Unexpected selector or amount in {tx}')
            utc = datetime.fromtimestamp(r['ts'], timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
            first = relayers.get(r['relayer'])
            group.append(dict(window_end=end, block=r['block'], utc=utc, tx_hash=tx,
                              relayer=r['relayer'], payer=r['payer'], payee=r['payee'],
                              selector=r['sel'], requested_usdc=amount,
                              coinbase_match=bool(first and first <= utc[:10])))
        rows.extend(group)
        windows.append(dict(window_end=end, window_blocks=sample['window_blocks'],
                            blocks_selected=sample['sampled_blocks'], first_record_utc=min(x['utc'] for x in group),
                            last_record_utc=max(x['utc'] for x in group), all_calls=len(group),
                            matched_calls=sum(x['coinbase_match'] for x in group)))
    return rows, windows


def payees(rows):
    counts = Counter(r['payee'] for r in rows)
    totals = defaultdict(D)
    for r in rows:
        totals[r['payee']] += r['requested_usdc']
    total = sum(totals.values())
    return [dict(payee=k, calls=counts[k], requested_usdc=totals[k],
                 call_share_pct=100 * D(counts[k]) / len(rows), value_share_pct=100 * totals[k] / total)
            for k in sorted(counts, key=lambda a: (-totals[a], a))]


def summarize(rows, label):
    amounts = [r['requested_usdc'] for r in rows]
    ranked = payees(rows)
    return dict(sample=label, calls=len(rows), payers=len({r['payer'] for r in rows}), payees=len(ranked),
                relayers=len({r['relayer'] for r in rows}), requested_usdc=sum(amounts), median_usdc=median(amounts),
                mean_usdc=sum(amounts) / len(rows), top_recipient_value_pct=ranked[0]['value_share_pct'],
                top5_recipients_value_pct=sum(x['value_share_pct'] for x in ranked[:5]),
                self_address_calls=sum(r['payer'] == r['payee'] for r in rows))


def main():
    OUT.mkdir(exist_ok=True)
    check_inputs()
    rows, windows = load_calls()
    matched = [r for r in rows if r['coinbase_match']]
    write_csv(OUT / 'calls.csv', rows)
    write_csv(OUT / 'sample_windows.csv', windows)
    write_csv(OUT / 'recipients.csv', payees(matched))
    summary = [summarize(rows, 'All candidate calls'), summarize(matched, 'Coinbase relayer match')]
    for window in windows:
        group = [r for r in matched if r['window_end'] == window['window_end']]
        summary.append(summarize(group, window['window_end']))
    summary.append(summarize([r for r in matched if r['requested_usdc'] < 1], 'Matched, under 1 USDC'))
    write_csv(OUT / 'payment_summary.csv', summary)
    bands = []
    for lo, hi, band in PRICE_BANDS:
        amounts = [r['requested_usdc'] for r in matched if lo <= r['requested_usdc'] < hi]
        bands.append(dict(band_usdc=band, calls=len(amounts), requested_usdc=sum(amounts),
                          call_share_pct=100 * D(len(amounts)) / len(matched),
                          value_share_pct=100 * sum(amounts) / summary[1]['requested_usdc']))
    assert sum(x['calls'] for x in bands) == len(matched)
    assert sum(x['requested_usdc'] for x in bands) == summary[1]['requested_usdc']
    write_csv(OUT / 'amount_bands.csv', bands)
    receipts = read_csv(RAW / 'receipt_examples.csv')
    assert all(re.fullmatch(r'0x[0-9a-f]{64}', r['tx_hash']) for r in receipts)
    assert len({r['tx_hash'] for r in receipts}) == len(receipts)
    assert not {r['tx_hash'] for r in receipts} & {r['tx_hash'] for r in rows}
    print(f"{len(matched)} matched calls of {len(rows)}, {summary[1]['requested_usdc']} USDC requested. "
          f"Monitor examples: {len(receipts)} receipts, {sum(D(r['amount_usd_as_displayed']) for r in receipts)} USD as displayed.")


if __name__ == '__main__':
    main()
