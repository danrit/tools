# OpenStreetMap export printable map

Aim is to export from openstreetmap sources a PDF document to be printed.

I will have that printed on several A3 pages (ie 297mmx420mm)
Printable area per A3 pages (277 mm x 400 mm after 10 mm margins):

## Ideas 

### layouts
Suggested layout: 2 x 2 A3 pages
```
___________
|    |    |
|  1 |  2 |
|____|____|
|    |    |
|  3 |  4 |
|____|____|
```

Suggested layout: 4 x 2 A3 pages
```
____________________
|    |    |    |    |
|  1 |  2 |  3 |  4 |
|____|____|____|____|
|    |    |    |    |
|  5 |  6 |  7 |  8 |
|____|____|____|____|
```

Suggested layout: 6 x 3 A3 pages
```
______________________________
|    |    |    |    |    |    |
|  1 |  2 |  3 |  4 |  5 |  6 |
|____|____|____|____|____|____|
|    |    |    |    |    |    |
|  7 |  8 |  9 | 10 | 11 | 12 |
|____|____|____|____|____|____|
|    |    |    |    |    |    |
| 13 | 14 | 15 | 16 | 17 | 18 |
|____|____|____|____|____|____|
```

### Scales

| Scale | 1cm = | Map surface per page | map surface 2x2 layout | map surface 4x2 layout | map surface 6x3 layout
|---|---|---|---|---|---|
| 1:2,500 | 25 m | 0.6925 km x 1 km | 1.385 km x 2 km | 2.77 km x 2 km | 4.155 km x 3 km |
| 1:5,000 | 50 m | 1.385 km x 2 km | 2.77 km x 4 km | 5.54 km x 4 km | 8.31 km x 6 km |
| 1:10,000 | 100 m | 2.77 km x 4 km | 5.54 km x 8 km | 11.08 km x 8 km | 16.62 km x 12 km |
| 1:25,000 | 250 m | 6.9 km x 10 km | 13.85 km x 20 km | 27.7 km x 20 km | 41.55 km x 30 km |
| 1:50,000 | 500 m | 13.9 km x 20 km | 27.7 km x 40 km | 55.4 km x 40 km | 83.1 km x 60 km |
| 1:100,000 | 1 km | 27.7 km x 40 km | 55.4 km x 80 km | 110.8 km x 80 km | 166.2 km x 120 km |
| 1:200,000 | 2 km | 55.4 km x 80 km | 110.8 km x 160 km | 221.6 km x 160 km | 332.4 km x 240 km |
| 1:250,000 | 2.5 km | 69.25 km x 100 km | 138.5 km x 200 km | 277 km x 200 km | 415.5 km x 300 km |
| 1:500,000 | 5 km | 138.5 km x 200 km | 277 km x 400 km | 554 km x 400 km | 831 km x 600 km |
| 1:1,000,000 | 10 km | 277 km x 400 km | 554 km x 800 km | 1108 km x 800 km | 1662 km x 1200 km |
| 1:2,500,000 | 25 km | 692.5 km x 1000 km | 1385 km x 2000 km | 2770 km x 2000 km | 4155 km x 3000 km |
| 1:10,000,000 | 100 km | 2770 km x 4000 km | 5540 km x 8000 km | 11080 km x 8000 km | 16620 km x 12000 km |

Layout column assumes portrait pages (277 mm wide x 400 mm tall printable), 4 across and 2 down: width = 4 x page width, height = 2 x page height.

## choosen approach

I will use the small 2 x 2 layout but multiple scales:

1. 1:2,500:
2. 1:10,000 ie x 4
3. 1:25,000 ie x 2.5
4. 1:100,000 ie x 4
5. 1:250,000 ie x 2.5
6. 1:1,000,000 ie x 4
7. 1:2,500,000 ie x 2.5
8. 1:10,000,000 ie x4

-> 8 steps x 4 pages = 32 pages

First scale (1:2,500): map centered around the home
...
Las scale (1:10,000,000): map centered on australia + northern neighbour countries

## Print cost

- $1.54 / single-sided A3 color print
- $3.08 / double-sided A3 color print

hypothesis of 32 pages : ~$50 (not including cover, bindings)


## my initial ideas on the process

It will be good to build a tool for that, accepting my input and allowing me to fine-tune the exact map that I want to be printed. The tool shoud at least cater for the choosen approach, but may allow user to specify, different page size, different scale, different layouts...

Whatever the way the export is working it will need, in this example to produce the 32 pages, in 32 different documents for now (will be assemble in a later stage for print) it should take my input at each step: WHERE is the center or what is the boundary box of that 2x2 layout. A web ui to choose that would be great.

I want to be able to add some thumbnails of choosen item at specific location. I envision that the user will be given the option to upload images and link it to a point on the map of one step, adding a title and an optional short description. Plus maybe the option to replicate it on the map of other steps (if the map cover the location).
Extra precision #1 on the thumbnails part: I realised that user may upload BIG images, but for the usage we need only small thumbnails. Those image are unecessarily heavy to manipulate. hence the tool would need to resize the images to much a smaller size.
Extra precision #2 on the thumbnails part: need an option to enable/disable separately the displaying of the thumbnail and the dot on the map for each step where the point is inside the map. (mainly to prevent several close dots to be cramped on a step at smaller scale)

good to have those little things:

- display in the map the box of the previous step map
- allow re-centre of the map box (or frame) by dragging it. But at the same time it may be handy to have the option to disable the feature to allow user to simply move on the map (using the same dragging techniq) or using a different user action that won't conflict.
- display scale (ratio syntax and 1cm=x syntax)

From a previous research it appears that the tool QGIS is a good candidate to achieve that.

 I'm thinking that I want to separate the work in 2: (1) build a simple tool following the approach to build HTML tools described in this article by Simon Willison (standalone HTNL page with embedded Javascipt and CSS: https://simonwillison.net/2025/Dec/10/html-tools/) that would use standard OpenStreetMap tile server to allow user to select the layouts, the multiple scales, the layout, the centering, adding images etc visually on the map, it would produce a configuration archive file. (2) that configuration file would be used after locally on this machine to download the required data source and generate the map with QGIS.

## Building the tool

Two independent parts connected by a **plan archive** (`config.json` + `images/`), which is the contract and can be reused for future maps:

1. **Part 1 - Planner (web, GitHub Pages):** pick the layout, scales and centre of each step visually, and add image annotations (thumbnails at map locations); exports the plan archive.
2. **Part 2 - Renderer (local, MacBook Pro):** reads the plan archive, downloads the data, renders one PDF per page with QGIS, including the thumbnails.

### Key principle: store intent, not boxes

The planner map (Leaflet + OSM tiles) is Web Mercator, but the print is rendered in a proper projection (Mercator scale error across Australia is ~40%). So:

- The config stores, per step: **centre (lat/lon), scale, layout, page size, orientation, margins, overlap, CRS**. No Mercator bbox.
- Both parts compute the page footprints from those values in the target CRS. The planner reprojects the footprint corners (densified edges) with **proj4js** and draws the resulting polygon on Leaflet, so frames at small scales look slightly curved/skewed, which is correct (what you see = what QGIS prints).
- Default CRS by scale (overridable per step):
  - ≤ 1:250,000 → MGA zone 56, `EPSG:7856` (Sydney area; pick the MGA zone from the centre longitude in general).
  - ≥ 1:1,000,000 → Australian Albers, `EPSG:3577`.

### Config format (v1)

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
    { "id": 8, "scale": 10000000, "center": [-20.0, 134.0],   "crs": "EPSG:3577",
      "page": { "orientation": "landscape" } }
  ],
  "annotations": [
    { "id": "3f9c…e1", "lat": -33.87, "lon": 151.21,
      "title": "Home", "description": "…",
      "image": "images/3f9c…e1.jpg", "original_filename": "IMG_1234.HEIC",
      "steps": { "1": { "dot": true,  "thumbnail": true,  "size_mm": 60, "offset_mm": [0, 0] },
                 "6": { "dot": true,  "thumbnail": true,  "size_mm": 25, "offset_mm": [40, -30] },
                 "7": { "dot": false, "thumbnail": true,  "size_mm": 15, "offset_mm": [0, 0] },
                 "8": { "dot": false, "thumbnail": false, "size_mm": 15, "offset_mm": [0, 0] } } }
  ]
}
```

- `defaults` hold the shared settings; each step can override `page` and `layout` (e.g. a landscape page or a different layout for step 8, decided visually in the planner).
- Printable area = page minus margins (A3 portrait: 277 x 400 mm). Ground size = printable mm x scale.
- Page numbering: row-major, left→right, top→bottom (1..cols*rows), as in the diagrams above.
- `overlap_mm` (default 0): with overlap > 0, adjacent pages repeat that strip of map so they can be trimmed or glued.
- The config is about geometry and content only. Data sources and styling are Part 2's choice, made from the scale.
- `annotations` (details in "Image annotations" below):
  - each one is a **geographic point**, not tied to a single step;
  - `steps` maps each step id whose frame covers the point to its settings there:
    - `dot` = whether the point marker (dot) is drawn on that step;
    - `thumbnail` = whether the thumbnail (with its title, and its leader line when the offset is non-zero) is drawn on that step;
    - `dot` and `thumbnail` are **independent** (e.g. thumbnail without dot, or dot without thumbnail, to avoid cramped dots at small scales). An entry with both `false` draws nothing but keeps its `size_mm` / `offset_mm`, so re-enabling restores them. The renderer skips steps with no entry;
    - `size_mm` = thumbnail long side on paper;
    - `offset_mm` = [x right, y up] from the point to the thumbnail centre on paper, drawn with a leader line when non-zero;
  - `image` is a path inside the archive. It is the **already-resized** thumbnail (see "Image handling"), never the original upload.

### Plan archive

```
plan-sydney.zip         (format suggested, see below)
|-- config.json
|-- images/
    |-- 3f9c...e1.jpg        (resized thumbnail, ~500 px long side; named by annotation id or content hash; original filename kept in the JSON)
    |-- ...
```

- Archive format is an implementation choice. **Suggestion:** zip, because it opens easily on macOS/Windows and in Python (`zipfile`), and **fflate** can build and read it in the browser (~8 KB gz, `zipSync` / `unzipSync`; store JPEGs uncompressed). Tar or another format is fine if implementation reveals a reason.
- Also offer **Download JSON only**, for plans without images.

### Part 1 - Planner (HTML tool)

Style: Simon Willison's "HTML tools" (https://simonwillison.net/2025/Dec/10/html-tools/): a single `index.html` with inline JS/CSS, no build step, libraries from a CDN (e.g. Leaflet, proj4js, an archive library, an IndexedDB helper), hosted on GitHub Pages. Everything runs client-side: images never leave the browser except in the exported archive.

Features:
- **Step list:** add, remove, reorder steps; set the scale per step; preset to create the next step from the current one (x4 / x2.5 zoom-out, same centre).
- **Settings:** page size presets (A4/A3/A2 + custom), orientation, margins, overlap, layout (cols x rows), CRS. Editable as global defaults and as per-step overrides.
- **Map frames:**
  - selected step: its page grid drawn with page numbers;
  - re-centre by dragging the frame (see "Map interaction modes" below);
  - previous step's frame shown dashed, next step's frame shown faintly.
- **Info panel:**
  - scale as a ratio (`1:25,000`) and as `1 cm = 250 m`;
  - ground size of one page and of the whole layout;
  - page count across all steps.
- **Warnings:**
  - a step whose frame doesn't fully contain the previous step's frame;
  - an unknown CRS, or a CRS whose valid area doesn't cover the frame.
- **Persistence:**
  - autosave the config (JSON) to localStorage;
  - store images as Blobs in **IndexedDB**, keyed by annotation id (localStorage is text-only and ~5 MB, too small for images). **Suggestion:** use a small helper such as idb-keyval, and request persistent storage (`navigator.storage.persist()`) so the browser is less likely to clear it;
  - wrap all storage access in try/catch; the tool must still work if storage is unavailable;
  - buttons:
    - **Export archive** (config + images), **Export JSON only**, Copy JSON;
    - **Import** an archive or a JSON file (file picker or drag-and-drop): replaces the current plan, after asking for confirmation.
  - "New plan" clears localStorage and IndexedDB, after asking for confirmation.
- **OSM tile usage policy:** show the attribution and don't pre-fetch or cache tiles. The page must be served over http(s) (GitHub Pages; `python3 -m http.server` locally), not opened as `file://`, because the tile server blocks requests that have no Referer.

#### Map interaction modes

The map has several competing mouse/touch gestures (pan, drag frame, place a point, drag a thumbnail). They are separated explicitly:

- **Move frame** toggle in the toolbar, **default ON**:
  - ON: dragging the selected step's frame re-centres it (updates `center`); dragging anywhere else still pans the map;
  - OFF: the frame is inert and dragging always pans the map.
- Clicking the map does **not** re-centre (removed to avoid conflicts). The centre can also be typed (lat/lon fields).
- **Place point** is an explicit mode (button, one-shot): the next map click sets the annotation's location, then the tool returns to normal mode.
- Dragging a thumbnail to set its `offset_mm` only works for the currently selected annotation.
- The current mode is always visible (toolbar state + cursor), and `Esc` returns to normal mode.

#### Image handling

- Uploads can be huge (phone photos, 5-20 MB, possibly HEIC); the printed thumbnail is at most a few cm, so the tool **resizes in the browser at upload time**:
  - long side limited to **~500 px** (about 300 dpi at 40 mm), never upscaled; the limit is a setting;
  - re-encoded as **JPEG, quality ~0.85**; transparency flattened onto white;
  - only the resized image is kept (IndexedDB and archive); the original is discarded, only `original_filename` is kept in the JSON;
- Show the resulting size (px and KB) next to the thumbnail in the annotation panel.

#### Image annotations

- **Adding one:**
  - choose an image (file picker or drag-and-drop) and click the map to place the point;
  - set a title and an optional short description (max ~150 characters, since it is printed);
  - it starts with dot and thumbnail both shown on the **current step only**; other steps are opted in explicitly (below). Steps created later do not show it automatically.
- **Which steps it appears on:**
  - per step, two **independent** checkboxes: **Show dot** (`dot`) and **Show thumbnail** (`thumbnail`), listed only for steps whose frame covers the point;
  - unticking one hides only that element on that step (e.g. hide the dot to avoid cramped dots at small scales, while keeping the thumbnail); unticking both hides the annotation on that step but keeps its size/offset;
  - steps that do not cover the point show no checkboxes (greyed, with a hint).
  - **Per-step decluttering:** the selected step also lists every annotation its frame covers, with the same two checkboxes, plus "all dots on/off" and "all thumbnails on/off", so a crowded step can be cleaned up in one place.
- **Print settings per step** (thumbnails crowd together at small scales, so each step has its own):
  - `dot`;
  - `thumbnail`;
  - `size_mm`;
  - `offset_mm`, set by dragging the thumbnail away from its point, with a leader line drawn between them (only when the thumbnail is shown; the leader line still points to the location when the dot is hidden).
- **Map preview:**
  - on the selected step, draw the dot only where `dot` is true and the thumbnail only where `thumbnail` is true;
  - draw each shown thumbnail of the selected step at its **true printed footprint** (size_mm x scale, in the step's CRS), so overlaps and wasted space are visible;
  - show the image itself inside the footprint;
  - list annotations in the side panel; click one to select it, then edit or delete it.
- **Warnings** (only for elements shown on the selected step):
  - thumbnail crosses a **page join** in the layout (it would be cut across two sheets);
  - thumbnail falls in the margin or outside the frame;
  - thumbnails overlap each other.

### Part 2 - Renderer (local, QGIS)

- **Run QGIS from a script, not the GUI.** A PyQGIS script (run with QGIS's bundled Python; install QGIS with `brew install --cask qgis`):
  1. extracts the plan archive and reads `<planner_export>.json` or `<planner_export>.zip`;
  2. computes the page extents in each step's CRS;
  3. builds a print layout from a template `.qgz` (fixed scale, page size, margins, plus a scale bar with the ratio and the "1 cm = x" text, page/step label and attribution);
  4. exports **one PDF per page**: `step{N}-page{M}.pdf`, 32 files for the chosen approach. Assembly for print comes later.
- **Data per scale band (Sydney example):**
  - 1:2,500 - 1:250,000:
    - start from the Geofabrik `australia-latest.osm.pbf` (~980 MB);
    - clip it with `osmium extract` to a box covering all detailed steps (~300 x 400 km, est. 100-200 MB);
    - convert it once to GeoPackage with `ogr2ogr` (reading `.pbf` directly in QGIS is slow).
  - 1:1,000,000 - 1:2,500,000: OSM filtered to major features (`osmium tags-filter`: motorway/trunk/primary roads, places, admin boundaries, large water), or Natural Earth.
  - 1:10,000,000: **Natural Earth 1:10m** (made for this scale). Don't download raw OSM for Australia's neighbours (~4 GB, useless detail).
- **Napkin math for requirements:**
  - total download ~1.3 GB, plan for 20-30 GB of free disk;
  - osmium clip ~1-2 min, gpkg conversion ~5-15 min;
  - QGIS uses < 8 GB RAM;
  - filter data at small scales, or a page could take minutes to render.
- **Rendering approach, still to decide: prototype both on one page, then pick.**
  - (a) **Raw OSM + Natural Earth** with custom QGIS styles per scale band: most detail and control; styling is real work.
  - (b) **Vector tiles with a ready MapLibre style** imported into QGIS (OpenFreeMap "liberty" / OpenMapTiles schema, or a Protomaps PMTiles extract): looks good fast and is simplified per zoom; tiles stop at z14, so there's less detail at 1:2,500.
- **Annotations:**
  - per step, build a point layer of the annotations with `dot` or `thumbnail` true on that step, with attributes image path, title, dot, thumbnail, size_mm, offset_mm;
  - style it with two symbol layers, each shown only when its flag is true (data-defined): a dot marker (`dot`), and a **Raster image marker** (`thumbnail`) whose file, size (mm) and offset come from those attributes;
  - label it with the title, using **label callouts** for the leader line when the offset is non-zero;
  - descriptions: probably a numbered key in the page margin rather than text on the map (decide when prototyping).
- **Attribution on every page:** "© OpenStreetMap contributors"; add "© OpenMapTiles" if using (b); Natural Earth is public domain.
