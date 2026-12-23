# awesome-solidity

**Developer preview · MIT**

## Purpose

Model checks-effects-interactions ordering for a guarded withdrawal. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [Solidity security considerations](https://docs.soliditylang.org/en/latest/security-considerations.html)
- [Ethereum smart contracts](https://ethereum.org/developers/docs/smart-contracts/)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

This Python state model is not Solidity bytecode and has no signatures, EVM, gas, tokens, oracle, network or real funds. It is not a security audit.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

