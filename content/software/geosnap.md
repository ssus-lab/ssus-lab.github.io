---
title: "geosnap"
code: true
pypi: true
org: oturns
weight: 1
role: "Lead"
repo: "https://github.com/oturns/geosnap"
docs: "https://oturns.github.io/geosnap-guide/"
cite: "10.5281/zenodo.3526163"
summary: "The Geospatial Neighborhood Analysis Package: exploring, modeling, and visualizing the social context and spatial extent of neighborhoods and regions over time."
---

[geosnap](https://github.com/oturns/geosnap) brings census and other public
data, boundary harmonization, geodemographic clustering and regionalization, and
models of neighborhood change into one spatiotemporal pipeline. Its guide is at
[oturns.github.io/geosnap-guide](https://oturns.github.io/geosnap-guide).

## Example

```python
from geosnap import DataStore
from geosnap.analyze import cluster
from geosnap.io import get_acs

dc = get_acs(DataStore(), state_fips="11", years=[2021], level="tract")

# neighborhood types, from income, rent, and education
columns = ["median_household_income", "median_contract_rent", "p_edu_college_greater"]
types = cluster(dc, columns=columns, method="kmeans", n_clusters=5)
types.plot("kmeans", categorical=True)
```
