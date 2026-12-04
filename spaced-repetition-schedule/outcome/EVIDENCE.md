# Evidence: spaced-repetition-schedule

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check spaced-repetition-schedule`.

## Checks

```yaml
checks:
  - name: sm2-fixture
    run: "python3 code/sm2.py --grades 5,5,5,2,4"
    expect_regex: "grade 5 interval 1 ef 2\\.60[\\s\\S]*grade 5 interval 6 ef 2\\.70[\\s\\S]*grade 5 interval 16 ef 2\\.80[\\s\\S]*grade 2 interval 1 ef 2\\.48[\\s\\S]*grade 4 interval 1 ef 2\\.48"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:27 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:27 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T00:17:27 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T10:11:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:57:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.39 |
| 2026-12-04T17:57:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T17:57:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.82 |
| 2026-12-04T18:08:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:08:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:08:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |

