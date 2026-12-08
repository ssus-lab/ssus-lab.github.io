---
title: "Mostly Weightless Geographically Weighted Regression"
status: "Current"
venue: "Geographical Analysis, under review"
weight: 35
areas: ["methods"]
summary: "When places interact, geographically weighted regression maps a constant effect as though it varied."
image: "img/fig/gwr-chicago.webp"
image_dark: "img/fig/gwr-chicago-dark.webp"
alt: "Two maps of Chicago's census tracts. On the left, the true effect, one uniform color. On the right, the effect GWR maps: near the true value on average in the west, and well above it across the east side along the lake."
card_image: "img/fig/gwr-card.webp"
card_image_dark: "img/fig/gwr-card-dark.webp"
card_alt: "Map of Chicago's census tracts colored by GWR's estimated effect, which rises toward the lake although the true effect is the same everywhere."
caption: "One simulated outcome on Chicago's census tracts. A tract's own covariate has an effect of one everywhere (left), and the covariate also spills over to neighboring tracts. In the east, where the covariate is spatially autocorrelated, GWR folds part of the spillover into its coefficients (right), which average 1.33."
---

Geographically weighted regression (GWR) is among the most widely used tools in
spatial analysis, and analysts routinely treat its maps of local coefficients as
maps of local effects. When units interact, as most social science theory
implies, the coefficients cannot be interpreted that way. A GWR
coefficient absorbs part of any spillover, in proportion to the covariate's local
autocorrelation, so the coefficients vary across the map where the effect is
constant. GWR's own test of spatial variability then certifies the variation as
real.

Simulations on a lattice and on Chicago's census tracts show the bias, its
persistence as the map grows, and the same artificial variation in multiscale
GWR. Specifying the process works better: standard specification tests detect
the misspecification, and a model that includes the spillover recovers the
effect.
