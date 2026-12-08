---
title: "locpick"
code: true
pypi: true
org: ssus
weight: 2
role: "Lead"
repo: "https://github.com/knaaptime/locpick"
summary: "Discrete choice models of location decisions: households, individuals, or firms choosing among places."
---

[locpick](https://github.com/knaaptime/locpick) models location and destination
choice, where individuals, households, or firms choose among spatially defined
alternatives such as neighborhoods, jobs, housing units, or transit stops. One
estimator composes the multinomial, nested, and mixed logit, and attaches space
to any of them in two ways: as correlation among nearby alternatives, the
spatially correlated logit, which keeps closed-form choice probabilities and
reduces to the multinomial logit when its spatial parameter is one; or as an
autoregressive structure in the systematic utility of the alternatives. Sampled
alternative sets are built for problems of 100,000 choosers and thousands of
alternatives. It is written in JAX.

## Example

```python
from locpick import ChoiceModel, simulate_scl

# 2,000 choosers, 40 places, and unobserved similarity between neighbors
sim = simulate_scl(n_obs=2000, n_alts=40, rho=0.7, seed=42,
                   alt_params={"cost": -0.5, "time": -0.2})

model = ChoiceModel(sim.choice_table, formula="cost + time - 1", graph=sim.adjacency)
result = model.fit()
print(result.summary())
```
