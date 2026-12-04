# Evidence: readability-score

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check readability-score`.

## Checks

```yaml
checks:
  - name: easy
    run: "python3 code/readability.py outcome/fixtures/easy.txt"
    expect_regex: "flesch (9\\d|1\\d\\d)\\.\\d grade -?[0-2]\\.\\d"
  - name: hard
    run: "python3 code/readability.py outcome/fixtures/hard.txt"
    expect_regex: "flesch -?\\d+\\.\\d grade (1[6-9]|[2-9]\\d)\\.\\d"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:26 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:26 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T00:17:27 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T10:11:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:57:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.44 |
| 2026-12-04T17:57:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.31 |
| 2026-12-04T17:57:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.95 |
| 2026-12-04T18:08:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.38 |
| 2026-12-04T18:08:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T18:08:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |

## Inputs (fixtures)

- `outcome/fixtures/easy.txt`
- `outcome/fixtures/hard.txt`

