---
title: "neighbayes"
code: true
pypi: true
org: ssus
weight: 1
role: "Lead"
repo: "https://github.com/knaaptime/neighbayes"
docs: "https://knaaptime.com/neighbayes/dev/"
summary: "Bayesian estimation of spatial econometric models in Python: cross-sections, discrete outcomes, panels, and flows."
---

[neighbayes](https://github.com/knaaptime/neighbayes) fits spatial econometric
models by Bayesian estimation, some fifty model classes behind one formula
interface: the cross-sectional family (SAR, SEM, SDM, SDEM, and SLX); spatial
logit, probit, tobit, negative binomial, and zero-inflated models; fixed-,
random-, and dynamic-effects panels; and origin–destination flows. Fitted models
report direct, indirect, and total effects with their posterior intervals, and
carry the [Bayesian Lagrange-multiplier diagnostics]({{< relref "/projects/lmbayes" >}}).
The [log-determinant methods]({{< relref "/projects/logdet" >}}) keep the
Jacobian cheap enough for a model of every U.S. census tract. It builds on PyMC,
and an optional JAX backend runs its Gibbs samplers on the sparse solvers of
[sparsax]({{< relref "/software/sparsax" >}}) and the augmentation draws of
[augax]({{< relref "/software/augax" >}}).

## Example

```python
from libpysal.graph import Graph
from neighbayes.dgp import simulate_sar
from neighbayes.models import OLS, SAR

gdf = simulate_sar(n_side=20, beta=[1, 0.4, 2.5], rho=0.6, create_gdf=True)
W = Graph.build_contiguity(gdf).transform("r")

ols = OLS(formula="y ~ -1 + X_0 + X_1 + X_2", W=W, data=gdf)
ols.fit()
ols.spatial_diagnostics_decision()   # which spatial model the tests point to

sar = SAR(formula="y ~ -1 + X_0 + X_1 + X_2", W=W, data=gdf)
sar.fit()
sar.impacts()                        # direct, indirect, and total effects
```
