# iban-validator

Validate IBANs **offline**: structure, country-specific length, and the
ISO 13616 mod-97 checksum that catches typos before a transfer bounces.
Batch mode reads one IBAN per line from stdin. Zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/iban-validator
cd iban-validator
python3 iban_validator.py "DE89 3704 0044 0532 0130 00"
python3 iban_validator.py < examples/ibans.txt   # third line is a typo
```

Exit code `1` if any IBAN is invalid. Note: a valid checksum means the
number is well-formed, not that the account exists.

## Tests

```bash
python3 -m unittest -v
```
