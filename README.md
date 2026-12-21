# Security as Code

`security-as-code` explores how to represent threat models, hardening baselines, detection rules, secure defaults, and security-review checks as version-controlled, reviewable, testable, auditable, and agent-operable source material.

## Working Definition

`Security-as-Code` means treating threat models, hardening baselines, detection rules, secure defaults, and security-review checks as canonical operational state expressed through files, schemas, examples, tests, and reviewable change history.

## Goals

- Define the domain clearly.
- Collect prior art and examples.
- Provide reusable schemas and templates.
- Support human review and agent execution.
- Preserve auditability, provenance, and governance boundaries.

## Non-Goals

- This repo is not a universal standard.
- This repo is not legal, operational advice, or platform policy.
- This repo does not canonize HUMMBL/BaseN/Ownward concepts unless explicitly marked and audited.

## Packet status

- `seed` -> `v0.1-draft`

## v0.1 packet locations

- Boundary: [`docs/policy/v0.1-boundary.md`](docs/policy/v0.1-boundary.md)
- Schema: [`schemas/security-as-code-v0.1.json`](schemas/security-as-code-v0.1.json)
- Example: [`examples/security-check-v0.1.example.json`](examples/security-check-v0.1.example.json)
- Fixtures: [`fixtures/valid/security-check-v0.1.valid.json`](fixtures/valid/security-check-v0.1.valid.json), [`fixtures/invalid/security-check-v0.1.invalid.json`](fixtures/invalid/security-check-v0.1.invalid.json)
- Receipt: [`receipts/security-as-code-v0.1-packet-receipt.md`](receipts/security-as-code-v0.1-packet-receipt.md)

## Validate the v0.1 packet

From the repository root, use Python 3.12 in a virtual environment.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: --require-hashes -r tests/requirements.txt
.venv/bin/python -m unittest -v tests/test_security_packet.py
```

The tests check the schema, accept the example and valid fixture, and compare
the invalid fixture's errors by field and schema rule. They also remove each
required receipt in turn to confirm the schema rejects the incomplete packet.
After dependency installation the tests run offline.

A pass describes the structure of the checked JSON files. It does not run the
security checks described in the packet, verify evidence, or grant approval.

## Status

Public seed repository. Initial executable packet in progress as `seed` -> `v0.1-draft`.

## HUMMBL Ecosystem

This repo is part of the [HUMMBL](https://github.com/hummbl-io) AI governance architecture.

| Repo | Purpose |
|------|---------|
| [hummbl-governance](https://github.com/hummbl-io/hummbl-governance) (internal repo — fleet members only) | Governance runtime — kill switch, circuit breaker, cost governor, 34 primitives |
| [mcp-server](https://github.com/hummbl-io/mcp-server) (internal repo — fleet members only) | MCP server for Base120 mental models — 120 reasoning operators for Claude/Cursor |
| [base120](https://github.com/hummbl-io/base120) (internal repo — fleet members only) | 120 mental models for structured reasoning — stdlib-only Python library |
| [crab](https://github.com/hummbl-io/crab) (internal repo — fleet members only) | CRAB protocol — Check, Reason, Act, Bus for multi-agent turn execution |
| [docs](https://github.com/hummbl-io/docs) (internal repo — fleet members only) | Canonical public documentation — Mintlify-powered |
| [hummbl-toolkit](https://github.com/hummbl-io/hummbl-toolkit) (internal repo — fleet members only) | HUMMBL utility toolkit |

Learn more at [hummbl.io](https://www.hummbl.io).

---

## Author

**Reuben Bowlby** — Founder, [HUMMBL](https://github.com/hummbl-io)

- GitHub: [@hummbl-io](https://github.com/hummbl-io)
- X/Twitter: [@ReubenBowlby](https://x.com/ReubenBowlby)
- LinkedIn: [reuben-bowlby](https://www.linkedin.com/in/reuben-bowlby/)
- Website: [hummbl.io](https://www.hummbl.io)

## License

Apache-2.0. See [LICENSE](LICENSE).
