# Evidence: quiz-from-question-bank

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check quiz-from-question-bank`.

## Checks

```yaml
checks:
  - name: quiz-reproducible
    run: "python3 code/quiz.py outcome/fixtures/bank.json --n 3 --seed 7 > out1.txt; python3 code/quiz.py outcome/fixtures/bank.json --n 3 --seed 7 > out2.txt; cmp out1.txt out2.txt && echo same; rm -f out1.txt out2.txt"
    expect_regex: "^same"
  - name: quiz-key-valid
    run: "python3 code/quiz.py outcome/fixtures/bank.json --n 4 --seed 3 | python3 -c \"import sys,re;t=sys.stdin.read();key=re.search(r'KEY v1: (.*)',t).group(1).split();blocks=re.split(r'\\n\\d+\\. ',t)[1:];good={'2+3?':'5','Capital of Pakistan?':'Islamabad','H2O is?':'Water','7x8?':'56'};ok=all(re.search(r'%s\\) (.*)'%k,b).group(1)==good[b.split(chr(10))[0]] for k,b in zip(key,blocks));print('keys ok' if ok else 'keys BAD')\""
    expect_regex: "keys ok"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:25 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T00:17:25 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.22 |
| 2026-12-04T00:17:26 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.59 |
| 2026-12-04T10:11:44 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.5 |
| 2026-12-04T17:57:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.77 |
| 2026-12-04T17:57:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.64 |
| 2026-12-04T17:57:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.44 |
| 2026-12-04T18:08:54 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.5 |
| 2026-12-04T18:08:54 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.5 |
| 2026-12-04T18:08:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 1.29 |

## Inputs (fixtures)

- `outcome/fixtures/bank.json`

