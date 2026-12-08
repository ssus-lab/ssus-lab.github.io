---
title: "augax"
code: true
pypi: true
org: ssus
weight: 4
role: "Lead"
repo: "https://github.com/knaaptime/augax"
docs: "https://knaaptime.com/augax/"
aliases: ["/software/pgjax/"]
summary: "Data-augmentation draws for JAX that make a model conditionally Gaussian, inside compiled, scanned, and parallel programs."
---

[augax](https://github.com/knaaptime/augax), formerly pgjax, draws the
auxiliary variables of conditionally Gaussian augmentation as XLA custom calls,
so a Gibbs sampler that needs them runs entirely inside compiled JAX code.
`pg_sample` draws Pólya-Gamma variates, for logit and negative binomial models;
`ks_sample` draws the Kolmogorov scale of the logistic distribution's normal
scale mixture, which makes a logistic latent variable conditionally Gaussian.
Both replace `jax.pure_callback` around a host-side sampler, which pays a round
trip between device and host on every sweep and serializes under `jax.pmap`.
The Pólya-Gamma draws are checked against the distribution's closed-form
moments in every sampling regime.

## Example

```python
import jax
import augax

key = jax.random.key(0)
eta = jax.numpy.linspace(-3, 3, 1000)      # a logit model's linear predictor

@jax.jit
def draw_omega(eta, key):
    return augax.pg_sample(1.0, eta, key)  # Pólya–gamma, one draw per observation

omega = draw_omega(eta, key)
```
