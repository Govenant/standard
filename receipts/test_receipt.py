"""Tests for receipt.py. Run: python3 -m unittest discover -s receipts -v

Every key here is a throwaway made for the test run and deleted after it.
"""
import json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import receipt as R  # noqa: E402

EXAMPLES = sorted((HERE / 'examples').glob('*.json'))
SHIPPED_SIGNERS = HERE / 'allowed_signers'


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


class Keys:
    """A throwaway Ed25519 key and an allowed_signers file naming it."""
    def __init__(self, tmp, name, principal='iii.partners', restrict=True):
        self.key = tmp / name
        subprocess.run(['ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-C', 'throwaway', '-f', str(self.key)], check=True)
        option = ' namespaces="%s"' % R.NAMESPACE if restrict else ''
        self.signers = tmp / (name + '.signers')
        self.signers.write_text(principal + option + ' ' + (tmp / (name + '.pub')).read_text())


def signed(receipt, keys, namespace=None):
    out = dict(receipt, signature='')
    out['signature'] = R.sign(out, keys.key, namespace or R.NAMESPACE)
    return out


class ReceiptTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.a = Keys(self.tmp, 'a')

    def refused(self, receipt, signers=None, why=''):
        with self.assertRaises(R.Invalid) as caught:
            R.check(receipt, signers or self.a.signers)
        self.assertIn(why, str(caught.exception))

    def test_examples_are_one_pass_and_one_fail_and_still_unsigned(self):
        self.assertEqual(sorted(load(p)['result'] for p in EXAMPLES), ['fail', 'pass'])
        for path in EXAMPLES:
            receipt = load(path)
            self.assertEqual(list(receipt), list(R.FIELDS), path.name)
            R.body_of(receipt)
            self.refused(receipt, SHIPPED_SIGNERS, 'unsigned')

    def test_signed_real_receipts_verify(self):
        for path in EXAMPLES:
            self.assertEqual(R.check(signed(load(path), self.a), self.a.signers), 'iii.partners')

    def test_tampering_with_any_field_fails(self):
        for path in EXAMPLES:
            good = signed(load(path), self.a)
            for field in R.FIELDS:
                bad = dict(good)
                if field == 'result':
                    bad[field] = 'pass' if good[field] == 'fail' else 'fail'
                elif field == 'format':
                    bad[field] = 'govenant-receipt/2'
                elif field == 'when':
                    bad[field] = '2026-07-08'
                elif field == 'evidence':
                    bad[field] = good[field] + 'x'
                elif field == 'signature':
                    lines = good[field].split('\n')
                    lines[1] = lines[1][:20] + ('A' if lines[1][20] != 'A' else 'B') + lines[1][21:]
                    bad[field] = '\n'.join(lines)
                else:
                    bad[field] = good[field] + ' x'
                with self.subTest(receipt=path.name, field=field):
                    self.assertNotEqual(bad, good)
                    if field not in ('format', 'signature'):
                        R.body_of(bad)  # still well formed, so the signature is what refuses it
                    self.refused(bad)

    def test_added_or_missing_field_fails(self):
        good = signed(load(EXAMPLES[0]), self.a)
        self.refused(dict(good, note='added'), why='fields')
        for field in R.FIELDS:
            with self.subTest(field=field):
                self.refused({k: v for k, v in good.items() if k != field}, why='fields')

    def test_signature_from_another_namespace_fails(self):
        open_signers = Keys(self.tmp, 'open', restrict=False)
        self.refused(signed(load(EXAMPLES[0]), open_signers, 'wargame-prediction'), open_signers.signers)

    def test_unknown_signer_fails(self):
        b = Keys(self.tmp, 'b')
        self.refused(signed(load(EXAMPLES[0]), b), self.a.signers)

    def test_throwaway_key_is_not_trusted_by_the_shipped_file(self):
        self.refused(signed(load(EXAMPLES[0]), self.a), SHIPPED_SIGNERS)

    def test_badly_formed_values_are_refused(self):
        good = load(EXAMPLES[0])
        for field, value in [('who', 'TBD'), ('authority', ''), ('finding', 'non-ASCII \u2014 dash'), ('checked', 'two\nlines'),
                             ('result', 'passed'), ('when', 'July 7'), ('when', '2026-02-30'), ('when', '2026-07-07T10:00:00+01:00'),
                             ('evidence', 'http://example.com/'), ('format', 'govenant-receipt/2'), ('signature', 5)]:
            with self.subTest(field=field, value=value):
                with self.assertRaises(R.Invalid):
                    R.body_of(dict(good, **{field: value}))
        R.body_of(dict(good, when='2026-07-07T10:00:00Z'))

    def test_canonical_bytes_are_sorted_compact_json_without_signature(self):
        receipt = load(EXAMPLES[0])
        body = R.body_of(receipt)
        self.assertNotIn('signature', body)
        self.assertEqual(R.canonical(body), json.dumps(body, sort_keys=True, separators=(',', ':')).encode())

    @unittest.skipUnless(shutil.which('jq'), 'jq is not installed')
    def test_readme_route_without_python_verifies_and_catches_tampering(self):
        good = signed(load(EXAMPLES[1]), self.a)
        for receipt, expect in [(good, 0), (dict(good, result='fail'), 255)]:
            path = self.tmp / 'r.json'
            path.write_text(json.dumps(receipt, indent=2))
            sig = subprocess.run(['jq', '-r', '.signature', str(path)], capture_output=True, check=True).stdout
            (self.tmp / 'r.sig').write_bytes(sig)
            body = subprocess.run(['jq', '-cjS', 'del(.signature)', str(path)], capture_output=True, check=True).stdout
            if expect == 0:
                self.assertEqual(body, R.canonical(R.body_of(receipt)))
            done = subprocess.run(['ssh-keygen', '-Y', 'verify', '-f', str(self.a.signers), '-I', 'iii.partners',
                                   '-n', R.NAMESPACE, '-s', str(self.tmp / 'r.sig')], input=body, capture_output=True)
            self.assertEqual(done.returncode, expect, done.stderr)

    def test_command_line(self):
        def run(*args):
            return subprocess.run([sys.executable, str(HERE / 'receipt.py'), *map(str, args)], capture_output=True, text=True)
        path = self.tmp / 'r.json'
        shutil.copy(EXAMPLES[0], path)
        done = run('check', path)
        self.assertEqual((done.returncode, done.stdout), (1, ''))
        self.assertIn('INVALID', done.stderr)
        self.assertEqual(run('sign', '--key', self.a.key, path).returncode, 0)
        self.assertTrue(load(path)['signature'].startswith('-----BEGIN SSH SIGNATURE-----'))
        done = run('check', path, '--signers', self.a.signers)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn('VALID receipt: result FAIL', done.stdout)
        self.assertIn('iii.partners', done.stdout)
        self.assertEqual(run('check', path).returncode, 1)
        receipt = load(path)
        path.write_text(json.dumps(dict(receipt, when='2026-07-06'), indent=2))
        self.assertEqual(run('check', path, '--signers', self.a.signers).returncode, 1)


if __name__ == '__main__':
    unittest.main()
