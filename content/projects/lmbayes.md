---
title: "A Bayesian Lagrange-Multiplier Framework for Spatial Cross-Section, Panel and Flow Models"
status: "Current"
venue: "Spatial Economic Analysis, 2026"
weight: 40
areas: ["methods"]
software: ["neighbayes"]
summary: "Bayesian counterparts of the Lagrange-multiplier tests that spatial econometrics uses to choose a specification."
image: "img/fig/lmbayes-columbus.webp"
image_dark: "img/fig/lmbayes-columbus-dark.webp"
alt: "Chart of five Bayesian Lagrange-multiplier statistics beside their 5 percent critical values. LM-Lag, LM-Error, and the joint test exceed theirs; the robust lag and error tests do not."
card_image: "img/fig/lmbayes-card.webp"
card_image_dark: "img/fig/lmbayes-card-dark.webp"
card_alt: "Five test statistics drawn as bars beside their critical values: three exceed them and two do not."
caption: "The Bayesian LM tests of an OLS model of the Columbus crime data, each evaluated at the posterior mean of the OLS fit, with its 5% χ² critical value (tick). With an intercept and a row-standardized weights matrix, the joint LM-SDM and LM-SLX-Error tests are one statistic, so they share a row. LM-Lag exceeds LM-Error and neither robust test rejects, so the decision tree selects the spatial lag model."
---

Lagrange-multiplier tests are the standard misspecification diagnostics of
spatial econometrics, but models fit by Markov chain Monte Carlo have had no
equivalent: analysts either refit a frequentist model at the posterior mean or
compare marginal likelihoods, which is expensive. In the Bayesian framework the
paper develops, an analyst fits only the restricted model, then tests for the
spatial terms that model omits. The framework covers cross-sectional
models, the spatial Durbin family, static spatial panels, and origin–destination
flows.

The tests ship in [neighbayes]({{< relref "/software/neighbayes" >}}), which
computes each statistic at the posterior mean of the restricted model and
combines them into a decision tree for specification search.
