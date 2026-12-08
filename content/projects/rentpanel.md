---
title: "Space Is Not a Control Group: Quasi-Experimental Design in the Presence of Spatial Dependence"
status: "Current"
weight: 20
venue: "Journal of Regional Science, revise and resubmit"
areas: ["structure", "methods"]
summary: "Why difference-in-differences cannot recover the effect of a treatment defined by location, and the spatial fixed-effects design that can."
image: "img/fig/rentpanel-effect.webp"
image_dark: "img/fig/rentpanel-effect-dark.webp"
alt: "Two panels from a Monte Carlo experiment, each plotted against the spatial structure of unit heterogeneity. The within-unit design recovers the true spatial parameter of 0.5 and the true treatment effect of 10 at every level of structure. The between-group design's spatial parameter rises to about 0.92 and its treatment effect falls to about 3."
card_image: "img/fig/rentpanel-card.webp"
card_image_dark: "img/fig/rentpanel-card-dark.webp"
card_alt: "Two lines from one starting point: the within-unit treatment effect stays flat and the between-group estimate falls steadily."
caption: "Monte Carlo on a 24 × 24 lattice, 500 replicates per setting, with treatment assigned as a contiguous block, a true spatial parameter of 0.5, and a true treatment effect of 10 (dashed). Markers are medians and lines span the 5th to 95th percentiles. As unit heterogeneity gains spatial structure, the between-group design's spatial parameter absorbs it and its treatment effect falls, while the within-unit design recovers both."
---

Applied work estimates the effect of a place-based treatment, such as a new
transit line or a regulatory boundary, by comparing treated places with
untreated places, through difference-in-differences or unit fixed effects. The two designs return identical estimates in a balanced panel with
common timing, so the choice between them is treated as immaterial. Under
spatial dependence they are different estimators. Spatial
difference-in-differences, the remedy the spatial literature increasingly
offers, conditions on groups rather than on units. It leaves part of the unit
heterogeneity in the residual, the spatial lag absorbs it wherever it is
spatially structured, and an exact identity passes the resulting error in the
spatial parameter into the treatment effect.

In housing markets unit heterogeneity includes location quality, so it is
spatially structured. When treatment is defined by location, only a spatial
model with unit fixed effects recovers the effect. In simulation, with strongly
structured heterogeneity and a true effect of 10, spatial
difference-in-differences returns 2.96; for an outcome with no spatial
dependence at all, it reports a spatial parameter of 0.742. Location fixed
effects shrink the bias only partway.

On Montgomery County rents around the announcement of the Purple Line, a
light-rail line in suburban Maryland, the between-group design returns the
larger spatial parameter in all 124 comparisons. The announcement's effect is unidentified under the aspatial design and under
spatial difference-in-differences, and because units in one building share a
location, an effect on units cannot be separated from an effect on the
buildings that contain them.
