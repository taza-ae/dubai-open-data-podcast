# Episode 1: Dubai's 42-Year Artificial Coastline from Space (1984–2026)

**Series:** Dubai Open Data Briefings by Taza  
**Author:** Taza (`info@taza.ae`)  
**Target Duration:** ~3 minutes  
**Primary Sources & Open Data (CC BY 4.0):**
- https://taza.ae/open-data/dubai-coastline/ (DOI: `10.5281/zenodo.25318874`)
- https://taza.ae/open-data/dubai-islands/ (DOI: `10.5281/zenodo.25319046`)
- https://taza.ae/research/how-dubai-built-its-coast/

---

## Spoken Script

Welcome to Dubai Open Data Briefings by Taza. In this briefing, we look at forty-two years of Dubai's shoreline from orbit, tracking every major artificial island and port expansion built into the Arabian Gulf between 1984 and 2026.

Public estimates of how much land Dubai has reclaimed vary widely, because brochures mix dry land, internal lagoons, and planned breakwaters. To replace marketing estimates with a reproducible physical measurement, we processed 1,209 public satellite scenes across two orbital archives: 30-meter USGS Landsat imagery from 1984 through 2026, and 10-meter Copernicus Sentinel-2 imagery from 2017 through 2026. Every single year from 1984 onward has a dedicated shoreline GeoJSON, with the sole exception of 1985, when no cloud-free scene passed our quality threshold.

On every clear scene, each pixel is classified as water where the Modified Normalized Difference Water Index or Normalized Difference Water Index exceeds zero. A pixel counts as open sea only if it reads as water in at least half of that year's clear scenes and connects directly to the Gulf.

Here is what the orbital record shows. Between 1984 and 2026, Dubai added 68 square kilometers of net dry land on 10-meter Sentinel-2 imagery—specifically 67.97 square kilometers—and 80 square kilometers on 30-meter Landsat imagery, or 80.03 square kilometers.

Why do the two satellites differ by about twelve square kilometers? Resolution. At 30 meters per pixel, narrow marinas, canals, and slender rock breakwaters blur into solid land. At 10 meters per pixel, Sentinel-2 resolves the narrow waterways between fronds, piers, and jetties cleanly.

Across sixteen mapped reclaimed areas, the Gulf off Dubai now holds 200 distinct offshore pieces of land measuring at least one hectare. The largest individual addition is Palm Jebel Ali, at 16.67 square kilometers of dry land on Sentinel-2—first visible from space in 2004 and relaunched in May 2023. Close behind is Dubai Islands, formerly Palm Deira and Deira Islands, at 15.22 square kilometers.

Palm Jumeirah measures 7.79 square kilometers of dry ground inside a 19.3 square kilometer lagoon footprint—higher than the often-quoted 560 hectares because orbital dry land includes outer beaches, rock breakwaters, and connecting bridges. The World archipelago accounts for 6.87 square kilometers of dry sand split across 207 separate islets inside a 47.2 square kilometer perimeter. Meanwhile, industrial reclamation added 4.41 square kilometers at Jebel Ali Port and 2.71 square kilometers across Port Rashid and Dubai Maritime City, while Naïa Island is actively emerging from the sea in 2026.

One subtle methodological warning from our audit: do not compare raw shoreline length year by year. Measured coastline length jumped 11 percent in a single year—from 824 kilometers in 2025 to 914 kilometers in 2026—mostly because dredging sandbars and jagged breakwater pixels multiply perimeter far faster than actual land area.

Every annual GeoJSON shoreline, all sixteen island outlines, and the complete build scripts are published under Creative Commons Attribution 4.0 at taza.ae/open-data/dubai-coastline/ and taza.ae/open-data/dubai-islands/. Thanks for listening to Dubai Open Data Briefings by Taza.
