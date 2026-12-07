# Print Map Planner

Part 1 of the OSM print pipeline described in [notes.md](notes.md). It's a single-page web tool for planning a large
printed map as a series of **steps** that zoom out one after another (for example 1:2,500 → 1:10,000,000). Each
step is one map at a fixed scale, printed across a grid of pages (the **layout**). You can pin image thumbnails
(**annotations**) to points on the map.

The planner exports a **plan archive**: `config.json` plus `images/`. A separate local renderer (Part 2, QGIS, not in
this folder) reads the archive and produces one PDF per page.

- `index.html` is the whole tool: one file with inline JS and CSS and no build step. Leaflet, proj4js, fflate (zip)
  and idb-keyval (IndexedDB) load from a CDN.
- Everything runs in the browser. Images leave it only inside the exported archive.

## Running it

The OpenStreetMap tile server refuses requests without a `Referer`, so serve the page over http(s). Opened as
`file://`, it shows a warning banner.

```sh
cd <repository root>
python3 -m http.server
# then open http://localhost:8000/print-map-planner/
```

On GitHub Pages it works as is. Add `#test` to the URL to run the self-tests (the result is shown in a toast and in the console).

## Using it

- **Steps**: click to select; ▲ ▼ reorder, ✕ removes. Steps are always numbered 1..N in list order, and annotations
  follow their step when it moves. **Add next step ×2 / ×2.5 / ×4 / ×10 / ×…** inserts a step after the selected one,
  with the same centre and the scale multiplied. **✨ Generate 8-step plan** builds 1:2,500 → 1:10,000,000 around the
  map centre.
- **Selected step**: scale (`25000`, `1:25,000`, `25k`, `2.5M` or a listed value), centre, CRS (with *auto*), and
  per-step overrides of the page and layout. Overridden fields are pink; ↺ resets one to the default.
- **Defaults**: page size (A4/A3/A2/A1/Letter/Tabloid/custom), orientation, margin, overlap and layout, shared by
  every step that doesn't override them.
- **Map**: the selected step is pink with page numbers, the previous step is dashed blue and the next step faint grey
  (*Show all steps* draws all of them). Click a frame to select its step. To move the selected step, drag its frame
  (the move is applied in the step's CRS), turn on *Click map to centre*, or type the centre.
- **Info**: scale as `1:25,000` and `1 cm = 250 m`, the printable area, the ground size of one page and of the layout,
  and the zoom factor from the previous step. The *Plan* section shows the page count and the print cost, at an
  editable $/page (default $1.54, single-sided A3 colour).
- **Warnings** (⚠ in the step list):
  - the frame doesn't contain the previous step's frame;
  - the CRS is unknown, or the frame goes outside its area of use;
  - a thumbnail crosses a page join, falls in the margin or outside the frame, or overlaps another one.
- **Image annotations**: drop an image on the map, or use *＋ Add image…* and click the map. Each one has a title, an
  optional description (≤ 150 characters, because it gets printed), and per-step settings:
  - tick the steps where it appears, or use *Show on all steps that cover this point*;
  - `size` is the long side of the printed thumbnail in mm;
  - drag the thumbnail on the map to offset it from its point. A leader line is drawn, and ↺ puts it back on the point.

  The selected step draws each thumbnail at its true printed footprint (size × scale, in the step's CRS), so you can
  see overlaps and wasted space.
- **Persistence**: the plan autosaves to localStorage and images go to IndexedDB (the page asks for persistent
  storage). If storage is unavailable, the tool still works and says so. **⬇ Export archive** saves
  `plan-<name>.zip`, **⬇ JSON** saves `config.json` alone, and **⧉ Copy JSON** copies it. **⬆ Import** (or drop a
  `.zip` / `.json` on the page) replaces the plan after you confirm. **New plan** clears the plan and its images
  after you confirm.

Frames at small scales look curved or rotated on the Web Mercator map. That's correct: each frame is computed in the
step's own CRS, exactly as the renderer will compute it, and only converted to lat/lon for display.

---

## Plan archive and config format (version 1)

This is the contract between the planner and the renderer.

```
plan-sydney-zoom-out.zip
├── config.json
└── images/
    └── <annotation id>.<ext>     (stored uncompressed; the original filename is kept in config.json)
```

```json
{
  "version": 1,
  "name": "Sydney zoom-out",
  "defaults": {
    "page": { "size": "A3", "width_mm": 297, "height_mm": 420, "orientation": "portrait", "margin_mm": 10, "overlap_mm": 0 },
    "layout": { "cols": 2, "rows": 2 }
  },
  "steps": [
    { "id": 1, "scale": 2500,     "center": [-33.8688, 151.2093], "crs": "EPSG:7856" },
    { "id": 8, "scale": 10000000, "center": [-20, 134],           "crs": "EPSG:3577",
      "page": { "orientation": "landscape" } }
  ],
  "annotations": [
    { "id": "3f9c…e1", "lat": -33.87, "lon": 151.21, "title": "Home", "description": "…",
      "image": "images/3f9c…e1.jpg", "original_filename": "IMG_1234.jpg",
      "steps": { "1": { "size_mm": 60, "offset_mm": [0, 0] },
                 "6": { "size_mm": 25, "offset_mm": [40, -30] } } }
  ]
}
```

| Key | Meaning |
|---|---|
| `version` | Always `1`. |
| `defaults.page` | `size` is a label only (`A4`…`Tabloid`, `custom`). `width_mm` / `height_mm` are the sheet size; `orientation` says which side is wide (landscape → width = the longer side). `margin_mm` is the margin on each side. `overlap_mm` is a strip of map repeated on adjacent pages. |
| `defaults.layout` | `cols` × `rows` pages. |
| `steps[]` | `id` (1..N, in order), `scale` (denominator), `center` `[lat, lon]` in WGS 84, `crs` (`EPSG:nnnn`, projected, metres; always written explicitly), and optional `page` / `layout` overrides, merged over the defaults field by field. |
| `annotations[]` | A geographic point (`lat`, `lon`), `title`, optional `description`, `image` (path inside the archive), `original_filename`, and `steps`: per step id, `size_mm` = thumbnail long side on paper and `offset_mm` = `[x right, y up]` on paper from the point to the thumbnail centre (draw a leader line when it isn't zero). |

### Footprint maths

With `s` = scale and all lengths in mm of paper:

1. Sheet in its orientation: `W × H` (portrait: short side wide; landscape: long side wide).
2. Printable area of one page: `w = W − 2·margin`, `h = H − 2·margin` (A3 portrait, 10 mm margins → 277 × 400).
3. Layout on paper: `Lw = cols·w − (cols−1)·o`, `Lh = rows·h − (rows−1)·o`, with `o = overlap_mm`.
4. Ground (CRS metres) = paper mm · `s` / 1000. There's no scale-factor correction, which matches a QGIS print
   layout at a fixed scale.
5. Project `center` into `crs` → `(cx, cy)`. Layout: `left = cx − Lw·s/2000`, `top = cy + Lh·s/2000`.
6. Page (c, r), counted from the top-left:
   `xmin = left + c·(w − o)·s/1000`, `xmax = xmin + w·s/1000`, `ymax = top − r·(h − o)·s/1000`, `ymin = ymax − h·s/1000`.
7. Page number `n = r·cols + c + 1` (row-major, left → right, top → bottom). Output: `step{id}-page{n}.pdf`.
8. Thumbnail on a step: project the point → `(px, py)`. Its centre is `(px + ox·s/1000, py + oy·s/1000)`, and its
   size is `size_mm` on the long side, keeping the image's aspect ratio.

Self-test check: 2×2 A3 portrait at 1:2,500 = 1,385 m × 2,000 m; landscape at 1:10,000,000 = 8,000 km × 5,540 km.

### CRS

- Auto (the default): below 1:1,000,000 → GDA2020 / MGA zone of the centre (`EPSG:78zz`, Sydney → `EPSG:7856`);
  from 1:1,000,000 → Australian Albers `EPSG:3577`. Outside Australia → WGS 84 / UTM (`EPSG:326zz` / `327zz`).
- A step stays on *auto* while its `crs` equals the auto value, so moving it into another zone updates the CRS.
- Known to the planner: MGA2020 7846–7859, MGA94 28348–28358, Albers 3577 / 9473, WGS 84 UTM, 3857. Any other code
  is kept in the config, but its frame can't be drawn, and the step shows a warning.
- Areas of use used for warnings: MGA zone z → longitude `6z−186`…`6z−180`, latitude −60…−8; Albers → 93.4°E–173.4°E,
  60.6°S–8.5°S. At 1:10,000,000 a frame that includes the northern neighbours goes beyond the Albers area: that
  warning is expected.
