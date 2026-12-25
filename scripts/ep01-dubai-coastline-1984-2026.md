# Episode 1: Dubai's coast from space, 1984 to 2026

Transcript of an episode of Dubai open data briefings by Taza. The episode is read by a synthetic voice.

**Tables behind the episode**

- [dubai-coastline](https://github.com/taza-ae/dubai-coastline) ([page](https://taza.ae/open-data/dubai-coastline/))
- [dubai-islands](https://github.com/taza-ae/dubai-islands) ([page](https://taza.ae/open-data/dubai-islands/))
- Study: [how Dubai built its coast](https://taza.ae/research/how-dubai-built-its-coast/)

## Where the recording differs from this text

The audio cannot be recorded again, so it still carries these slips. The text below is the corrected one.

- The recording says Dubai Islands measure 15.22 square kilometres. That is the figure of the zone table in dubai-coastline; the other island figures in the episode come from dubai-islands, which gives 15.35 square kilometres. The text below says 15.35.
- The recording says that brochures mix dry land, lagoons and planned breakwaters and speaks of marketing estimates. We have no count behind that remark; the text below says only that published figures are counted in different ways.

## Transcript

Welcome to Dubai Open Data Briefings by Taza. In this briefing, we look at forty-two years of Dubai's shoreline from orbit, tracking every major artificial island and port expansion built into the Arabian Gulf between 1984 and 2026.

Published figures for how much land Dubai has reclaimed vary widely, because some count dry land only and others include lagoons and planned breakwaters. To have a measurement anyone can repeat, we processed 1,209 public satellite scenes across two orbital archives: 30-metre USGS Landsat imagery from 1984 through 2026, and 10-metre Copernicus Sentinel-2 imagery from 2017 through 2026. Every single year from 1984 onward has a dedicated shoreline GeoJSON, with the sole exception of 1985, when no cloud-free scene passed our quality threshold.

On every clear scene, each pixel is classified as water where the Modified Normalised Difference Water Index or Normalised Difference Water Index exceeds zero. A pixel counts as open sea only if it reads as water in at least half of that year's clear scenes and connects directly to the Gulf.

Here is what the orbital record shows. Between 1984 and 2026, Dubai added 68 square kilometres of net dry land on 10-metre Sentinel-2 imagery, specifically 67.97 square kilometres, and 80 square kilometres on 30-metre Landsat imagery, or 80.03 square kilometres.

Why do the two satellites differ by about twelve square kilometres? Resolution. At 30 metres per pixel, narrow marinas, canals, and slender rock breakwaters blur into solid land. At 10 metres per pixel, Sentinel-2 resolves the narrow waterways between fronds, piers, and jetties cleanly.

Across sixteen mapped reclaimed areas, the Gulf off Dubai now holds 200 distinct offshore pieces of land measuring at least one hectare. The largest individual addition is Palm Jebel Ali, at 16.67 square kilometres of dry land on Sentinel-2, first visible from space in 2004 and relaunched in May 2023. Close behind is Dubai Islands, formerly Palm Deira and Deira Islands, at 15.35 square kilometres.

Palm Jumeirah measures 7.79 square kilometres of dry ground inside a 19.3 square kilometre lagoon footprint, higher than the often-quoted 560 hectares because orbital dry land includes outer beaches, rock breakwaters, and connecting bridges. The World archipelago accounts for 6.87 square kilometres of dry sand split across 207 separate islets inside a 47.2 square kilometre perimetre. Meanwhile, industrial reclamation added 4.41 square kilometres at Jebel Ali Port and 2.71 square kilometres across Port Rashid and Dubai Maritime City, while Naïa Island is actively emerging from the sea in 2026.

One subtle methodological warning from our audit: do not compare raw shoreline length year by year. Measured coastline length jumped 11 per cent in a single year, from 824 kilometres in 2025 to 914 kilometres in 2026, mostly because dredging sandbars and jagged breakwater pixels multiply perimetre far faster than actual land area.

Every annual GeoJSON shoreline, all sixteen island outlines, and the complete build scripts are published under Creative Commons Attribution 4.0 at taza.ae/open-data/dubai-coastline/ and taza.ae/open-data/dubai-islands/. Thanks for listening to Dubai Open Data Briefings by Taza.

---

Source: Taza (https://taza.ae), dubai-open-data-podcast. Text and audio: CC BY 4.0.
