# AI assistant 2: initial test-generation prompt

- Assistant/model: GPT-6.1-terra
- Date: 2026-12-14
- Stage: initial suite, before coverage analysis

## Prompt

Read the specification in `calc.py` and write an initial pytest suite using the
specification as the oracle. Cover representative equivalence partitions,
boundary values, and invalid input paths for each function. Use pytest
parametrization where cases have the same structure. Include a check just above
the specified lab-score upper bound. If an assertion exposes an existing
implementation disagreement with the specification, retain the specification's
expected behavior and mark that case `xfail(strict=True)` so an unexpected fix
is visible. Do not change the implementation.

This prompt was written for this initial suite; no coverage results informed it.

## Follow-up prompt: quality after coverage feedback

The initial suite measured calc.py at Line 39/39=100.0%, Branch
30/30=100.0%, with no missing lines or branches. Add a small number of
quality-focused tests beyond structural coverage, such as GPA invariance under
reordering or duplication, scholarship monotonicity as GPA and credits rise,
and exact composition of total score. Keep the existing tests and implementation
unchanged.
