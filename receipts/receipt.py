#!/usr/bin/env python3
"""Check or sign a GOVENANT receipt (format govenant-receipt/1). Needs Python 3.7+ and OpenSSH 8.2+ only.

  python3 receipts/receipt.py check RECEIPT.json [--signers FILE]   # exit 0 VALID, 1 INVALID
  python3 receipts/receipt.py sign --key PRIVATE_KEY RECEIPT.json ...  # steward only

The signature is an OpenSSH signature (ssh-keygen -Y sign, namespace "govenant-receipt") over the
canonical bytes: every field except "signature" as JSON with sorted keys and no whitespace.
"""
import argparse, datetime, json, re, subprocess, sys, tempfile
from pathlib import Path

FORMAT = 'govenant-receipt/1'
NAMESPACE = 'govenant-receipt'
FIELDS = ('format', 'who', 'authority', 'checked', 'result', 'finding', 'when', 'evidence', 'signature')
RESULTS = ('pass', 'fail')
PLACEHOLDERS = ('', 'undetermined', 'unknown', 'todo', 'tbd', 'n/a')
SIG_HEAD = '-----BEGIN SSH SIGNATURE-----'
SIGNERS = Path(__file__).resolve().parent / 'allowed_signers'


class Invalid(Exception):
    """The receipt is not a valid govenant-receipt/1."""


def need(ok, why):
    if not ok:
        raise Invalid(why)


def canonical(body):
    """The signed bytes. Printable ASCII values make Python's and jq -cjS's output identical."""
    return json.dumps(body, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def moment(text):
    """A real UTC date or date-time, or None."""
    if not re.fullmatch(r'\d{4}-\d\d-\d\d(T\d\d:\d\d:\d\dZ)?', text):
        return None
    try:
        return datetime.datetime.strptime(text, '%Y-%m-%d' if len(text) == 10 else '%Y-%m-%dT%H:%M:%SZ')
    except ValueError:
        return None


def body_of(receipt):
    """Check the fields and return the signed part (everything but the signature)."""
    need(isinstance(receipt, dict), 'a receipt is one JSON object')
    need(set(receipt) == set(FIELDS), 'fields must be exactly: ' + ', '.join(FIELDS))
    need(isinstance(receipt['signature'], str), 'signature must be a string')
    for field in FIELDS[:-1]:
        value = receipt[field]
        need(isinstance(value, str), field + ' must be a string')
        need(all(' ' <= c <= '~' for c in value), field + ' must be printable ASCII on one line')
        need(value.strip().lower() not in PLACEHOLDERS, field + ' is empty or a placeholder')
    need(receipt['format'] == FORMAT, 'format must be ' + FORMAT)
    need(receipt['result'] in RESULTS, 'result must be pass or fail')
    need(moment(receipt['when']) is not None, 'when must be YYYY-MM-DD or YYYY-MM-DDTHH:MM:SSZ (UTC)')
    need(re.fullmatch(r'https://[^\s]+', receipt['evidence']) is not None, 'evidence must be one https:// link')
    return {k: receipt[k] for k in FIELDS[:-1]}


def ssh_keygen(args, data=b''):
    try:
        return subprocess.run(['ssh-keygen', '-Y'] + args, input=data, capture_output=True, timeout=30)
    except FileNotFoundError:
        raise Invalid('ssh-keygen (OpenSSH 8.2+) is not installed')


def check(receipt, signers=SIGNERS):
    """Return the principal that signed this receipt, or raise Invalid."""
    body = canonical(body_of(receipt))
    need(receipt['signature'].startswith(SIG_HEAD), 'unsigned: the signature field holds no SSH signature')
    need(Path(signers).is_file(), 'no allowed_signers file at ' + str(signers))
    with tempfile.TemporaryDirectory() as tmp:
        sig = Path(tmp) / 'receipt.sig'
        sig.write_text(receipt['signature'])
        found = ssh_keygen(['find-principals', '-s', str(sig), '-f', str(signers)])
        principals = found.stdout.decode().split()
        need(found.returncode == 0 and principals, 'signed by a key that is not in ' + str(signers))
        for principal in principals:
            done = ssh_keygen(['verify', '-f', str(signers), '-I', principal, '-n', NAMESPACE, '-s', str(sig)], body)
            if done.returncode == 0:
                return principal
    raise Invalid('signature does not match these bytes, this signer and namespace ' + NAMESPACE)


def sign(receipt, key, namespace=NAMESPACE):
    """Return the signature for this receipt's fields (the old signature, if any, is ignored)."""
    body = canonical(body_of(dict(receipt, signature='')))
    done = ssh_keygen(['sign', '-f', str(key), '-n', namespace], body)
    need(done.returncode == 0 and done.stdout.decode().startswith(SIG_HEAD), 'ssh-keygen could not sign with ' + str(key))
    return done.stdout.decode()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    c = sub.add_parser('check', help='verify one receipt')
    c.add_argument('receipt')
    c.add_argument('--signers', default=str(SIGNERS), help='allowed_signers file (default: the one beside this script)')
    s = sub.add_parser('sign', help='sign receipts in place (steward only)')
    s.add_argument('--key', required=True)
    s.add_argument('receipts', nargs='+')
    args = parser.parse_args(argv)
    try:
        if args.command == 'sign':
            for path in args.receipts:
                receipt = json.loads(Path(path).read_text(encoding='utf-8'))
                receipt['signature'] = sign(receipt, args.key)
                Path(path).write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
                print('signed', path)
            return 0
        receipt = json.loads(Path(args.receipt).read_text(encoding='utf-8'))
        principal = check(receipt, args.signers)
    except (Invalid, OSError, ValueError) as exc:
        print('INVALID: %s' % exc, file=sys.stderr)
        return 1
    print('VALID receipt: result %s for "%s" (%s), signed by %s. Check the claim itself at %s'
          % (receipt['result'].upper(), receipt['checked'], receipt['when'], principal, receipt['evidence']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
