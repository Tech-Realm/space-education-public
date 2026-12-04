# Evidence: lesson-plan-outline

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check lesson-plan-outline`.

## Checks

```yaml
checks:
  - name: lesson-40
    run: "python3 code/lesson.py --topic Fractions --minutes 40 --objective 'Add fractions with like denominators'"
    expect_regex: "Students will be able to add fractions[\\s\\S]*exit ticket[\\s\\S]*total 40"
  - name: lesson-55
    run: "python3 code/lesson.py --topic Photosynthesis --minutes 55 --objective 'Explain inputs and outputs'"
    expect_regex: "total 55"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:24 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T00:17:24 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:24 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T10:11:44 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:57:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.51 |
| 2026-12-04T17:57:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T17:57:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T18:08:52 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:08:52 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:08:53 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.46 |

