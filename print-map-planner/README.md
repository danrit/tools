# Print Map Planner

A single-page web tool for planning a large printed map made from OpenStreetMap data, as a series of
**steps** that zoom out one after another (for example 1:2,500 → 1:10,000,000). Each step is one map at a
fixed scale, printed across a grid of pages (the **layout**).

You set up the steps on a map: page size, layout, scale, CRS and centre. The tool draws each step's frame
exactly as it will be printed and outputs a **`config.json`**. A separate local renderer (Part 2, not in
this folder) reads that file and exports the PDFs.

- `index.html`: the tool. One file with inline JS and CSS. Leaflet, proj4js and lz-string come from a CDN. No build step.
- `example-config.json`: the 8-step Sydney → Australia plan (2 x 2 A3 portrait pages per step, 32 pages in all).

## Running it

The OpenStreetMap tile server refuses requests that have no `Referer`, so the page has to be served over http(s).
If you open it as `file://`, it shows a warning banner.

```sh
cd <repository root>
python3 -m http.server
# then open http://localhost:8000/print-map-planner/
```

On GitHub Pages it works as is. Add `#test` to the URL (`…/print-map-planner/#test`) to run the self-tests.

## Using it

- **Steps**: add, duplicate, remove, reorder (drag in the list or use ▲ ▼). Click a step to select it.
  **Next step x2 / x2.5 / x4 / x10 / custom** inserts a step after the selected one with the same centre and the
  scale multiplied by that factor. **✨ Generate my plan** creates the 8-step sequence 1:2,500 → 1:10,000,000
  (alternating x4 and x2.5) around the current map centre.
- **Selected step**: scale (a list of common scales, or type `25000`, `1:25,000`, `25k`, `2.5M`), centre, CRS,
  and per-step overrides of the page and layout settings. Overridden fields are shown in pink, with ↺ to reset
  each one to the default.
- **Defaults**: page size, orientation, margin, overlap, layout and CRS shared by every step that doesn't override them.
- **Map**: the selected step is drawn in pink with its page numbers, the previous step dashed blue and the next step
  faint grey. *Show all steps* draws every outline. To move the selected step:
  - drag its frame. The move is applied in the step's CRS, not in Web Mercator;
  - or turn on *Click to centre* and click the map;
  - or type the lat/lon, or use *📍 My location* or *◎ Map centre*.
- **Info**: scale (`1:25,000`, `1 cm = 250 m`), the zoom factor from the previous step, page and printable size,
  ground size of one page and of the layout, the CRS and projected centre, and an optional table of page extents in CRS units.
- **Warnings**: the step doesn't contain the previous step, the CRS is unknown or used outside its area of use,
  the centre is in another MGA zone, the geometry is invalid, or the scale doesn't decrease from one step to the next.
- **Persistence**: the plan is kept in the URL hash (lz-string compressed), so a link reopens the exact plan, and in
  localStorage. When the page loads, the URL takes priority. **Download JSON** / **Load JSON** (file or paste) /
  **Copy JSON** / **Copy link**.

Frames at small scales look curved on the Mercator web map. That is correct: the planner computes each frame in
the step's own CRS, exactly as the renderer does, and only converts it to lat/lon for display.

---

## Config format specification (version 1)

This section is the contract between the planner and the renderer. It is complete enough to build the renderer
from it alone.

### Example

```json
{
  "version": 1,
  "name": "Sydney zoom-out",
  "defaults": {
    "page": { "size": "A3", "width_mm": 297, "height_mm": 420, "orientation": "portrait", "margin_mm": 10, "overlap_mm": 0 },
    "layout": { "cols": 2, "rows": 2 }
  },
  "steps": [
    { "id": 1, "scale": 2500,     "center": [-33.87, 151.21], "crs": "EPSG:7856" },
    { "id": 2, "scale": 10000,    "center": [-33.87, 151.21], "crs": "EPSG:7856" },
    { "id": 8, "scale": 10000000, "center": [-25, 134],       "crs": "EPSG:3577",
      "page": { "orientation": "landscape" } }
  ]
}
```

### Top level

| Key        | Type   | Required | Meaning |
|------------|--------|----------|---------|
| `version`  | number | yes      | Always `1`. Reject anything else. |
| `name`     | string | no       | Name of the plan (free text). |
| `defaults` | object | no       | Shared `page` and `layout` settings (see below). Missing fields take the built-in defaults: A3 297 x 420 mm, portrait, 10 mm margin, 0 overlap, 2 x 2. |
| `steps`    | array  | yes      | One entry per map, at least one, in order (usually from the largest scale to the smallest). |
| `planner`  | object | no       | Planner UI state. **The renderer ignores it**, like any other unknown key. |

### `page` object

| Key           | Type   | Meaning |
|---------------|--------|---------|
| `size`        | string | Label: `A4`, `A3`, `A2`, `A1`, `Letter`, `Tabloid` or `custom`. Informative only: `width_mm` / `height_mm` are what count. |
| `width_mm`    | number | Paper width in mm, **always in portrait order** (`width_mm` ≤ `height_mm`). |
| `height_mm`   | number | Paper height in mm, portrait order. |
| `orientation` | string | `"portrait"` or `"landscape"`. Landscape swaps width and height. |
| `margin_mm`   | number | Blank margin on each of the 4 sides, in mm (≥ 0). |
| `overlap_mm`  | number | Strip of map repeated on adjacent pages, in mm (≥ 0, default 0). |

Preset sizes (portrait, mm): A4 210 x 297, A3 297 x 420, A2 420 x 594, A1 594 x 841, Letter 215.9 x 279.4, Tabloid 279.4 x 431.8.

### `layout` object

| Key    | Type    | Meaning |
|--------|---------|---------|
| `cols` | integer | Number of page columns, ≥ 1. |
| `rows` | integer | Number of page rows, ≥ 1. |

### Step object

| Key       | Type             | Required | Meaning |
|-----------|------------------|----------|---------|
| `id`      | integer          | yes      | Step number, 1..N in list order. |
| `scale`   | number           | yes      | Scale denominator: `25000` means 1:25,000. |
| `center`  | `[lat, lon]`     | yes      | Centre of the layout, WGS84 decimal degrees, rounded to 6 decimals. |
| `crs`     | string           | yes      | `"EPSG:nnnn"`, the projected CRS (metres) the step is computed and rendered in. Always written explicitly, so never guess it. |
| `page`    | object           | no       | Overrides of `defaults.page`, only for fields that differ. |
| `layout`  | object           | no       | Overrides of `defaults.layout`, only for fields that differ. |
| `planner` | object           | no       | Planner UI state (e.g. `{"crs": "auto"}`, `{"same_as_default": ["orientation"]}`). Ignore it. |

**Effective settings** of a step = `defaults` deep-merged with the step's overrides, field by field:

```
page   = { ...builtinPage,   ...defaults.page,   ...step.page }
layout = { ...builtinLayout, ...defaults.layout, ...step.layout }
```

### Footprint maths

All lengths below are in mm of paper until converted. `s` = `scale`.

1. **Paper size in its orientation**
   `portrait`: `W = width_mm`, `H = height_mm`; `landscape`: `W = height_mm`, `H = width_mm`.
2. **Printable area of one page** (the map frame on that page)
   `w = W − 2·margin_mm`, `h = H − 2·margin_mm`.
   Example: A3 portrait with 10 mm margins → 277 x 400 mm.
3. **Layout on paper**, with overlap `o = overlap_mm`
   `Lw = cols·w − (cols − 1)·o`, `Lh = rows·h − (rows − 1)·o`.
4. **Paper → ground.** CRS distances are taken as-is, the way a QGIS print layout applies a fixed scale, with
   **no projection scale-factor correction**:
   `ground (CRS units, metres) = paper (mm) · s / 1000`.
5. **Centre.** Project `center` (lon, lat in EPSG:4326) into the step's `crs` → `(cx, cy)`.
6. **Layout rectangle** in CRS units, centred on `(cx, cy)`:
   ```
   GW = Lw·s/1000          GH = Lh·s/1000
   left = cx − GW/2        top = cy + GH/2
   layout = [xmin = left, ymin = top − GH, xmax = left + GW, ymax = top]
   ```
7. **Page (c, r)**, with `c = 0..cols−1` counted from the left and `r = 0..rows−1` counted from the **top**:
   ```
   xmin = left + c·(w − o)·s/1000
   xmax = xmin + w·s/1000
   ymax = top − r·(h − o)·s/1000
   ymin = ymax − h·s/1000
   ```
   So adjacent pages share a strip `o` mm wide, and the last page ends exactly at the layout edge.

Worked examples (A3 portrait, 10 mm margins):

| Scale | Page on the ground | 2 x 2 layout |
|---|---|---|
| 1:2,500 | 692.5 m x 1,000 m | 1,385 m x 2,000 m |
| 1:25,000 | 6,925 m x 10,000 m | 13,850 m x 20,000 m |
| 1:10,000, overlap 10 mm | 2,770 m x 4,000 m | 5,440 m x 7,900 m; page 2 starts 2,670 m right of the layout's left edge |

### Page numbering

Row-major: left → right, then top → bottom, from 1 to `cols x rows`. `n = r·cols + c + 1`.

```
2 x 2          4 x 2
| 1 | 2 |      | 1 | 2 | 3 | 4 |
| 3 | 4 |      | 5 | 6 | 7 | 8 |
```

Output files: `step{id}-page{n}.pdf`.

### Validation (what the planner checks on load)

- `version` is 1; `steps` is a non-empty array.
- `scale` > 0; `center` is two finite numbers with |lat| ≤ 90 and |lon| ≤ 180; `crs` looks like `EPSG:nnnn`.
- Page sizes > 0, `margin_mm` ≥ 0, `overlap_mm` ≥ 0, `width_mm` ≤ `height_mm`, orientation is portrait or landscape.
- `cols`, `rows` are integers ≥ 1.
- `2·margin_mm` < the paper's smaller side; `overlap_mm` < both the printable width and height.
- The CRS is built in, or its proj4 definition can be fetched from `https://epsg.io/nnnn.proj4`, and it is projected in metres.

### CRS used by the planner

Built-in proj4 definitions:

| Code | Name | proj4 |
|---|---|---|
| EPSG:4326 | WGS 84 | `+proj=longlat +datum=WGS84 +no_defs` |
| EPSG:7846 – 7859 | GDA2020 / MGA zone 46 – 59 | `+proj=utm +zone=NN +south +ellps=GRS80 +units=m +no_defs` |
| EPSG:3577 | GDA94 / Australian Albers | `+proj=aea +lat_0=0 +lon_0=132 +lat_1=-18 +lat_2=-36 +x_0=0 +y_0=0 +ellps=GRS80 +towgs84=0,0,0,0,0,0,0 +units=m +no_defs` |
| EPSG:9473 | GDA2020 / Australian Albers | same parameters as 3577 |
| EPSG:326NN / 327NN | WGS 84 / UTM zone NN N / S | `+proj=utm +zone=NN [+south] +datum=WGS84 +units=m +no_defs` |

Any other `EPSG:nnnn` is fetched from epsg.io and must be projected in metres. The renderer should use the CRS
definition from its own PROJ database. The planner's definitions match it to well below a metre.

When a step's CRS is on **auto**, the planner writes this default into `crs`:

- scale ≤ 1:250,000 → GDA2020 / MGA, zone = `floor((lon + 180) / 6) + 1` from the centre longitude, EPSG = 7800 + zone
  (Sydney → zone 56 → `EPSG:7856`). Outside Australia it falls back to WGS 84 / UTM (EPSG:326NN / 327NN);
- scale ≥ 1:1,000,000 → Australian Albers `EPSG:3577`;
- in between → MGA if the layout is ≤ ~1,000 km wide (about 2 zones), otherwise Albers.

Warnings use an approximate area of use per CRS: MGA zone N covers longitudes `6N − 186` to `6N − 180`, latitudes
−60° to 0°, extended by 3° on every side. Albers covers 100°E–170°E, 50°S–0°.

---

## Part 2: the renderer (not in this folder)

A local PyQGIS script that reads `config.json` and, for each step:

1. computes the layout and page extents in the step's `crs` with the maths above;
2. downloads and prepares data suited to the scale: OSM extracts for the large scales, Natural Earth for the small
   ones. The config deliberately says nothing about data sources or styling;
3. for each page, sets a QGIS print layout's map item to the page extent in that CRS at the fixed scale, then
   exports `step{id}-page{n}.pdf` with a scale bar, the scale as text, a page/step label and the attribution
   "© OpenStreetMap contributors".

The planner's **Info → Page extents** table shows the same numbers the renderer should compute, so you can check one against the other.
