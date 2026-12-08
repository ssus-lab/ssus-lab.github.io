---
title: "netweave"
code: true
pypi: true
org: oturns
weight: 3
role: "Lead"
repo: "https://github.com/oturns/netweave"
summary: "Transit and pedestrian networks woven into one routable multimodal graph for accessibility analysis."
---

[netweave](https://github.com/oturns/netweave) joins GTFS transit schedules and
OpenStreetMap pedestrian networks into one routable graph. It finds and
downloads the feeds that serve a study area, builds the transit network for a
chosen day and time window, and connects each stop to the streets around it. The
result is a [pandarm]({{< relref "/software/pandarm" >}}) network measured in
minutes, so walking, waiting, and riding can be compared directly.

## Example

```python
import geopandas as gpd
import netweave as nw
import pandarm

area = gpd.read_file("study_area.gpkg")
streets = pandarm.Network.from_gdf(area)

# the transit feeds that serve the area (needs a free Transitland API key)
feed = nw.fetch_feeds(polygon=area)
transit = nw.create_transit_network(
    feed, day="monday", timerange=("07:00:00", "10:00:00"), prune=area
)

net = nw.integrate(transit, streets)   # one network, in minutes
```
