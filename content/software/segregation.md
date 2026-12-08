---
title: "segregation"
code: true
pypi: true
org: pysal
weight: 1
role: "Lead"
repo: "https://github.com/pysal/segregation"
docs: "https://pysal.org/segregation/"
cite: "10.21105/joss.11126"
summary: "Segregation measurement: single-group, multigroup, and local indices, spatial and aspatial, with inference and decomposition."
---

[segregation](https://github.com/pysal/segregation) implements the segregation
literature's indices with the statistical machinery to compare them: inference
by simulation, decomposition of differences, and spatial versions of the
classic measures. Described in the
[Journal of Open Source Software](https://doi.org/10.21105/joss.11126) (2026).

## Example

```python
import geopandas as gpd
from libpysal import examples
from segregation.inference import SingleValueTest
from segregation.singlegroup import Dissim

examples.load_example("Sacramento1")
tracts = gpd.read_file(examples.get_path("sacramentot2.shp"))

D = Dissim(tracts, group_pop_var="BLACK", total_pop_var="TOT_POP")
print(D.statistic)
print(SingleValueTest(D).p_value)   # could an even city produce it by chance?
```
