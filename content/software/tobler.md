---
title: "tobler"
code: true
pypi: true
org: pysal
weight: 2
role: "Lead"
repo: "https://github.com/pysal/tobler"
docs: "https://pysal.org/tobler/"
cite: "10.5281/zenodo.3386576"
summary: "Areal interpolation, dasymetric mapping, change of support, and small area estimation."
---

[tobler](https://github.com/pysal/tobler) moves data between incompatible
geographies: from census tracts to school attendance zones, from one decade's
boundaries to another's, with auxiliary data to improve the estimates.

## Example

```python
import geopandas as gpd
from libpysal import examples
from tobler.area_weighted import area_interpolate

examples.load_example("Charleston1")
examples.load_example("Charleston2")
tracts = gpd.read_file(examples.get_path("sc_final_census2.shp")).to_crs(32617)
zips = gpd.read_file(examples.get_path("CharlestonMSA2.shp")).to_crs(32617)

# tract counts and medians, estimated for each ZIP code
est = area_interpolate(
    tracts, zips,
    extensive_variables=["TOT_POP"],
    intensive_variables=["HH_INC"],
)
```
