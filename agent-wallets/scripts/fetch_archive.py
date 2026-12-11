"""Optionally refetch the pinned archive and relayer list to a new directory."""
import argparse
import hashlib
from pathlib import Path
import re
from urllib.request import urlopen
from payments import RAW

SAMPLE_REF = '6c9aaf7e4101314ca8fe3a7c94361e7dfb809a87'
REGISTRY_REF = '131a5d3ca9f71f145b6da4a40334c0b52544194c'
SAMPLES = ['2026-08-23', '2026-09-04', '2026-09-25']
REGISTRY_FILE = 'packages/external/facilitators/src/facilitators/coinbase.ts'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path, help='new directory for checksum-verified copies')
    target = p.parse_args().output
    expected = {name: digest for digest, name in (line.split() for line in (RAW / 'SHA256SUMS').read_text().splitlines())}
    files = {}
    for date in SAMPLES:
        name = f'x402_{date}.json.gz'
        url = f'https://raw.githubusercontent.com/savecharlie/x402-census/{SAMPLE_REF}/samples/{name}'
        with urlopen(url, timeout=30) as f:
            files[name] = f.read()
    url = f'https://raw.githubusercontent.com/Merit-Systems/x402scan/{REGISTRY_REF}/{REGISTRY_FILE}'
    with urlopen(url, timeout=30) as f:
        source = f.read().decode()
    segment = source.split('[Network.BASE]: [', 1)[1].split('[Network.', 1)[0]
    pairs = re.findall(r"address:\s*'(0x[0-9a-fA-F]{40})'.*?dateOfFirstTransaction:\s*new Date\('([0-9-]+)'\)", segment, re.S)
    files['coinbase_base_relayers.csv'] = ('address,first_tx_date\n' + ''.join(f'{a.lower()},{d}\n' for a,d in pairs)).encode()
    for name, data in files.items():
        if hashlib.sha256(data).hexdigest() != expected[name]:
            raise ValueError(f'Checksum mismatch for {name}')
    target.mkdir(parents=True, exist_ok=False)
    for name, data in files.items():
        (target / name).write_bytes(data)
    print(f'{len(files)} verified inputs saved in {target}')


if __name__ == '__main__':
    main()
