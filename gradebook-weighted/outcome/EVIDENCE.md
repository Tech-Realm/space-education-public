# Evidence: gradebook-weighted

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check gradebook-weighted`.

## Checks

```yaml
checks:
  - name: grades-fixture
    run: "python3 code/grades.py outcome/fixtures/s.csv outcome/fixtures/w.json"
    expect_regex: "S1 89\\.5 B\\nS2 69\\.5 D\\nS3 30\\.0 F"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:24 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:24 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:17:24 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T10:11:43 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:57:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 3.24 |
| 2026-12-04T17:57:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T17:57:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:08:49 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:08:51 | python-stdlib | default | darwin-a8f040c2 | PASS | 1.02 |
| 2026-12-04T18:08:51 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.5 |

## Inputs (fixtures)

- `outcome/fixtures/s.csv`
- `outcome/fixtures/w.json`

