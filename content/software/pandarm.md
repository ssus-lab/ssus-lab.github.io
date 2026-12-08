---
title: "pandarm"
code: true
pypi: true
org: oturns
weight: 2
role: "Lead"
repo: "https://github.com/oturns/pandarm"
docs: "https://oturns.github.io/pandarm/"
cite: "10.5281/zenodo.18728076"
summary: "The pandas routing machine: travel network analysis on contraction hierarchies, with a pandas interface."
---

[pandarm](https://github.com/oturns/pandarm) computes accessibility and shortest
paths on large travel networks using contraction hierarchies from OSRM. It is a
fork of `pandana` that restores compatibility with numpy 2 and the current
pydata stack.

## Example

```python
import osmnx as ox
import pandarm

place = "Irvine, California"
net = pandarm.Network.from_gdf(ox.geocode_to_gdf(place))   # walkable streets
parks = ox.features_from_place(place, {"leisure": "park"}).centroid

# walking distance, in meters, from every intersection to its nearest park
net.set_pois("parks", 1600, 1, parks.x, parks.y)
distance = net.nearest_pois(1600, "parks", num_pois=1)
```
