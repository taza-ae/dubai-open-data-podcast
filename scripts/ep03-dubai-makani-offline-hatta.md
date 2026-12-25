# Episode 3: How Dubai's ten-digit Makani numbers work offline, and the Hatta exception

Transcript of an episode of Dubai open data briefings by Taza. The episode is read by a synthetic voice.

**Tables behind the episode**

- [makani](https://github.com/taza-ae/makani), on npm and PyPI; [makani-qgis](https://github.com/taza-ae/makani-qgis)
- [Makani finder](https://huggingface.co/spaces/taza-ae/makani-finder)

## Where the recording differs from this text

The audio cannot be recorded again, so it still carries these slips. The text below is the corrected one.

- The recording ends by counting fifty open datasets. The library keeps growing, so the text below gives no count.
- The recording says most developers take a Makani number for a database key. That is our impression, not a measured fact; the text below says it more carefully.

## Transcript

Welcome to Dubai Open Data Briefings by Taza. In this third briefing, we look at the small blue metal plates mounted beside building entrances across Dubai: the ten-digit Makani address system: how it converts into GPS coordinates completely offline, and why the mountain exclave of Hatta creates a fascinating 100-kilometre mathematical edge case.

If you have ordered a delivery, hailed a taxi, or read an Ejari tenancy contract in Dubai, you have seen a ten-digit code like 30032 95320. It is easy to take a Makani number for a database key that only a Dubai Municipality web service can resolve. It is not. A Makani number is a coordinate in disguise.

Specifically, Makani is a shortened Military Grid Reference System coordinate, MGRS. Under MGRS, Earth is divided into six-degree Universal Transverse Mercator longitude zones and eight-degree latitude bands. All of Dubai sits inside a single grid zone: 40R, spanning 54 to 60 degrees east and 24 to 32 degrees north. Zone 40R is further tiled into 100-by-100-kilometre squares labeled with two letters, such as BN, CN, and DN.

A full MGRS reference reads 40R CN 30032 95320. The first five digits give metres east of the square's western edge; the last five digits give metres north of its southern edge, delivering one-metre grid precision. Dubai's Makani system simply drops the zone 40R and the two square letters, leaving ten digits.

That shortcut creates an interesting geometry puzzle. Because the 100-kilometre square letters are omitted, the exact same ten digits repeat every 100 kilometres in every direction. Across mainland Dubai and the Hatta exclave, the emirate touches three easting columns (B, C and D) and two northing rows (N and P). Every ten-digit Makani code therefore generates six candidate points spaced 100 kilometres apart.

To decode offline, our open-source Makani library computes all six candidates and tests them against two lightweight bounding polygons: an eleven-vertex hull around mainland Dubai and a five-vertex hull around Hatta. For almost every building in Dubai, exactly one candidate lands inside the emirate.

The exception is Hatta. Hatta sits inside square DN, exactly 100 kilometres east of square CN, which at the same latitude covers mainland Dubai's southern desert around Al Layan and Saih Shuaib. Take the ten-digit code 11054 43089. Square CN places it at 24.7909 north, 55.1309 east in mainland Dubai. Square DN places it at 24.8000 north, 56.1200 east in Hatta. Both points are legitimately inside Dubai. Rather than guessing, our library flags the result as ambiguous and returns both locations so the application or user can choose from context.

We also uncovered a rounding subtlety during validation. Standard MGRS truncates coordinates downward to the floor metre. Dubai Municipality instead rounds to the nearest metre. Testing our implementation against 1,761 registered building entrances with official Makani codes confirmed every single point decoded within 1.26 metres, matching half a metre of rounding per axis plus entrance-point tolerance.

To keep the package zero-dependency in both Python and JavaScript, without pulling in pyproj or proj4js, we implemented third-order Krüger Transverse Mercator series on the WGS 84 ellipsoid in roughly sixty lines of math, accurate to under one millimetre inside Zone 40. The parser also normalises Arabic-Indic and Persian digits, strips invisible bidirectional marks copied from Arabic interfaces, and notes a classic UAE form gotcha: the Emirates has no postal codes.

You can install Makani under the MIT licence via npm or PyPI, load the offline makani-qgis plugin in QGIS, or explore the open data library at taza.ae/open-data/. Thanks for listening to Dubai Open Data Briefings by Taza.

---

Source: Taza (https://taza.ae), dubai-open-data-podcast. Text and audio: CC BY 4.0.
