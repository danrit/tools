# PROMPT

Build **Print Map Planner**, a web tool for planning a large printed map made from OpenStreetMap data. You use it to pick the layout, the scales and the centre of each map, and it outputs a `config.json` file. A separate local renderer (described below for context only; **do not build it**) reads that file and produces the PDFs.

Follow the "HTML tools" approach described by Simon Willison (https://simonwillison.net/2025/Dec/10/html-tools/): a single standalone `index.html` with inline JavaScript and CSS, no build step, no framework that needs compiling, and libraries loaded from a CDN (jsdelivr, unpkg or cdnjs). The page is hosted on GitHub Pages.

## 1. Context: the overall project

The goal is to print a series of maps on A3 paper (297 x 420 mm), zooming out step by step.

- Each **step** is one map at a fixed scale, printed across a grid of pages (the **layout**). My plan uses a 2 x 2 grid of A3 portrait pages per step.
- Printable area of a page = page size minus margins. A3 portrait with 10 mm margins → **277 mm x 400 mm**.
- Ground size covered = printable size (mm) x scale. Example at 1:25,000: one page covers 6.925 km x 10 km, and a 2 x 2 layout covers 13.85 km x 20 km.
- The steps I plan (each one zooms out x4 or x2.5 from the previous one):

  | Step | Scale | 1 cm = | 2 x 2 A3 portrait layout covers |
  |---|---|---|---|
  | 1 | 1:2,500 | 25 m | 1.385 km x 2 km |
  | 2 | 1:10,000 | 100 m | 5.54 km x 8 km |
  | 3 | 1:25,000 | 250 m | 13.85 km x 20 km |
  | 4 | 1:100,000 | 1 km | 55.4 km x 80 km |
  | 5 | 1:250,000 | 2.5 km | 138.5 km x 200 km |
  | 6 | 1:1,000,000 | 10 km | 554 km x 800 km |
  | 7 | 1:2,500,000 | 25 km | 1,385 km x 2,000 km |
  | 8 | 1:10,000,000 | 100 km | 5,540 km x 8,000 km |

  Step 1 is centred in Sydney area. Step 8 is centred on Australia. That is 8 steps x 4 pages = 32 pages.

The tool must handle this plan, but must not hard-code it: other page sizes, layouts, scales and numbers of steps must work too, because I'll reuse it for other maps.

### The two parts, connected by a config file

1. **Part 1 – Planner (this build):** a web page where I set up the steps visually on a map. Output: `config.json`.
2. **Part 2 – Renderer (NOT part of this build, for context only):** a local PyQGIS script on my MacBook. It reads `config.json`, computes each page's extent in the step's CRS, downloads and prepares OSM / Natural Earth data suited to each scale, and exports **one PDF per page** (`step{N}-page{M}.pdf`) through a QGIS print layout with a scale bar, the scale as text, a page/step label and the attribution.

**The config file is the contract between the two parts.** The planner must produce exactly what the renderer needs to reproduce the frames shown on screen, and nothing about data sources or styling (the renderer chooses those from the scale).

## 2. Key principle: store intent, not boxes

The planner map (Leaflet + OSM tiles) uses Web Mercator, but the print is rendered in a proper projected CRS (Mercator's scale error across Australia is about 40%). So:

- The config stores, per step: **centre (lat/lon), scale, layout, page size, orientation, margins, overlap and CRS**. It never stores a Mercator bounding box.
- Both parts compute the page footprints from those values **in the target CRS**:
  1. project the centre (lat/lon, WGS84) to the step's CRS with **proj4js**;
  2. build the layout rectangle and the page rectangles in CRS units (metres), centred on that point;
  3. for display, densify each rectangle edge (for example 32 points per edge), convert every point back to lat/lon with proj4js, and draw the resulting polygon on Leaflet.
- At small scales the frames will look slightly curved or skewed on the Mercator map. That is correct: what you see is what QGIS will print.
- Distances in the CRS are taken as-is: ground size in CRS units = paper size in mm x scale / 1000. This matches how a QGIS print layout applies a fixed scale. Don't apply a projection scale-factor correction.

### Default CRS by scale (overridable per step)

- Scale ≤ 1:250,000 (i.e. scale number ≤ 250,000) → **GDA2020 / MGA**, the zone picked from the centre longitude: zone = floor((lon + 180) / 6) + 1, EPSG = 7800 + zone (zone 56 → `EPSG:7856`, Sydney). Australia uses zones 49–56 (EPSG:7849–7856).
- Scale ≥ 1:1,000,000 → **Australian Albers**, `EPSG:3577`.
- Between those two values (e.g. 1:500,000): use MGA if the layout fits within about 2 zones' width (~1,000 km), otherwise Albers. Show which CRS was chosen and why.

Ship built-in proj4 definitions for at least:

- `EPSG:4326` (WGS84)
- `EPSG:7849`–`EPSG:7856`: `+proj=utm +zone=NN +south +ellps=GRS80 +units=m +no_defs`
- `EPSG:3577`: `+proj=aea +lat_0=0 +lon_0=132 +lat_1=-18 +lat_2=-36 +x_0=0 +y_0=0 +ellps=GRS80 +towgs84=0,0,0,0,0,0,0 +units=m +no_defs`
- `EPSG:9473` (GDA2020 Australian Albers, same parameters as 3577 on GDA2020)

Each built-in CRS also has an approximate area of use (lat/lon bounding box) used for warnings. MGA zone N: longitudes from (6N − 186) − 3 to (6N − 186) + 3, latitudes −60 to 0, extended by a tolerance of a few degrees. Albers: about 100°E–170°E, 50°S–0°.

The user may type any other `EPSG:xxxx` code. If it isn't built in, try fetching its proj4 string from `https://epsg.io/xxxx.proj4`. If that fails or the CRS isn't projected in metres, show a clear error and don't draw that step.

## 3. Config format (version 1)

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
    { "id": 8, "scale": 10000000, "center": [-20.0, 134.0],   "crs": "EPSG:3577",
      "page": { "orientation": "landscape" } }
  ]
}
```

Rules:

- `center` is `[lat, lon]` in WGS84 decimal degrees, rounded to 6 decimals.
- `scale` is the scale denominator (25000 means 1:25,000).
- `defaults` hold the shared settings. A step can override any field of `page` and/or `layout`; the effective value is `defaults` deep-merged with the step's override. Only write overrides that differ from the defaults.
- `width_mm` / `height_mm` are always given in portrait order (width < height). `orientation: "landscape"` swaps them.
- Printable area = page minus `margin_mm` on each side. A3 portrait with 10 mm margins → 277 x 400 mm.
- `overlap_mm` (default 0): adjacent pages repeat that strip of map so they can be trimmed or glued. With overlap `o`, printable width `w` and `cols` columns:
  - layout width on paper = cols x w − (cols − 1) x o; same for the height with rows;
  - page (c, r) starts at c x (w − o) from the layout's left edge and at r x (h − o) from its top edge.
- Page numbering: row-major, left→right then top→bottom, 1..cols x rows:
  ```
  2 x 2        4 x 2
  | 1 | 2 |    | 1 | 2 | 3 | 4 |
  | 3 | 4 |    | 5 | 6 | 7 | 8 |
  ```
- `id` is the step number, 1..N in list order. Renumber when steps are reordered.
- `crs` is always written explicitly (the renderer doesn't guess). The planner may also store its own UI state (e.g. whether a step's CRS is on "auto") under an optional `"planner"` key at the top level or per step. The renderer ignores unknown keys.
- On load, validate the file (version, required fields, positive numbers, cols/rows ≥ 1, overlap < printable size, a known or fetchable CRS) and show readable errors. Don't fail silently.

## 4. Features

### 4.1 Step list

- Add, remove, duplicate and reorder steps (drag-and-drop or up/down buttons).
- Select a step to edit it and to make it the "current" step on the map.
- Scale per step: a dropdown of common scales (1:1,000 … 1:10,000,000, including all the scales in the plan above) plus free entry.
- **"Next step" preset:** create a new step after the current one with the same centre and the scale multiplied by x2, x2.5, x4 or x10, or by a custom factor. The default CRS is applied for the new scale.
- Quick action: "Generate my plan", which builds the 8-step sequence from section 1 (x4, x2.5 alternating, starting at 1:2,500) around the current map centre. I then fine-tune each centre.
- Each list item shows its step number, the scale, the CRS, the page count and a warning icon if it has warnings.

### 4.2 Settings

- **Page size presets:** A4 (210 x 297), A3 (297 x 420), A2 (420 x 594), A1 (594 x 841), Letter, Tabloid, plus custom width/height in mm.
- Orientation (portrait/landscape), margin (mm), overlap (mm), layout (cols x rows, 1–10 each), CRS (with an "auto" option that applies the default-by-scale rule).
- Edit them both as **global defaults** and as **per-step overrides**: each step shows its effective values, which fields are overridden, and a "reset to default" button per field.
- Config name (free text).

### 4.3 Map

- Leaflet with the standard OSM tile layer (`https://tile.openstreetmap.org/{z}/{x}/{y}.png`, max zoom 19), showing the attribution "© OpenStreetMap contributors".
- **Selected step:** the layout outline plus each page's polygon, with its page number drawn in the middle of the page, in a strong colour.
- **Previous step** (the next larger scale, step N−1): its layout outline drawn dashed.
- **Next step** (step N+1): its layout outline drawn faintly.
- Optional toggle: show all steps' outlines at once, each with a small "step N" label.
- **Re-centring:**
  - drag the selected frame: translate it in CRS coordinates (project the mouse positions to the step's CRS and apply the delta to the projected centre, then convert back to lat/lon), redrawing live as you drag;
  - or click the map, which sets the selected step's centre to the clicked point (have a "click to centre" toggle so normal clicks don't move it by accident);
  - or type lat/lon directly, or use a "centre on my location" button (browser geolocation).
- "Zoom to step" button (and do it automatically on selection): fit the map to the selected frame plus the previous one, with padding.

### 4.4 Info panel (for the selected step)

- Scale as a ratio, `1:25,000`, and as `1 cm = 250 m` (use m below 1 km, km above, without unnecessary decimals: `1 cm = 2.5 km`, `1 cm = 100 km`).
- Effective page size and orientation, printable area in mm.
- Ground size of one page and of the whole layout (e.g. `6.93 km x 10 km` / `13.85 km x 20 km`).
- CRS code and name, and the projected centre coordinates.
- Zoom factor relative to the previous step (e.g. `x4`).
- Optional: a table of each page's extent in CRS units (xmin, ymin, xmax, ymax), handy for checking against the renderer's output.

### 4.5 Warnings

Show them next to the step in the list and in the info panel:

- **Containment:** the step's layout doesn't fully contain the previous step's layout. To check, take the previous step's densified outline, project its points into the current step's CRS, and test them against the current layout rectangle.
- **Unknown CRS**, or a CRS whose area of use doesn't cover the whole layout (soft warning; expected for the 1:10,000,000 step).
- MGA chosen but the layout spans far outside its zone, or the layout's centre is in a different zone from the one chosen.
- Overlap ≥ printable size, margins larger than half the page, and other invalid geometry.
- The scale doesn't decrease from one step to the next (the order looks wrong).

### 4.6 Persistence and import/export

- **URL hash:** the full config is kept in the URL hash (compressed with `lz-string` `compressToEncodedURIComponent`), updated on each change (debounced), so a link reopens the exact plan. On load, the hash takes priority over localStorage.
- **Autosave** to localStorage.
- Buttons:
  - **Download JSON**: `config.json`, or `<slugified name>.json`, pretty-printed with 2-space indent;
  - **Load JSON**: a file picker, plus a paste box;
  - **Copy JSON** to the clipboard;
  - **Copy link**;
  - **New plan**, after a confirmation.

### 4.7 OSM tile usage policy

- Always show the attribution. Don't pre-fetch, bulk-download or cache tiles yourself; let Leaflet load the tiles in view as usual.
- The page must be served over http(s) (GitHub Pages, or `python3 -m http.server` locally), not opened as `file://`, because the tile server blocks requests that have no Referer. If `location.protocol === 'file:'`, show a visible banner explaining this.

## 5. Implementation guidance

- Libraries from a CDN, with pinned versions: Leaflet, proj4js, lz-string. Something like Leaflet.Path.Drag or a few lines of custom mousedown/mousemove handling for frame dragging. Keep dependencies minimal.
- Keep the geometry in **pure functions**, separate from UI code: `effectivePage(step, defaults)`, `printableMm(page)`, `layoutRectMm(page, layout)`, `pageRects(step, defaults) → [{n, col, row, xmin, ymin, xmax, ymax}]` in CRS units, `densify(rect, n)`, `toLatLng(points, crs)`, `defaultCrs(scale, center, layoutSizeKm)`, `formatScale`, `formatOneCm`, `formatDistance`.
- Self-test: opening the page with `#test` (or `?test`) runs assertions on those functions and shows pass/fail. At minimum:
  - A3 portrait, 10 mm margins → printable 277 x 400 mm;
  - 1:2,500, one page → 692.5 m x 1,000 m; 2 x 2 → 1,385 m x 2,000 m;
  - 1:25,000, 2 x 2 → 13,850 m x 20,000 m;
  - landscape swaps the width and height;
  - overlap of 10 mm on 2 x 2 at 1:10,000 → layout (2 x 277 − 10) x 10 m = 5,440 m wide, and page 2 starts at x = 267 mm x 10 m = 2,670 m from the left edge;
  - page numbering is row-major;
  - `formatOneCm(25000)` → `1 cm = 250 m`; `formatOneCm(2500000)` → `1 cm = 25 km`;
  - `defaultCrs(25000, [-33.87, 151.21])` → `EPSG:7856`; `defaultCrs(1000000, …)` → `EPSG:3577`;
  - a projected round trip (lat/lon → CRS → lat/lon) stays within 1e-7°.
- Layout: a sidebar (step list, settings, info, warnings, import/export) plus a full-height map, usable on a laptop screen; the sidebar can collapse. Clean, simple CSS, no CSS framework needed.
- Show numbers with thousands separators (`1:10,000,000`).
- No backend, no API keys, no tracking.

## 6. Deliverables

In the folder `print-map-planner/` of this repository:

1. `index.html`: the tool (single file, inline JS/CSS).
2. `example-config.json`: the full 8-step plan from section 1, all 2 x 2 A3 portrait with 10 mm margins:
   - steps 1–5 centred on Sydney (-33.87, 151.21) in `EPSG:7856`;
   - steps 6–7 in `EPSG:3577`, centred so that each contains the previous step;
   - step 8 in `EPSG:3577` at about (-20, 134), in landscape if that fits Australia better.
3. `README.md`:
   - what the tool does and how to run it locally (`python3 -m http.server` from the repo root, then open `/print-map-planner/`);
   - the **config format specification** (section 3, including the footprint maths and the page numbering), written so that the Part 2 renderer can be built from the README alone;
   - a short note on Part 2.

Also add a card linking to the tool in the repository's root `index.html`, in the same style as the existing "photo collage" card.

## 7. Acceptance checklist

- [ ] Loading `example-config.json` shows 8 steps. Step 3's info panel reads `1:25,000`, `1 cm = 250 m`, page `6.93 km x 10 km`, layout `13.85 km x 20 km`.
- [ ] Dragging step 4's frame moves it live; the dashed step-3 frame stays put, and a containment warning appears as soon as step 3 sticks out.
- [ ] Step 8's frame looks visibly curved/skewed on the Mercator map, and step 1's looks like a plain rectangle.
- [ ] Changing the default orientation to landscape updates every step without an override, and leaves alone a step that overrides it.
- [ ] Copying the URL into a new tab restores the exact same plan.
- [ ] Downloaded JSON → Load JSON gives an identical plan (round trip).
- [ ] `#test` shows all self-tests passing.
- [ ] The page works when served over http and shows the `file://` warning when opened directly.
