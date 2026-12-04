# Evidence: attendance-report

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check attendance-report`.

## Checks

```yaml
checks:
  - name: attendance-fixture
    run: "python3 code/attendance.py outcome/fixtures/a.csv"
    expect_regex: "S1 88% \\(3\\.5/4\\)\\nS2 38% \\(1\\.5/4\\)  BELOW"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:23 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:23 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:23 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:42 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:57:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:57:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T17:57:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:08:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:08:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:08:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |

## Inputs (fixtures)

- `outcome/fixtures/a.csv`

