# GOVENANT receipt: format `govenant-receipt/1`

One small signed record of one check. Anyone can verify it with no account and no help from the
steward: all you need is a copy of this repository and OpenSSH.

The standard already asks for receipts (the trust receipt in
[Part 11 §11.6](../standard/11-UI-SURFACES.md) and [Part 12](../standard/12-PORTING-GUIDE.md) row 24).
This page fixes one portable shape for a single check. It adds no rule to the standard.

## The fields (all required, no others)

| Field | Holds |
|---|---|
| `format` | `govenant-receipt/1` |
| `who` | who did the check |
| `authority` | under whose authority it was done |
| `checked` | what was checked, as one question |
| `result` | `pass` or `fail` |
| `finding` | what was found, in one line |
| `when` | when the check happened (not when it was signed): `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM:SSZ`, UTC |
| `evidence` | one `https://` link where you can check the claim yourself |
| `signature` | an OpenSSH signature over every other field |

Every value except `signature` is printable ASCII on one line. Empty values and placeholders
(`TBD`, `unknown` and the like) are refused.

**What is signed:** the receipt without `signature`, as JSON with sorted keys and no whitespace.
The signature is made with `ssh-keygen -Y sign -n govenant-receipt`. That namespace stops a
signature made for any other purpose from passing as a receipt.

## Check a receipt

```sh
python3 receipts/receipt.py check receipts/examples/2026-07-07-act-ii-performed.json
```

It prints `VALID receipt: …` and exits 0, or prints `INVALID: <reason>` and exits 1. It needs
Python 3.7+ and OpenSSH 8.2+, which macOS, Linux and Windows 10+ ship. It installs nothing and
contacts no server.

Without Python, using `jq` and OpenSSH (this checks the signature only, not the field rules):

```sh
R=receipts/examples/2026-07-07-act-ii-performed.json
jq -r .signature "$R" > receipt.sig
jq -cjS 'del(.signature)' "$R" | ssh-keygen -Y verify -f receipts/allowed_signers -I iii.partners -n govenant-receipt -s receipt.sig
```

Changing any byte of any field makes both checks fail.

## What VALID means

- A key listed in [`allowed_signers`](allowed_signers) signed exactly these fields. Trust in that
  key comes from this public file and its git history, not from anything we serve.
- VALID does not make the finding true. The `evidence` link is where you check the claim itself.
- A receipt for a failure is exactly as valid as a receipt for a pass. We publish both.

## The receipts in this folder

These are two real receipts from iii.partners' own work, taken from the published audits of its own
agent organization ([the three audits](https://govenantstandard.org/three-audits/)):

| Receipt | Result |
|---|---|
| [2026-07-07-act-ii-performed.json](examples/2026-07-07-act-ii-performed.json) | fail: the permission gate had fired once in system history |
| [2026-07-13-act-iii-alive.json](examples/2026-07-13-act-iii-alive.json) | pass: one governed action traced by ID to a verified outcome |

**Not signed yet.** No production key exists. `allowed_signers` lists no key, so both receipts check
INVALID (`unsigned`) today. That is deliberate: an unsigned receipt must never pass. Once the
steward's public key is in `allowed_signers`, the steward signs both receipts with
`python3 receipts/receipt.py sign --key <private key> receipts/examples/*.json`.

## Tests

```sh
python3 -m unittest discover -s receipts -v
```

The tests sign both real receipts with a throwaway key made for the run. They then change every
field, one at a time, and require each change to fail. They also refuse a signature from another
namespace, a key not on the list, extra or missing fields, and the shipped list, which trusts no key
yet.
