---
title: "bayesplain"
code: true
pypi: true
org: ssus
weight: 5
role: "Lead"
repo: "https://github.com/knaaptime/bayesplain"
docs: "https://knaaptime.com/bayesplain/dev/"
cite: "10.5281/zenodo.22801019"
summary: "The Bayesian version of the tests an introductory statistics course teaches, printed beside the conventional test."
---

[bayesplain](https://github.com/knaaptime/bayesplain) covers proportions, means,
contingency tables, correlation, and group comparisons. Every result appears
next to the conventional test, so students can read the two side by side.

## Example

```python
import bayesplain as bp

# eviction filings in two districts
res = bp.compare_proportions(
    successes=[34, 51],
    n=[220, 240],
    labels=["District A", "District B"],
)
print(res.summary())   # the posterior, beside the conventional test
```
