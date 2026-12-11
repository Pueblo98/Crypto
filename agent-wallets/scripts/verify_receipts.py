"""Optional read-only Base JSON-RPC audit. The frozen report never reads its output."""
import argparse
import csv
from decimal import Decimal
from itertools import islice
import json
from pathlib import Path
import sys
import time
from urllib.request import Request, urlopen
from payments import OUT, RAW, read_csv

USDC = '0x833589fcd6edb6e08f4c7c32d4f71b54bda02913'
TRANSFER = '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef'


def rpc(url, method, params):
    body = json.dumps(dict(jsonrpc='2.0', id=1, method=method, params=params)).encode()
    error = 'unavailable'
    for delay in (0, 1, 3):
        time.sleep(delay)
        try:
            request = Request(url, data=body, headers={'Content-Type': 'application/json'})
            with urlopen(request, timeout=15) as response:
                payload = json.load(response)
            if 'error' in payload:
                raise ValueError(f"RPC error {payload['error'].get('code')}")
            return payload['result']
        except (OSError, ValueError, KeyError) as exc:
            error = type(exc).__name__
    raise RuntimeError(f'{method} unavailable ({error})')


def check(receipt, row):
    if receipt is None:
        return 'unavailable', ''
    if receipt['transactionHash'].lower() != row['tx_hash']:
        return 'transaction_mismatch', ''
    if int(receipt['status'], 16) != 1:
        return 'reverted', ''
    # The monitor displays USD. For those rows test specifically for the same nominal
    # amount in native Base USDC. Only the broad call archive supplies both addresses.
    full = 'requested_usdc' in row
    amount = Decimal(row['requested_usdc'] if full else row['amount_usd_as_displayed']) * 1_000_000
    if full and (int(receipt['blockNumber'], 16) != int(row['block']) or
                 (receipt.get('to') or '').lower() != USDC or receipt['from'].lower() != row['relayer']):
        return 'metadata_mismatch', ''
    indices = []
    for log in receipt['logs']:
        topics = [t.lower() for t in log['topics']]
        if log['address'].lower() != USDC or len(topics) != 3 or topics[0] != TRANSFER:
            continue
        if int(log['data'], 16) != amount:
            continue
        if full and ('0x' + topics[1][-40:] != row['payer'] or '0x' + topics[2][-40:] != row['payee']):
            continue
        indices.append(str(int(log['logIndex'], 16)))
    if not indices:
        return 'no_matching_transfer', ''
    if len(indices) > 1:
        return 'ambiguous_multiple_transfers', ','.join(indices)
    return ('matching_transfer' if full else 'nominal_amount_match_only'), indices[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rpc', default='https://mainnet.base.org')
    parser.add_argument('--sample', choices=['monitor', 'matched'], default='monitor')
    parser.add_argument('--limit', type=int, help='maximum records, in archived order')
    parser.add_argument('--output', type=Path, help='new CSV path, defaults to stdout')
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be positive')
    try:
        chain = int(rpc(args.rpc, 'eth_chainId', []), 16)
    except RuntimeError as exc:
        raise SystemExit(f'Cannot reach the read-only RPC: {exc}. The frozen report is still usable.') from None
    if chain != 8453:
        raise SystemExit('Expected Base mainnet (chain ID 8453)')
    if args.sample == 'monitor':
        rows = read_csv(RAW / 'receipt_examples.csv')
    else:
        rows = [r for r in read_csv(OUT / 'calls.csv') if r['coinbase_match'] == 'True']
    out = args.output.open('x', newline='') if args.output else sys.stdout
    try:
        writer = csv.writer(out)
        writer.writerow(['tx_hash', 'receipt_result', 'log_indices'])
        for row in islice(rows, args.limit):
            try:
                receipt = rpc(args.rpc, 'eth_getTransactionReceipt', [row['tx_hash']])
                result, idx = check(receipt, row)
            except RuntimeError:
                result, idx = 'rpc_unavailable', ''
            writer.writerow([row['tx_hash'], result, idx])
            out.flush()
            time.sleep(.15)
    finally:
        if args.output:
            out.close()


if __name__ == '__main__':
    main()
