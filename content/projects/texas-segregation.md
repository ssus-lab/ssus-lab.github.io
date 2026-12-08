---
title: "Zoning and Segregation in Principal Cities and Suburbs: Another Look at the Examples of Houston and Dallas, Texas"
status: "Current"
venue: "Annals of Regional Science, under review"
weight: 45
areas: ["sorting", "policy"]
software: ["segregation"]
summary: "Houston's lack of zoning is the standing natural experiment in land-use scholarship; re-run the comparison inside each metropolis, principal city against suburbs, and the answer changes."
image: "img/fig/texas-cities.webp"
image_dark: "img/fig/texas-cities-dark.webp"
alt: "Two maps of census tracts shaded by the share of residents who are non-Hispanic Black, Dallas–Fort Worth at left and Houston at right, each principal city outlined in orange. The city of Dallas covers a small part of its metro and holds 18 percent of its residents; the city of Houston, a large, irregular area at the center of its metro, holds 33 percent."
card_image: "img/fig/texas-card.webp"
card_image_dark: "img/fig/texas-card-dark.webp"
card_alt: "Two maps of Black population share around Dallas and Houston, each principal city's jagged boundary outlined in orange."
caption: "Share of residents who are non-Hispanic Black, by census tract, ACS 2017–2021, in the Dallas–Fort Worth and Houston metropolitan areas, each principal city outlined. The city of Dallas holds 18 percent of its metro's residents, the city of Houston 33 percent."
---

Houston has no zoning, and that fact has made it the standing natural
experiment in land-use scholarship: compare Houston with a zoned peer, and
whatever differs is attributed to zoning. In 2001 Christopher Berry compared
Houston with Dallas, found nearly the same Black–White dissimilarity in the two
regions, and concluded that zoning had not made Dallas more segregated.

The comparison is pitched at the wrong scale. Zoning is a municipal
instrument, and its effect operates through competition among jurisdictions
*within* a metropolis, the sorting the Tiebout mechanism describes, not
through differences *between* metropolises, which average the mechanism away.
Dividing each region into its principal city and its suburbs also shows that
the two cities make a poor pair: the city of Houston holds a third of its
region's residents, the city of Dallas under a fifth.

The replication uses 1990 census and 2021 ACS tracts, Black–White throughout,
and the spatial information theory index, whose additive decomposition divides
a region's segregation between its principal city and its suburbs. Each
comparison is tested by comparative spatial inference with 10,000
permutations. Between metropolises, Berry's result holds in both years. Inside
each region, the city–suburb test distinguishes Houston from Dallas: in 1990
both principal cities were significantly more segregated than their suburbs; by
2021 the city of Dallas remains so, and the city of Houston no longer is. The
two regions shared three decades of macroeconomic change under different
land-use regimes. The analysis runs in the lab's [segregation
package]({{< relref "/software/segregation" >}}).