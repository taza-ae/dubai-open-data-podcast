# Episode 3: How Dubai's 10-Digit Makani Addresses Work Offline (and the Hatta 100 km Edge Case)

**Series:** Dubai Open Data Briefings by Taza  
**Author:** Taza (`info@taza.ae`)  
**Target Duration:** ~3 minutes  
**Primary Sources & Open Data (MIT / CC BY 4.0):**
- https://taza.ae/open-data/
- https://github.com/taza-ae/makani (DOI: `10.5281/zenodo.25319464`)
- https://huggingface.co/spaces/taza-ae/makani-finder

---

## Spoken Script

Welcome to Dubai Open Data Briefings by Taza. In this third briefing, we look at the small blue metal plates mounted beside building entrances across Dubai: the ten-digit Makani address system—how it converts into GPS coordinates completely offline, and why the mountain exclave of Hatta creates a fascinating 100-kilometer mathematical edge case.

If you have ordered a delivery, hailed a taxi, or read an Ejari tenancy contract in Dubai, you have seen a ten-digit code like 30032 95320. Most developers assume Makani is a database primary key that requires calling a Dubai Municipality web service to resolve. It is not. A Makani number is a coordinate in disguise.

Specifically, Makani is a shortened Military Grid Reference System coordinate—MGRS. Under MGRS, Earth is divided into six-degree Universal Transverse Mercator longitude zones and eight-degree latitude bands. All of Dubai sits inside a single grid zone: 40R, spanning 54 to 60 degrees east and 24 to 32 degrees north. Zone 40R is further tiled into 100-by-100-kilometer squares labeled with two letters, such as BN, CN, and DN.

A full MGRS reference reads 40R CN 30032 95320. The first five digits give meters east of the square's western edge; the last five digits give meters north of its southern edge, delivering one-meter grid precision. Dubai's Makani system simply drops the zone 40R and the two square letters, leaving ten digits.

That shortcut creates an interesting geometry puzzle. Because the 100-kilometer square letters are omitted, the exact same ten digits repeat every 100 kilometers in every direction. Across mainland Dubai and the Hatta exclave, the emirate touches three easting columns—B, C, and D—and two northing rows—N and P. Every ten-digit Makani code therefore generates six candidate points spaced 100 kilometers apart.

To decode offline, our open-source Makani library computes all six candidates and tests them against two lightweight bounding polygons: an eleven-vertex hull around mainland Dubai and a five-vertex hull around Hatta. For almost every building in Dubai, exactly one candidate lands inside the emirate.

The exception is Hatta. Hatta sits inside square DN, exactly 100 kilometers east of square CN—which at the same latitude covers mainland Dubai's southern desert around Al Layan and Saih Shuaib. Take the ten-digit code 11054 43089. Square CN places it at 24.7909 north, 55.1309 east in mainland Dubai. Square DN places it at 24.8000 north, 56.1200 east in Hatta. Both points are legitimately inside Dubai. Rather than guessing, our library flags the result as ambiguous and returns both locations so the application or user can choose from context.

We also uncovered a rounding subtlety during validation. Standard MGRS truncates coordinates downward to the floor meter. Dubai Municipality instead rounds to the nearest meter. Testing our implementation against 1,761 registered building entrances with official Makani codes confirmed every single point decoded within 1.26 meters—matching half a meter of rounding per axis plus entrance-point tolerance.

To keep the package zero-dependency in both Python and JavaScript—without pulling in pyproj or proj4js—we implemented third-order Krüger Transverse Mercator series on the WGS 84 ellipsoid in roughly sixty lines of math, accurate to under one millimeter inside Zone 40. The parser also normalizes Arabic-Indic and Persian digits, strips invisible bidirectional marks copied from Arabic interfaces, and notes a classic UAE form gotcha: the Emirates has no postal codes.

You can install Makani under the MIT license via npm or PyPI, load the offline makani-qgis plugin in QGIS, or explore all fifty open Dubai datasets at taza.ae/open-data/. Thanks for listening to Dubai Open Data Briefings by Taza.
