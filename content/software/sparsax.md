---
title: "sparsax"
code: true
pypi: true
org: ssus
weight: 3
role: "Lead"
repo: "https://github.com/knaaptime/sparsax"
docs: "https://knaaptime.com/sparsax/"
summary: "Sparse direct solvers for JAX and PyMC, backed by SuiteSparse: factorizations, solves, and log-determinants that run natively inside compiled code."
---

[sparsax](https://github.com/knaaptime/sparsax) exposes SuiteSparse's CHOLMOD
(Cholesky, for symmetric positive definite matrices) and KLU and UMFPACK (LU,
for general matrices) to JAX as XLA custom calls. A sparse factorization
therefore runs at native speed inside `jax.jit`, `lax.scan`, and
`lax.fori_loop`, with no Python callback and no round trip between device and
host on each iteration. An optional PyTensor frontend gives PyMC the same
CHOLMOD core, so its NUTS sampler can differentiate through the sparse solve and
log-determinant.

## Example

```python
import jax
import scipy.sparse as sp
import sparsax

jax.config.update("jax_enable_x64", True)

# a sparse precision matrix with 10,000 rows
n = 10_000
Q = sp.diags([-1.0, 2.1, -1.0], [-1, 0, 1], shape=(n, n)).tocoo()
b = jax.numpy.ones(n)

x = sparsax.solve(Q.row, Q.col, Q.data, b)
logdet = sparsax.logdet(Q.row, Q.col, Q.data, n=n)
```
