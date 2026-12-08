---
title: "Spatial Science and Urban Systems"
statement: "Computational social science focused on the spatial organization of neighborhoods, cities, and regions"
# Three ways into the work, each with examples rather than a boundary; the
# methods that serve all three sit in one row beneath them. The areas are
# subjects, not lists of projects, which change. Each `key` matches the `areas`
# of project pages only to pick the home page's three project cards: the
# first-weighted project in each area.
areas:
  - name: "Structure and Form"
    key: "structure"
    icon: "structure"
    text: "How land, housing, and jobs are arranged across a region."
    examples: ["Land and housing markets", "Economic geography", "Agglomeration", "Urban form"]
  - name: "Sorting and Change"
    key: "sorting"
    icon: "sorting"
    text: "Who lives where, and how neighborhoods change."
    examples: ["Residential sorting", "Segregation", "Income polarization", "Neighborhood change", "Neighborhood effects"]
  - name: "Access and Policy"
    key: "policy"
    icon: "inequality"
    text: "Who can reach what, and how public decisions change it."
    examples: ["Access to opportunity", "Schools", "Public health", "Transportation", "Fair housing", "Zoning"]
methods:
  label: "Methods"
  key: "methods"
  items: ["Spatial econometrics", "Spatial statistics", "Spatial causal inference", "Bayesian estimation at scale", "Discrete choice models", "Location models", "Measurement models", "Areal interpolation", "Regionalization", "Network accessibility", "Open-source software"]
# The map beside the statement, drawn by tools/make_commutes.py.
map:
  image: "img/fig/commutes.webp"
  image_dark: "img/fig/commutes-dark.webp"
  alt: "A map of Los Angeles and Orange Counties drawn only in lines, each joining the census tract where workers live to the tract where they work. The lines gather into hubs at downtown Los Angeles, the Westside, Burbank, the South Bay, and Irvine, with separate clusters at Santa Clarita and the Antelope Valley to the north."
  caption: "Commutes of 20 or more workers between census tracts, Los Angeles and Orange Counties, 2024. Data: LODES."
# Drawn by tools/make_walkshed.py.
figure:
  image: "img/fig/network-walkshed.webp"
  image_dark: "img/fig/network-walkshed-dark.webp"
  alt: "A street map of a hilly neighborhood in San Clemente, California, around a marked intersection. An orange circle covers everything within one mile as the crow flies; a blue outline covers only the streets reachable by a one-mile walk, about a tenth of the circle, because the curving streets and cul-de-sacs lead away from the hillsides around them."
  title: "The built environment defines the neighborhood"
  text: "Segregation indices usually draw each neighborhood as a circle. Measured along the street network instead, the neighborhood shrinks to the streets a person can actually reach — and with it the city's measured segregation: across all 380 U.S. metropolitan areas, the network-based measure runs about 20 percent higher, and the gap is widest where streets are winding and sparsely connected."
  link: "https://doi.org/10.1177/23998083231197956"
  linktext: "Read the paper in Environment and Planning B"
book:
  title: "Urban Analysis & Spatial Science"
  subtitle: "Theory, Methods, & Code for Studying Neighborhoods, Cities, & Regions"
  text: "The book introduces the theory and intermediate quantitative methods of urban and regional analysis as a series of executable computational notebooks in Python. Each chapter takes a topic from the social science and policy literature and carries out a real analysis step by step."
  venue: "CRC Press, forthcoming 2027 · draft online, CC BY-NC-ND"
  url: "https://knaaptime.com/urban_analysis"
  figcaption: "Bid rent, from the book's part on urban spatial structure: each land use outbids the others over one band of distance from the market center, so land rent follows the upper envelope of the three bids."
  parts: ["Spatial Data", "Interpolation and Change of Support", "Spatial Analysis", "Accessibility and Interaction", "Urban Spatial Structure", "Segregation", "Urban Factor Models", "Neighborhood Delineation", "Neighborhood Change", "Spatial Econometrics", "Location Models"]
---

People and places depend on one another. A household that moves changes both
the neighborhood it leaves and the neighborhood it joins, so the next household
faces a different choice. When an employer closes, the loss reaches the
neighborhoods where its workers live, often miles away.

At SSUS, we ask how these dependencies concentrate
activity, change neighborhoods and regions, and distribute the gains and
losses. Drawing on urban economics, sociology, and geography, we develop
spatial econometric and Bayesian models of sorting, spillovers, and flows, with
open-source software that scales to the size of metropolitan regions and beyond.
