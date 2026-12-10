# Session Transcript: ca468d61-cd24-42b0-a456-f975fabd3dae

## Stats

Session: ca468d61-cd24-42b0-a456-f975fabd3dae

- Start: 2026-12-09T19:15:54.063Z
- End: 2026-12-09T19:26:29.584Z

| Model | Input | Output | Cache Write | Cache Read |
| --- | --- | --- | --- | --- |
| claude-opus-5-5 | 76 | 211327 | 300947 | 3210698 |

---

## Transcript

[USER]
<local-command-caveat>The command below was run directly in Claude Code, not sent to you as a request, and its output goes straight to the user. It's recorded here as context for later messages.</local-command-caveat>

[USER]
<command-name>/model</command-name>
            <command-message>model</command-message>
            <command-args></command-args>

[USER]
<local-command-stdout>Set model to `Opus 5.5` and saved as your default for new sessions</local-command-stdout>

[USER]
read @pr


[TOOL CALL: Bash]
{"command":"ls -la; ls -d pr* 2>/dev/null","description":"List files in the working directory"}

[TOOL RESULT]
Exit code 1
total 48
drwxr-xr-x   4 gabriel.damour  staff    128 10 Dec 06:13 .
drwxr-xr-x@ 14 gabriel.damour  staff    448  7 Dec 23:22 ..
-rw-r--r--   1 gabriel.damour  staff  17828 10 Dec 06:13 notes.md
-rw-r--r--   1 gabriel.damour  staff    158  7 Dec 23:09 PROMPT.md
(eval):1: no matches found: pr*


[TOOL CALL: Bash]
{"command":"cat /Users/gabriel.damour/IdeaProjects/tools/print-map-planner/PROMPT.md","description":"Show the prompt file"}

[TOOL RESULT]
# Print map planner

open the local file [notes.md](notes.md) and follow the instructions in section "Part 1 – Planner (HTML tool)" to implement that tool.


[TOOL CALL: Read]
{"file_path":"/Users/gabriel.damour/IdeaProjects/tools/print-map-planner/notes.md"}

[TOOL RESULT]
1	# OpenStreetMap export printable map
2	
3	Aim is to export from openstreetmap sources a PDF document to be printed.
4	
5	I will have that printed on several A3 pages (ie 297mmx420mm)
6	Printable area per A3 pages (277 mm x 400 mm after 10 mm margins):
7	
8	## Ideas 
9	
10	### layouts
11	Suggested layout: 2 x 2 A3 pages
12	```
13	___________
14	|    |    |
15	|  1 |  2 |
16	|____|____|
17	|    |    |
18	|  3 |  4 |
19	|____|____|
20	```
21	
22	Suggested layout: 4 x 2 A3 pages
23	```
24	____________________
25	|    |    |    |    |
26	|  1 |  2 |  3 |  4 |
27	|____|____|____|____|
28	|    |    |    |    |
29	|  5 |  6 |  7 |  8 |
30	|____|____|____|____|
31	```
32	
33	Suggested layout: 6 x 3 A3 pages
34	```
35	______________________________
36	|    |    |    |    |    |    |
37	|  1 |  2 |  3 |  4 |  5 |  6 |
38	|____|____|____|____|____|____|
39	|    |    |    |    |    |    |
40	|  7 |  8 |  9 | 10 | 11 | 12 |
41	|____|____|____|____|____|____|
42	|    |    |    |    |    |    |
43	| 13 | 14 | 15 | 16 | 17 | 18 |
44	|____|____|____|____|____|____|
45	```
46	
47	### Scales
48	
49	| Scale | 1cm = | Map surface per page | map surface 2x2 layout | map surface 4x2 layout | map surface 6x3 layout
50	|---|---|---|---|---|---|
51	| 1:2,500 | 25 m | 0.6925 km x 1 km | 1.385 km x 2 km | 2.77 km x 2 km | 4.155 km x 3 km |
52	| 1:5,000 | 50 m | 1.385 km x 2 km | 2.77 km x 4 km | 5.54 km x 4 km | 8.31 km x 6 km |
53	| 1:10,000 | 100 m | 2.77 km x 4 km | 5.54 km x 8 km | 11.08 km x 8 km | 16.62 km x 12 km |
54	| 1:25,000 | 250 m | 6.9 km x 10 km | 13.85 km x 20 km | 27.7 km x 20 km | 41.55 km x 30 km |
55	| 1:50,000 | 500 m | 13.9 km x 20 km | 27.7 km x 40 km | 55.4 km x 40 km | 83.1 km x 60 km |
56	| 1:100,000 | 1 km | 27.7 km x 40 km | 55.4 km x 80 km | 110.8 km x 80 km | 166.2 km x 120 km |
57	| 1:200,000 | 2 km | 55.4 km x 80 km | 110.8 km x 160 km | 221.6 km x 160 km | 332.4 km x 240 km |
58	| 1:250,000 | 2.5 km | 69.25 km x 100 km | 138.5 km x 200 km | 277 km x 200 km | 415.5 km x 300 km |
59	| 1:500,000 | 5 km | 138.5 km x 200 km | 277 km x 400 km | 554 km x 400 km | 831 km x 600 km |
60	| 1:1,000,000 | 10 km | 277 km x 400 km | 554 km x 800 km | 1108 km x 800 km | 1662 km x 1200 km |
61	| 1:2,500,000 | 25 km | 692.5 km x 1000 km | 1385 km x 2000 km | 2770 km x 2000 km | 4155 km x 3000 km |
62	| 1:10,000,000 | 100 km | 2770 km x 4000 km | 5540 km x 8000 km | 11080 km x 8000 km | 16620 km x 12000 km |
63	
64	Layout column assumes portrait pages (277 mm wide x 400 mm tall printable), 4 across and 2 down: width = 4 x page width, height = 2 x page height.
65	
66	## choosen approach
67	
68	I will use the small 2 x 2 layout but multiple scales:
69	
70	1. 1:2,500:
71	2. 1:10,000 ie x 4
72	3. 1:25,000 ie x 2.5
73	4. 1:100,000 ie x 4
74	5. 1:250,000 ie x 2.5
75	6. 1:1,000,000 ie x 4
76	7. 1:2,500,000 ie x 2.5
77	8. 1:10,000,000 ie x4
78	
79	-> 8 steps x 4 pages = 32 pages
80	
81	First scale (1:2,500): map centered around the home
82	...
83	Las scale (1:10,000,000): map centered on australia + northern neighbour countries
84	
85	## Print cost
86	
87	- $1.54 / single-sided A3 color print
88	- $3.08 / double-sided A3 color print
89	
90	hypothesis of 32 pages : ~$50 (not including cover, bindings)
91	
92	
93	## my initial ideas on the process
94	
95	It will be good to build a tool for that, accepting my input and allowing me to fine-tune the exact map that I want to be printed. The tool shoud at least cater for the choosen approach, but may allow user to specify, different page size, different scale, different layouts...
96	
97	Whatever the way the export is working it will need, in this example to produce the 32 pages, in 32 different documents for now (will be assemble in a later stage for print) it should take my input at each step: WHERE is the center or what is the boundary box of that 2x2 layout. A web ui to choose that would be great.
98	
99	I want to be able to add some thumbnails of choosen item at specific location. I envision that the user will be given the option to upload images and link it to a point on the map of one step, adding a title and an optional short description. Plus maybe the option to replicate it on the map of other steps (if the map cover the location).
100	Extra precision #1 on the thumbnails part: I realised that user may upload BIG images, but for the usage we need only small thumbnails. Those image are unecessarily heavy to manipulate. hence the tool would need to resize the images to much a smaller size.
101	Extra precision #2 on the thumbnails part: need an option to enable/disable the displaying of the thumbnail and the dot on the map for each step where the point is inside the map. (mainly to prevent several close dots to be cramped on a step at smaller scale)
102	
103	good to have those little things:
104	
105	- display in the map the box of the previous step map
106	- allow re-centre of the map box (or frame) by dragging it. But at the same time it may be handy to have the option to disable the feature to allow user to simply move on the map (using the same dragging techniq) or using a different user action that won't conflict.
107	- display scale (ratio syntax and 1cm=x syntax)
108	
109	From a previous research it appears that the tool QGIS is a good candidate to achieve that.
110	
111	 I'm thinking that I want to separate the work in 2: (1) build a simple tool following the approach to build HTML tools described in this article by Simon Willison (standalone HTNL page with embedded Javascipt and CSS: https://simonwillison.net/2025/Dec/10/html-tools/) that would use standard OpenStreetMap tile server to allow user to select the layouts, the multiple scales, the layout, the centering, adding images etc visually on the map, it would produce a configuration archive file. (2) that configuration file would be used after locally on this machine to download the required data source and generate the map with QGIS.
112	
113	## Building the tool
114	
115	Two independent parts connected by a **plan archive** (`config.json` + `images/`), which is the contract and can be reused for future maps:
116	
117	1. **Part 1 - Planner (web, GitHub Pages):** pick the layout, scales and centre of each step visually, and add image annotations (thumbnails at map locations); exports the plan archive.
118	2. **Part 2 - Renderer (local, MacBook Pro):** reads the plan archive, downloads the data, renders one PDF per page with QGIS, including the thumbnails.
119	
120	### Key principle: store intent, not boxes
121	
122	The planner map (Leaflet + OSM tiles) is Web Mercator, but the print is rendered in a proper projection (Mercator scale error across Australia is ~40%). So:
123	
124	- The config stores, per step: **centre (lat/lon), scale, layout, page size, orientation, margins, overlap, CRS**. No Mercator bbox.
125	- Both parts compute the page footprints from those values in the target CRS. The planner reprojects the footprint corners (densified edges) with **proj4js** and draws the resulting polygon on Leaflet, so frames at small scales look slightly curved/skewed, which is correct (what you see = what QGIS prints).
126	- Default CRS by scale (overridable per step):
127	  - ≤ 1:250,000 → MGA zone 56, `EPSG:7856` (Sydney area; pick the MGA zone from the centre longitude in general).
128	  - ≥ 1:1,000,000 → Australian Albers, `EPSG:3577`.
129	
130	### Config format (v1)
131	
132	```json
133	{
134	  "version": 1,
135	  "name": "Sydney zoom-out",
136	  "defaults": {
137	    "page": { "size": "A3", "width_mm": 297, "height_mm": 420, "orientation": "portrait", "margin_mm": 10, "overlap_mm": 0 },
138	    "layout": { "cols": 2, "rows": 2 }
139	  },
140	  "steps": [
141	    { "id": 1, "scale": 2500,     "center": [-33.87, 151.21], "crs": "EPSG:7856" },
142	    { "id": 8, "scale": 10000000, "center": [-20.0, 134.0],   "crs": "EPSG:3577",
143	      "page": { "orientation": "landscape" } }
144	  ],
145	  "annotations": [
146	    { "id": "3f9c…e1", "lat": -33.87, "lon": 151.21,
147	      "title": "Home", "description": "…",
148	      "image": "images/3f9c…e1.jpg", "original_filename": "IMG_1234.HEIC",
149	      "steps": { "1": { "enabled": true,  "size_mm": 60, "offset_mm": [0, 0] },
150	                 "6": { "enabled": true,  "size_mm": 25, "offset_mm": [40, -30] },
151	                 "7": { "enabled": false, "size_mm": 15, "offset_mm": [0, 0] } } }
152	  ]
153	}
154	```
155	
156	- `defaults` hold the shared settings; each step can override `page` and `layout` (e.g. a landscape page or a different layout for step 8, decided visually in the planner).
157	- Printable area = page minus margins (A3 portrait: 277 x 400 mm). Ground size = printable mm x scale.
158	- Page numbering: row-major, left→right, top→bottom (1..cols*rows), as in the diagrams above.
159	- `overlap_mm` (default 0): with overlap > 0, adjacent pages repeat that strip of map so they can be trimmed or glued.
160	- The config is about geometry and content only. Data sources and styling are Part 2's choice, made from the scale.
161	- `annotations` (details in "Image annotations" below):
162	  - each one is a **geographic point**, not tied to a single step;
163	  - `steps` maps each step id whose frame covers the point to its settings there:
164	    - `enabled` = whether the dot **and** the thumbnail are drawn on that step (toggled together). A disabled entry keeps its `size_mm` / `offset_mm`, so re-enabling restores them. The renderer skips disabled entries and steps with no entry;
165	    - `size_mm` = thumbnail long side on paper;
166	    - `offset_mm` = [x right, y up] from the point to the thumbnail centre on paper, drawn with a leader line when non-zero;
167	  - `image` is a path inside the archive. It is the **already-resized** thumbnail (see "Image handling"), never the original upload.
168	
169	### Plan archive
170	
171	```
172	plan-sydney.zip         (format suggested, see below)
173	├── config.json
174	└── images/
175	    ├── 3f9c…e1.jpg        (resized thumbnail, ~500 px long side; named by annotation id or content hash; original filename kept in the JSON)
176	    └── …
177	```
178	
179	- Archive format is an implementation choice. **Suggestion:** zip, because it opens easily on macOS/Windows and in Python (`zipfile`), and **fflate** can build and read it in the browser (~8 KB gz, `zipSync` / `unzipSync`; store JPEGs uncompressed). Tar or another format is fine if implementation reveals a reason.
180	- Also offer **Download JSON only**, for plans without images.
181	
182	### Part 1 - Planner (HTML tool)
183	
184	Style: Simon Willison's "HTML tools" (https://simonwillison.net/2025/Dec/10/html-tools/): a single `index.html` with inline JS/CSS, no build step, libraries from a CDN (e.g. Leaflet, proj4js, an archive library, an IndexedDB helper), hosted on GitHub Pages. Everything runs client-side: images never leave the browser except in the exported archive.
185	
186	Features:
187	- **Step list:** add, remove, reorder steps; set the scale per step; preset to create the next step from the current one (x4 / x2.5 zoom-out, same centre).
188	- **Settings:** page size presets (A4/A3/A2 + custom), orientation, margins, overlap, layout (cols x rows), CRS. Editable as global defaults and as per-step overrides.
189	- **Map frames:**
190	  - selected step: its page grid drawn with page numbers;
191	  - re-centre by dragging the frame (see "Map interaction modes" below);
192	  - previous step's frame shown dashed, next step's frame shown faintly.
193	- **Info panel:**
194	  - scale as a ratio (`1:25,000`) and as `1 cm = 250 m`;
195	  - ground size of one page and of the whole layout;
196	  - page count across all steps.
197	- **Warnings:**
198	  - a step whose frame doesn't fully contain the previous step's frame;
199	  - an unknown CRS, or a CRS whose valid area doesn't cover the frame.
200	- **Persistence:**
201	  - autosave the config (JSON) to localStorage;
202	  - store images as Blobs in **IndexedDB**, keyed by annotation id (localStorage is text-only and ~5 MB, too small for images). **Suggestion:** use a small helper such as idb-keyval, and request persistent storage (`navigator.storage.persist()`) so the browser is less likely to clear it;
203	  - wrap all storage access in try/catch; the tool must still work if storage is unavailable;
204	  - buttons:
205	    - **Export archive** (config + images), **Export JSON only**, Copy JSON;
206	    - **Import** an archive or a JSON file (file picker or drag-and-drop): replaces the current plan, after asking for confirmation.
207	  - "New plan" clears localStorage and IndexedDB, after asking for confirmation.
208	- **OSM tile usage policy:** show the attribution and don't pre-fetch or cache tiles. The page must be served over http(s) (GitHub Pages; `python3 -m http.server` locally), not opened as `file://`, because the tile server blocks requests that have no Referer.
209	
210	#### Map interaction modes (Part 1)
211	
212	The map has several competing mouse/touch gestures (pan, drag frame, place a point, drag a thumbnail). They are separated explicitly:
213	
214	- **Move frame** toggle in the toolbar, **default ON**:
215	  - ON: dragging the selected step's frame re-centres it (updates `center`); dragging anywhere else still pans the map;
216	  - OFF: the frame is inert and dragging always pans the map.
217	- Clicking the map does **not** re-centre (removed to avoid conflicts). The centre can also be typed (lat/lon fields).
218	- **Place point** is an explicit mode (button, one-shot): the next map click sets the annotation's location, then the tool returns to normal mode.
219	- Dragging a thumbnail to set its `offset_mm` only works for the currently selected annotation.
220	- The current mode is always visible (toolbar state + cursor), and `Esc` returns to normal mode.
221	
222	#### Image handling (Part 1)
223	
224	- Uploads can be huge (phone photos, 5-20 MB, possibly HEIC); the printed thumbnail is at most a few cm, so the tool **resizes in the browser at upload time**:
225	  - long side limited to **~500 px** (about 300 dpi at 40 mm), never upscaled; the limit is a setting;
226	  - re-encoded as **JPEG, quality ~0.85**; transparency flattened onto white;
227	  - only the resized image is kept (IndexedDB and archive); the original is discarded, only `original_filename` is kept in the JSON;
228	- Show the resulting size (px and KB) next to the thumbnail in the annotation panel.
229	
230	#### Image annotations (Part 1)
231	
232	- **Adding one:**
233	  - choose an image (file picker or drag-and-drop) and click the map to place the point;
234	  - set a title and an optional short description (max ~150 characters, since it is printed);
235	  - it starts enabled on the **current step only**; other steps are opted in explicitly (below). Steps created later do not enable it automatically.
236	- **Which steps it appears on:**
237	  - per-step **Show dot + thumbnail** checkbox (`enabled`), listed only for steps whose frame covers the point; unticking hides both on that step (used to avoid cramped dots at small scales) but keeps its size/offset;
238	  - steps that do not cover the point show no checkbox (greyed, with a hint).
239	- **Print settings per step** (thumbnails crowd together at small scales, so each step has its own):
240	  - `enabled`;
241	  - `size_mm`;
242	  - `offset_mm`, set by dragging the thumbnail away from its point, with a leader line drawn between them.
243	- **Map preview:**
244	  - only `enabled` annotations are drawn on the selected step;
245	  - draw each thumbnail of the selected step at its **true printed footprint** (size_mm x scale, in the step's CRS), so overlaps and wasted space are visible;
246	  - show the image itself inside the footprint;
247	  - list annotations in the side panel; click one to select it, then edit or delete it.
248	- **Warnings:**
249	  - thumbnail crosses a **page join** in the layout (it would be cut across two sheets);
250	  - thumbnail falls in the margin or outside the frame;
251	  - thumbnails overlap each other.
252	
253	### Part 2 - Renderer (local, QGIS)
254	
255	- **Run QGIS from a script, not the GUI.** A PyQGIS script (run with QGIS's bundled Python; install QGIS with `brew install --cask qgis`):
256	  1. extracts the plan archive and reads `<planner_export>.json` or `<planner_export>.zip`;
257	  2. computes the page extents in each step's CRS;
258	  3. builds a print layout from a template `.qgz` (fixed scale, page size, margins, plus a scale bar with the ratio and the "1 cm = x" text, page/step label and attribution);
259	  4. exports **one PDF per page**: `step{N}-page{M}.pdf`, 32 files for the chosen approach. Assembly for print comes later.
260	- **Data per scale band (Sydney example):**
261	  - 1:2,500 - 1:250,000:
262	    - start from the Geofabrik `australia-latest.osm.pbf` (~980 MB);
263	    - clip it with `osmium extract` to a box covering all detailed steps (~300 x 400 km, est. 100-200 MB);
264	    - convert it once to GeoPackage with `ogr2ogr` (reading `.pbf` directly in QGIS is slow).
265	  - 1:1,000,000 - 1:2,500,000: OSM filtered to major features (`osmium tags-filter`: motorway/trunk/primary roads, places, admin boundaries, large water), or Natural Earth.
266	  - 1:10,000,000: **Natural Earth 1:10m** (made for this scale). Don't download raw OSM for Australia's neighbours (~4 GB, useless detail).
267	- **Napkin math for requirements:**
268	  - total download ~1.3 GB, plan for 20-30 GB of free disk;
269	  - osmium clip ~1-2 min, gpkg conversion ~5-15 min;
270	  - QGIS uses < 8 GB RAM;
271	  - filter data at small scales, or a page could take minutes to render.
272	- **Rendering approach, still to decide: prototype both on one page, then pick.**
273	  - (a) **Raw OSM + Natural Earth** with custom QGIS styles per scale band: most detail and control; styling is real work.
274	  - (b) **Vector tiles with a ready MapLibre style** imported into QGIS (OpenFreeMap "liberty" / OpenMapTiles schema, or a Protomaps PMTiles extract): looks good fast and is simplified per zoom; tiles stop at z14, so there's less detail at 1:2,500.
275	- **Annotations:**
276	  - per step, build a point layer of the annotations with `enabled: true` on that step, with attributes image path, title, size_mm, offset_mm;
277	  - style it with a **Raster image marker** symbol whose file, size (mm) and offset come from those attributes (data-defined);
278	  - label it with the title, using **label callouts** for the leader line when the offset is non-zero;
279	  - descriptions: probably a numbered key in the page margin rather than text on the map (decide when prototyping).
280	- **Attribution on every page:** "© OpenStreetMap contributors"; add "© OpenMapTiles" if using (b); Natural Earth is public domain.
281	


[TOOL CALL: Bash]
{"command":"cd /Users/gabriel.damour/IdeaProjects/tools && git show --stat HEAD~0 HEAD~3 | head -40; ls","description":"Show recent commit file changes and repo layout"}

[TOOL RESULT]
commit 4df850f4a7476df74488d84128f840d1fe76f652
Author: Gabriel Damour <gabriel.damour@carsguide.com.au>
Date:   Thu Dec 10 06:14:39 2026 +1100

    OpenStreetMap export printable map: updated instructions for print-map-planner + remove previous generation of code

 print-map-planner/README.md  |  135 ----
 print-map-planner/index.html | 1407 ------------------------------------------
 print-map-planner/notes.md   |   46 +-
 3 files changed, 36 insertions(+), 1552 deletions(-)

commit 315b65a0fe2e6f44eea7cfb5581fab6519b16010
Author: Gabriel Damour <gabriel.damour@carsguide.com.au>
Date:   Mon Dec 7 23:47:04 2026 +1100

    print-map-planner: tweak requirements + rewrite by claude

 index.html                   |    2 +-
 print-map-planner/README.md  |  280 +++------
 print-map-planner/index.html | 1407 ++++++++++++++++++++++++++++++++++++++++++
 3 files changed, 1503 insertions(+), 186 deletions(-)
bash
images
index.html
photo-collage
print-map-planner
python
README.md
tools.iml
Shell cwd was reset to /Users/gabriel.damour/IdeaProjects/tools/print-map-planner


[THINKING]
I'm treating `@pr` as PROMPT.md and writing a fresh index.html for Part 1 of notes.md, since the last commit removed the old version on purpose. Checking how the repo links its tools next.



[TOOL CALL: Bash]
{"command":"cd /Users/gabriel.damour/IdeaProjects/tools && grep -n -i \"print-map\\|href\" index.html | head -20","description":"Check how the root page links tools"}

[TOOL RESULT]
24:        <a class="link" href="photo-collage/index.html">photo collage tool</a>: (up to 4 photos) with optional date and description
31:        <a class="link" href="print-map-planner/index.html">print map planner</a>: plan a large printed map from OpenStreetMap data
Shell cwd was reset to /Users/gabriel.damour/IdeaProjects/tools/print-map-planner


[ASSISTANT]
The root page already links to `print-map-planner/index.html`. Writing the tool now.

[TOOL CALL: Write]
{"file_path":"/Users/gabriel.damour/IdeaProjects/tools/print-map-planner/index.html","content":"<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n<title>Print map planner</title>\n<link rel=\"stylesheet\" href=\"https://unpkg.com/leaflet@1.9.4/dist/leaflet.css\">\n<style>\n  :root { --accent:#c62828; --sel:#0a6cff; --bg:#f6f6f4; --line:#ddd; --muted:#666; --warn:#b26a00; --err:#c62828; }\n  * { box-sizing: border-box; }\n  html, body { margin:0; height:100%; font:13px/1.4 system-ui, -apple-system, \"Segoe UI\", sans-serif; color:#222; }\n  body { display:flex; }\n  #side { width:400px; min-width:320px; height:100%; overflow-y:auto; background:var(--bg); border-right:1px solid var(--line); padding:10px 12px 40px; }\n  #mapwrap { flex:1; position:relative; height:100%; }\n  #map { position:absolute; inset:0; }\n  h1 { font-size:17px; margin:0 0 6px; }\n  h2 { font-size:14px; margin:0 0 6px; display:flex; align-items:center; gap:6px; justify-content:space-between; }\n  section { background:#fff; border:1px solid var(--line); border-radius:6px; padding:8px 10px; margin:8px 0; }\n  details > summary { cursor:pointer; font-weight:600; font-size:14px; }\n  label { display:block; color:var(--muted); font-size:12px; }\n  label.inline { display:inline-flex; align-items:center; gap:4px; color:#222; font-size:13px; }\n  input[type=text], input[type=number], select, textarea { width:100%; font:inherit; padding:3px 5px; border:1px solid #bbb; border-radius:4px; background:#fff; color:#222; }\n  input:disabled, select:disabled { background:#eee; color:#888; }\n  textarea { resize:vertical; min-height:44px; }\n  button { font:inherit; padding:3px 8px; border:1px solid #aaa; border-radius:4px; background:#fff; cursor:pointer; }\n  button:hover { background:#f0f0f0; }\n  button:disabled { opacity:.45; cursor:default; }\n  button.primary { background:var(--sel); color:#fff; border-color:var(--sel); }\n  button.danger { color:var(--err); border-color:var(--err); }\n  .row { display:flex; gap:6px; align-items:center; flex-wrap:wrap; }\n  .grid2 { display:grid; grid-template-columns:1fr 1fr; gap:4px 8px; }\n  .grid3 { display:grid; grid-template-columns:1fr 1fr 1fr; gap:4px 8px; }\n  .muted { color:var(--muted); }\n  .small { font-size:11px; }\n  .banner { background:#fff3cd; border:1px solid #e0c36a; padding:6px 8px; border-radius:4px; margin:6px 0; }\n  ul.steps, ul.annots { list-style:none; margin:0; padding:0; }\n  .step-row, .annot-row { display:flex; align-items:center; gap:6px; padding:4px 6px; border:1px solid transparent; border-radius:4px; cursor:pointer; }\n  .step-row:hover, .annot-row:hover { background:#f3f6ff; }\n  .step-row.sel, .annot-row.sel { background:#e6efff; border-color:#9bbcff; }\n  .step-row .sn { font-weight:700; width:20px; text-align:right; }\n  .step-row .sd, .annot-row .ad { flex:1; min-width:0; }\n  .step-row small, .annot-row small { display:block; color:var(--muted); white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }\n  .step-row .sbtns button { padding:0 5px; font-size:11px; }\n  .badge { font-size:11px; padding:0 5px; border-radius:8px; white-space:nowrap; }\n  .badge.warn { background:#fff0d6; color:var(--warn); }\n  .badge.err { background:#ffe0e0; color:var(--err); }\n  .warnings { margin:6px 0 0; padding:0; list-style:none; }\n  .warnings li { padding:3px 6px; margin:2px 0; border-radius:3px; }\n  .warnings li.warn { background:#fff0d6; color:#7a4a00; }\n  .warnings li.err { background:#ffe0e0; color:#8b0000; }\n  .info td { padding:1px 6px 1px 0; vertical-align:top; }\n  .info td:first-child { color:var(--muted); white-space:nowrap; }\n  .annot-row img, .annot-row .noimg { width:36px; height:36px; object-fit:cover; border-radius:3px; background:#ddd; flex:none; }\n  .preview { max-width:100%; max-height:160px; display:block; margin:4px 0; border:1px solid var(--line); }\n  table.ast { width:100%; border-collapse:collapse; margin-top:4px; }\n  table.ast th { text-align:left; font-weight:600; font-size:11px; color:var(--muted); }\n  table.ast td, table.ast th { padding:2px 3px; border-bottom:1px solid #eee; }\n  table.ast input[type=number] { width:52px; padding:1px 3px; }\n  table.ast tr.off td { color:#aaa; }\n  .map-toolbar { position:absolute; top:10px; left:50%; transform:translateX(-50%); z-index:1000; background:rgba(255,255,255,.95); border:1px solid #bbb; border-radius:6px; padding:5px 8px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 4px rgba(0,0,0,.2); white-space:nowrap; }\n  .mode { padding:2px 8px; border-radius:10px; background:#eee; }\n  .mode.place { background:#ffe8a8; font-weight:600; }\n  .mode.drag { background:#d8e8ff; }\n  #map.cur-move, #map.cur-move .leaflet-interactive { cursor:move !important; }\n  #map.cur-grab, #map.cur-grab .leaflet-interactive { cursor:grab !important; }\n  #map.cur-place, #map.cur-place .leaflet-interactive { cursor:crosshair !important; }\n  .page-num { display:flex !important; align-items:center; justify-content:center; font:700 22px system-ui, sans-serif; color:var(--accent); text-shadow:0 0 3px #fff, 0 0 3px #fff, 0 0 6px #fff; pointer-events:none; }\n  .frame-label { font:600 12px system-ui, sans-serif; color:#333; text-shadow:0 0 3px #fff, 0 0 3px #fff; white-space:nowrap; pointer-events:none; }\n  .affine-img { position:absolute; left:0; top:0; width:100px; height:100px; transform-origin:0 0; pointer-events:none; max-width:none !important; max-height:none !important; }\n  #toast { position:fixed; bottom:16px; left:50%; transform:translateX(-50%); z-index:3000; display:flex; flex-direction:column; gap:6px; align-items:center; pointer-events:none; }\n  #toast div { background:#333; color:#fff; padding:6px 12px; border-radius:5px; box-shadow:0 2px 8px rgba(0,0,0,.3); max-width:560px; }\n  #toast div.err { background:#a01818; }\n  #dropOverlay { display:none; position:fixed; inset:0; z-index:4000; background:rgba(10,108,255,.15); border:4px dashed var(--sel); align-items:center; justify-content:center; font-size:22px; font-weight:600; color:#0a3c8f; pointer-events:none; }\n  body.dragover #dropOverlay { display:flex; }\n  .counter { float:right; }\n</style>\n</head>\n<body>\n<aside id=\"side\"></aside>\n<main id=\"mapwrap\">\n  <div id=\"map\"></div>\n  <div class=\"map-toolbar\" id=\"toolbar\"></div>\n</main>\n<div id=\"toast\"></div>\n<div id=\"dropOverlay\">Drop a plan (.zip / .json) or an image (drop on the map to place it there)</div>\n<input type=\"file\" id=\"fileImport\" accept=\".zip,.json,application/zip,application/json\" hidden>\n<input type=\"file\" id=\"fileImage\" accept=\"image/*,.heic,.heif\" hidden>\n\n<script src=\"https://unpkg.com/leaflet@1.9.4/dist/leaflet.js\"></script>\n<script src=\"https://cdn.jsdelivr.net/npm/proj4@2.11.0/dist/proj4.js\"></script>\n<script src=\"https://cdn.jsdelivr.net/npm/fflate@0.8.2/umd/index.js\"></script>\n<script src=\"https://cdn.jsdelivr.net/npm/idb-keyval@6.2.1/dist/umd.js\"></script>\n<script>\n'use strict';\n/* ====================================================================\n   Print map planner — Part 1 of \"OpenStreetMap export printable map\".\n   Plans steps (scale, centre, CRS, page/layout) and image annotations,\n   exports a plan archive (config.json + images/) for the QGIS renderer.\n   ==================================================================== */\n\n// ---------- constants & small helpers ----------\nconst LS_PLAN = 'print-map-planner.plan';\nconst LS_UI = 'print-map-planner.ui';\nconst LS_CRS = 'print-map-planner.crsdefs';\nconst HEIC_LIB = 'https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js';\nconst PAGE_SIZES = { A4: [210, 297], A3: [297, 420], A2: [420, 594], A1: [594, 841] };\nconst SCALE_PRESETS = [2500, 5000, 10000, 25000, 50000, 100000, 200000, 250000, 500000, 1000000, 2500000, 10000000];\nconst DEFAULT_CENTER = [-33.87, 151.21];\nconst DEFAULT_THUMB_MM = 40;\nconst JPEG_QUALITY = 0.85;\n\nconst $ = (s, r = document) => r.querySelector(s);\nconst esc = s => String(s ?? '').replace(/[&<>\"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '\"': '&quot;', \"'\": '&#39;' }[c]));\nconst round6 = v => Math.round(v * 1e6) / 1e6;\nconst wrapLon = lon => ((((lon + 180) % 360) + 360) % 360) - 180;\nconst fmtInt = n => Math.round(n).toLocaleString('en-US');\nconst fmtScale = n => '1:' + fmtInt(n);\nfunction fmtNum(v, maxFrac) { return v.toLocaleString('en-US', { maximumFractionDigits: maxFrac }); }\nfunction fmtDist(m) {\n  if (!isFinite(m)) return '?';\n  if (m < 1000) return fmtNum(m, m < 10 ? 2 : m < 100 ? 1 : 0) + ' m';\n  const km = m / 1000;\n  return fmtNum(km, km < 10 ? 3 : km < 100 ? 2 : km < 1000 ? 1 : 0) + ' km';\n}\nfunction fmtBytes(b) { return b < 1024 ? b + ' B' : b < 1048576 ? fmtNum(b / 1024, 0) + ' KB' : fmtNum(b / 1048576, 1) + ' MB'; }\nfunction parseScale(v) {\n  const s = String(v).replace(/^\\s*1\\s*:\\s*/, '').replace(/[,\\s_]/g, '');\n  const n = Math.round(parseFloat(s));\n  return n > 0 && isFinite(n) ? n : null;\n}\nfunction uuid() {\n  if (window.crypto?.randomUUID) return crypto.randomUUID();\n  const b = new Uint8Array(16); crypto.getRandomValues(b);\n  return [...b].map(x => x.toString(16).padStart(2, '0')).join('');\n}\nfunction slug(s) { return (String(s || 'plan').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'plan'); }\nfunction toast(msg, kind = 'info', ms = 3500) {\n  const d = document.createElement('div'); d.textContent = msg; if (kind === 'err') d.className = 'err';\n  $('#toast').appendChild(d); setTimeout(() => d.remove(), ms);\n}\nfunction loadScript(src) {\n  return new Promise((res, rej) => {\n    const s = document.createElement('script'); s.src = src; s.onload = res;\n    s.onerror = () => rej(new Error('could not load ' + src)); document.head.appendChild(s);\n  });\n}\nfunction download(blob, name) {\n  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;\n  document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);\n}\n\n// ---------- storage (all wrapped: the tool works without it) ----------\nconst storageOk = { ls: true, idb: true };\nfunction lsGet(k) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : null; } catch (e) { storageOk.ls = false; return null; } }\nfunction lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { storageOk.ls = false; return false; } }\nfunction lsDel(k) { try { localStorage.removeItem(k); } catch (e) { /* ignore */ } }\nlet idbStore = null;\ntry { idbStore = idbKeyval.createStore('print-map-planner', 'images'); } catch (e) { storageOk.idb = false; }\nasync function idbSet(k, v) { if (!idbStore) return false; try { await idbKeyval.set(k, v, idbStore); return true; } catch (e) { storageOk.idb = false; return false; } }\nasync function idbGet(k) { if (!idbStore) return undefined; try { return await idbKeyval.get(k, idbStore); } catch (e) { storageOk.idb = false; return undefined; } }\nasync function idbDel(k) { if (!idbStore) return; try { await idbKeyval.del(k, idbStore); } catch (e) { /* ignore */ } }\nasync function idbClear() { if (!idbStore) return; try { await idbKeyval.clear(idbStore); } catch (e) { /* ignore */ } }\nlet persistAsked = false;\nfunction askPersist() {\n  if (persistAsked) return; persistAsked = true;\n  try { navigator.storage?.persist?.().catch(() => {}); } catch (e) { /* ignore */ }\n}\n\n// images in memory: id -> { blob, url }\nconst images = new Map();\nfunction setImage(id, blob) { const o = images.get(id); if (o?.url) URL.revokeObjectURL(o.url); images.set(id, { blob }); }\nfunction dropImage(id) { const o = images.get(id); if (o?.url) URL.revokeObjectURL(o.url); images.delete(id); }\nfunction imageUrl(id) { const r = images.get(id); if (!r) return null; if (!r.url) r.url = URL.createObjectURL(r.blob); return r.url; }\nasync function storeImage(id, blob) { setImage(id, blob); askPersist(); await idbSet('img:' + id, blob); }\n\n// ---------- CRS registry ----------\nlet customDefs = lsGet(LS_CRS) || {};\nconst ALBERS = '+proj=aea +lat_0=0 +lon_0=132 +lat_1=-18 +lat_2=-36 +x_0=0 +y_0=0 +ellps=GRS80 +towgs84=0,0,0,0,0,0,0 +units=m +no_defs';\nfunction utmInfo(code, name, z, south, datum, lat) {\n  const cm = z * 6 - 183;\n  return { code, name, projected: true, def: `+proj=utm +zone=${z}${south ? ' +south' : ''} ${datum} +units=m +no_defs`, area: [cm - 3, lat[0], cm + 3, lat[1]] };\n}\nfunction crsInfo(raw) {\n  const code = String(raw || '').trim().toUpperCase(); let m;\n  if ((m = code.match(/^EPSG:78(4[6-9]|5\\d)$/))) { const z = +m[1]; return utmInfo(code, `GDA2020 / MGA zone ${z}`, z, true, '+ellps=GRS80 +towgs84=0,0,0,0,0,0,0', [-60, -8]); }\n  if ((m = code.match(/^EPSG:283(4[6-9]|5\\d)$/))) { const z = +m[1]; return utmInfo(code, `GDA94 / MGA zone ${z}`, z, true, '+ellps=GRS80 +towgs84=0,0,0,0,0,0,0', [-60, -8]); }\n  if ((m = code.match(/^EPSG:32([67])(\\d\\d)$/))) {\n    const z = +m[2]; if (z < 1 || z > 60) return null; const south = m[1] === '7';\n    return utmInfo(code, `WGS 84 / UTM zone ${z}${south ? 'S' : 'N'}`, z, south, '+datum=WGS84', south ? [-80, 0] : [0, 84]);\n  }\n  if (code === 'EPSG:3577') return { code, name: 'GDA94 / Australian Albers', projected: true, def: ALBERS, area: [93.41, -60.55, 173.77, -8.47] };\n  if (code === 'EPSG:9473') return { code, name: 'GDA2020 / Australian Albers', projected: true, def: ALBERS, area: [93.41, -60.55, 173.77, -8.47] };\n  if (code === 'EPSG:3857') return { code, name: 'WGS 84 / Pseudo-Mercator', projected: true, def: 'EPSG:3857', area: [-180, -85.06, 180, 85.06] };\n  if (['EPSG:4326', 'EPSG:4283', 'EPSG:7844'].includes(code)) return { code, name: 'Geographic (lat/lon, degrees)', projected: false };\n  if (customDefs[code]) { const d = customDefs[code]; return { code, name: 'Custom proj4 definition', projected: !/\\+proj=(longlat|latlong|lonlat)/.test(d), def: d, area: null, custom: true }; }\n  return null;\n}\nconst projCache = new Map();\nfunction projFor(code) {\n  const info = crsInfo(code); if (!info || !info.projected) return null;\n  let p = projCache.get(info.def);\n  if (!p) { try { p = proj4('EPSG:4326', info.def); } catch (e) { return null; } projCache.set(info.def, p); }\n  return p;\n}\nfunction autoCrs(scale, lat, lon) {\n  if (scale >= 1000000) return 'EPSG:3577';\n  const zone = Math.floor((wrapLon(lon) + 180) / 6) + 1;\n  if (lat < 0 && zone >= 46 && zone <= 59) return 'EPSG:' + (7800 + zone); // GDA2020 / MGA\n  return 'EPSG:' + (lat < 0 ? 32700 : 32600) + zone;\n}\nfunction applyAutoCrs(step) { if (step.crs_auto) step.crs = autoCrs(step.scale, step.center[0], step.center[1]); }\n\n// ---------- plan model ----------\nfunction defaultPlan() {\n  const scales = [2500, 10000, 25000, 100000, 250000, 1000000, 2500000, 10000000];\n  return {\n    version: 1,\n    name: 'Sydney zoom-out',\n    defaults: {\n      page: { size: 'A3', width_mm: 297, height_mm: 420, orientation: 'portrait', margin_mm: 10, overlap_mm: 0 },\n      layout: { cols: 2, rows: 2 },\n    },\n    steps: scales.map((s, i) => {\n      const center = s >= 10000000 ? [-20, 134] : [...DEFAULT_CENTER];\n      return { id: i + 1, scale: s, center, crs: autoCrs(s, center[0], center[1]), crs_auto: true };\n    }),\n    annotations: [],\n  };\n}\nfunction renumber(p) {\n  const map = {};\n  p.steps.forEach((s, i) => { map[s.id] = i + 1; });\n  p.steps.forEach((s, i) => { s.id = i + 1; });\n  p.annotations.forEach(a => {\n    const ns = {};\n    for (const [k, v] of Object.entries(a.steps || {})) if (map[k] != null) ns[map[k]] = v;\n    a.steps = ns;\n  });\n}\nfunction normalisePlan(p) {\n  if (!p || typeof p !== 'object' || !Array.isArray(p.steps)) throw new Error('not a plan file (no \"steps\")');\n  if (p.version !== 1) throw new Error('unsupported plan version ' + p.version);\n  const d = defaultPlan().defaults;\n  p.name = p.name || 'Untitled plan';\n  p.defaults = p.defaults || {};\n  p.defaults.page = Object.assign({}, d.page, p.defaults.page);\n  p.defaults.layout = Object.assign({}, d.layout, p.defaults.layout);\n  p.steps = p.steps.map((s, i) => {\n    const center = Array.isArray(s.center) && s.center.length === 2 ? [+s.center[0], +s.center[1]] : [...DEFAULT_CENTER];\n    const scale = parseScale(s.scale) || 25000;\n    const step = Object.assign({}, s, { id: s.id ?? i + 1, scale, center });\n    step.crs_auto = s.crs_auto ?? !s.crs;\n    step.crs = s.crs || autoCrs(scale, center[0], center[1]);\n    return step;\n  });\n  if (!p.steps.length) p.steps = defaultPlan().steps.slice(0, 1);\n  p.annotations = (Array.isArray(p.annotations) ? p.annotations : []).map(a => {\n    const id = a.id || uuid();\n    const steps = {};\n    for (const [k, v] of Object.entries(a.steps || {})) {\n      steps[k] = { enabled: !!v.enabled, size_mm: +v.size_mm || DEFAULT_THUMB_MM, offset_mm: Array.isArray(v.offset_mm) ? [+v.offset_mm[0] || 0, +v.offset_mm[1] || 0] : [0, 0] };\n    }\n    return Object.assign({}, a, {\n      id, lat: a.lat ?? null, lon: a.lon ?? null, title: a.title || '', description: a.description || '',\n      image: a.image || `images/${id}.jpg`, original_filename: a.original_filename || '', steps,\n    });\n  });\n  renumber(p);\n  return p;\n}\n\nlet plan;\ntry { plan = normalisePlan(lsGet(LS_PLAN)); } catch (e) { plan = defaultPlan(); }\nconst ui = Object.assign({ selectedStep: 1, selectedAnnot: null, moveFrame: true, maxImagePx: 500, view: null, open: {} }, lsGet(LS_UI) || {});\nui.mode = 'normal'; ui.placeTarget = null; ui.placeIsNew = false;\nif (!plan.steps.some(s => s.id === ui.selectedStep)) ui.selectedStep = plan.steps[0].id;\n\nfunction selStep() { return plan.steps.find(s => s.id === ui.selectedStep) || plan.steps[0]; }\nfunction stepIdx(step) { return plan.steps.indexOf(step); }\nfunction getAnnot(id) { return plan.annotations.find(a => a.id === id); }\nfunction effPage(step) { return Object.assign({}, plan.defaults.page, step.page || {}); }\nfunction effLayout(step) { return Object.assign({}, plan.defaults.layout, step.layout || {}); }\nfunction pageDims(p) { // [w, h] in mm after orientation\n  const a = Math.min(p.width_mm, p.height_mm), b = Math.max(p.width_mm, p.height_mm);\n  return p.orientation === 'landscape' ? [b, a] : [a, b];\n}\nfunction printableMm(p) { const [w, h] = pageDims(p); return [w - 2 * p.margin_mm, h - 2 * p.margin_mm]; }\nfunction pageLabel(p) { return (p.size && p.size !== 'custom' ? p.size : `${p.width_mm}×${p.height_mm}`) + ' ' + p.orientation; }\n\nfunction saveUi() { const { mode, placeTarget, placeIsNew, ...rest } = ui; lsSet(LS_UI, rest); }\nfunction save() { lsSet(LS_PLAN, plan); saveUi(); }\n\n// ---------- geometry (computed in each step's own CRS) ----------\nlet gcache = new Map();\nfunction invalidate() { gcache = new Map(); }\nfunction geom(step) { let g = gcache.get(step); if (!g) { g = stepGeom(step); gcache.set(step, g); } return g; }\nfunction stepGeom(step) {\n  const info = crsInfo(step.crs), proj = projFor(step.crs);\n  const page = effPage(step), layout = effLayout(step);\n  const [pw, ph] = printableMm(page);\n  const ov = Math.max(0, +page.overlap_mm || 0);\n  const cols = Math.max(1, Math.round(layout.cols) || 1), rows = Math.max(1, Math.round(layout.rows) || 1);\n  const k = step.scale / 1000; // ground metres per paper mm\n  const g = { step, info, proj, page, layout, pw, ph, ov, cols, rows, k, ok: false };\n  if (!proj || !(pw > 0 && ph > 0) || ov >= Math.min(pw, ph)) return g;\n  let c;\n  try { c = proj.forward([step.center[1], step.center[0]]); } catch (e) { return g; }\n  if (!isFinite(c[0]) || !isFinite(c[1])) return g;\n  const wmm = cols * pw - (cols - 1) * ov, hmm = rows * ph - (rows - 1) * ov;\n  Object.assign(g, { wmm, hmm, cx: c[0], cy: c[1], xmin: c[0] - wmm * k / 2, xmax: c[0] + wmm * k / 2, ymin: c[1] - hmm * k / 2, ymax: c[1] + hmm * k / 2 });\n  g.pages = [];\n  for (let r = 0; r < rows; r++) for (let col = 0; col < cols; col++) {\n    const xmin = g.xmin + col * (pw - ov) * k, ymax = g.ymax - r * (ph - ov) * k;\n    g.pages.push({ n: r * cols + col + 1, r, c: col, xmin, xmax: xmin + pw * k, ymin: ymax - ph * k, ymax });\n  }\n  g.ok = true;\n  return g;\n}\n// rectangle (in CRS units) -> densified [lat, lon] ring with continuous longitudes\nfunction ring(g, b, n = 24) {\n  const corners = [[b.xmin, b.ymax], [b.xmax, b.ymax], [b.xmax, b.ymin], [b.xmin, b.ymin]];\n  const pts = []; let prevLon = null;\n  for (let i = 0; i < 4; i++) {\n    const a = corners[i], c = corners[(i + 1) % 4];\n    for (let j = 0; j < n; j++) {\n      const t = j / n;\n      let [lon, lat] = g.proj.inverse([a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t]);\n      if (!isFinite(lon) || !isFinite(lat)) continue;\n      if (prevLon != null) { while (lon - prevLon > 180) lon -= 360; while (lon - prevLon < -180) lon += 360; }\n      prevLon = lon; pts.push([lat, lon]);\n    }\n  }\n  return pts;\n}\nfunction inRect(b, x, y, eps = 0) { return x >= b.xmin - eps && x <= b.xmax + eps && y >= b.ymin - eps && y <= b.ymax + eps; }\nfunction rectIn(inner, outer, eps = 1e-6) { return inner.xmin >= outer.xmin - eps && inner.xmax <= outer.xmax + eps && inner.ymin >= outer.ymin - eps && inner.ymax <= outer.ymax + eps; }\nfunction rectsOverlap(a, b) { return a.xmin < b.xmax && b.xmin < a.xmax && a.ymin < b.ymax && b.ymin < a.ymax; }\nfunction fwd(g, lat, lon) { try { const p = g.proj.forward([wrapLon(lon), lat]); return isFinite(p[0]) && isFinite(p[1]) ? p : null; } catch (e) { return null; } }\nfunction covers(step, a) { const g = geom(step); if (!g.ok || a.lat == null) return false; const p = fwd(g, a.lat, a.lon); return !!p && inRect(g, p[0], p[1]); }\n\n// printed footprint of an annotation thumbnail on a step\nfunction thumbGeom(a, step) {\n  const st = a.steps?.[step.id]; const g = geom(step);\n  if (!st || !g.ok || a.lat == null) return null;\n  const p = fwd(g, a.lat, a.lon); if (!p) return null;\n  const ar = (a.image_width_px || 4) / (a.image_height_px || 3);\n  const L = +st.size_mm || DEFAULT_THUMB_MM;\n  const wmm = ar >= 1 ? L : L * ar, hmm = ar >= 1 ? L / ar : L;\n  const cx = p[0] + st.offset_mm[0] * g.k, cy = p[1] + st.offset_mm[1] * g.k;\n  return { st, px: p[0], py: p[1], cx, cy, wmm, hmm, xmin: cx - wmm * g.k / 2, xmax: cx + wmm * g.k / 2, ymin: cy - hmm * g.k / 2, ymax: cy + hmm * g.k / 2, covered: inRect(g, p[0], p[1]) };\n}\n\n// ---------- warnings ----------\nfunction annotWarnings(step) {\n  const g = geom(step), out = [], list = [];\n  if (!g.ok) return out;\n  for (const a of plan.annotations) {\n    const tg = thumbGeom(a, step); if (!tg || !tg.st.enabled) continue;\n    const name = `“${a.title || 'Untitled'}”`;\n    if (!tg.covered) out.push({ level: 'warn', text: `${name}: its point is outside this step's frame.`, annot: a.id });\n    else if (!rectIn(tg, g)) out.push({ level: 'warn', text: `${name}: thumbnail falls in the margin / outside the frame.`, annot: a.id });\n    else if (!g.pages.some(p => rectIn(tg, p))) out.push({ level: 'warn', text: `${name}: thumbnail crosses a page join (it would be cut across two sheets).`, annot: a.id });\n    list.push([a, tg]);\n  }\n  for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {\n    if (rectsOverlap(list[i][1], list[j][1])) out.push({ level: 'warn', text: `“${list[i][0].title || 'Untitled'}” and “${list[j][0].title || 'Untitled'}” thumbnails overlap.`, annot: list[i][0].id });\n  }\n  return out;\n}\nfunction stepWarnings(step) {\n  const w = [], g = geom(step);\n  if (!g.info) w.push({ level: 'err', text: `Unknown CRS “${step.crs}”: look it up or paste a proj4 definition below.`, unknownCrs: true });\n  else if (!g.info.projected) w.push({ level: 'err', text: `${step.crs} is geographic (degrees): choose a projected CRS in metres.` });\n  if (!(g.pw > 0 && g.ph > 0)) w.push({ level: 'err', text: 'Margins leave no printable area.' });\n  else if (g.ov >= Math.min(g.pw, g.ph)) w.push({ level: 'err', text: 'Overlap must be smaller than the printable page.' });\n  if (!g.ok) return w;\n  const ar = g.info.area;\n  if (ar) {\n    const out = ring(g, g, 8).some(([lat, lon]) => { lon = wrapLon(lon); return lon < ar[0] || lon > ar[2] || lat < ar[1] || lat > ar[3]; });\n    if (out) w.push({ level: 'warn', text: `Frame extends outside the valid area of ${g.info.code} (lon ${ar[0]}…${ar[2]}, lat ${ar[1]}…${ar[3]}).` });\n  }\n  const prev = plan.steps[stepIdx(step) - 1];\n  if (prev) {\n    const pg = geom(prev);\n    if (pg.ok) {\n      const eps = g.k * 0.01;\n      const inside = ring(pg, pg, 16).every(([lat, lon]) => { const p = fwd(g, lat, lon); return p && inRect(g, p[0], p[1], eps); });\n      if (!inside) w.push({ level: 'warn', text: `Frame does not fully contain step ${prev.id}'s frame.` });\n    }\n  }\n  return w.concat(annotWarnings(step));\n}\n\n// ---------- image handling ----------\nfunction loadImgEl(blob) {\n  return new Promise((res, rej) => {\n    const url = URL.createObjectURL(blob); const im = new Image();\n    im.onload = () => { res(im); setTimeout(() => URL.revokeObjectURL(url), 0); };\n    im.onerror = () => { URL.revokeObjectURL(url); rej(new Error('cannot decode')); };\n    im.src = url;\n  });\n}\nasync function decodeImage(file, triedHeic = false) {\n  try { return await createImageBitmap(file, { imageOrientation: 'from-image' }); } catch (e) { /* fall through */ }\n  try { return await loadImgEl(file); } catch (e) { /* fall through */ }\n  if (!triedHeic && (/\\.(heic|heif)$/i.test(file.name || '') || /hei[cf]/i.test(file.type || ''))) {\n    toast('Converting HEIC image…');\n    if (!window.heic2any) await loadScript(HEIC_LIB);\n    let jpg = await heic2any({ blob: file, toType: 'image/jpeg', quality: 0.92 });\n    if (Array.isArray(jpg)) jpg = jpg[0];\n    return decodeImage(jpg, true);\n  }\n  throw new Error('unsupported or corrupt image');\n}\nfunction canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }\nasync function processImage(file) {\n  const src = await decodeImage(file);\n  const sw = src.naturalWidth || src.width, sh = src.naturalHeight || src.height;\n  const maxPx = Math.max(50, +ui.maxImagePx || 500);\n  const r = Math.min(1, maxPx / Math.max(sw, sh)); // never upscale\n  const tw = Math.max(1, Math.round(sw * r)), th = Math.max(1, Math.round(sh * r));\n  // step down by halves for a smoother result on huge photos\n  let cur = src, cw = sw, ch = sh;\n  while (cw / 2 >= tw && ch / 2 >= th) {\n    const nw = Math.round(cw / 2), nh = Math.round(ch / 2);\n    const c = canvas(nw, nh), x = c.getContext('2d');\n    x.imageSmoothingQuality = 'high'; x.drawImage(cur, 0, 0, nw, nh);\n    cur = c; cw = nw; ch = nh;\n  }\n  const out = canvas(tw, th), ctx = out.getContext('2d');\n  ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, tw, th); // flatten transparency onto white\n  ctx.imageSmoothingQuality = 'high'; ctx.drawImage(cur, 0, 0, tw, th);\n  if (src.close) src.close();\n  const blob = await new Promise((res, rej) => out.toBlob(b => b ? res(b) : rej(new Error('JPEG encoding failed')), 'image/jpeg', JPEG_QUALITY));\n  return { blob, width: tw, height: th };\n}\n\n// ---------- map ----------\nconst map = L.map('map', { zoomSnap: 0.25, zoomDelta: 0.5, wheelPxPerZoomLevel: 120, worldCopyJump: false });\nL.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {\n  maxZoom: 19,\n  attribution: '&copy; <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a> contributors',\n}).addTo(map);\nL.control.scale({ imperial: false, position: 'bottomleft' }).addTo(map);\nmap.createPane('thumbs').style.zIndex = 450;\nmap.createPane('dots').style.zIndex = 460;\nmap.getPane('thumbs').style.pointerEvents = 'none';\nmap.getPane('dots').style.pointerEvents = 'none';\nconst dotsRenderer = L.svg({ pane: 'dots' });\nconst frameLayer = L.layerGroup().addTo(map);\nconst annotLayer = L.layerGroup().addTo(map);\n\n// An image placed by an affine transform from three corners, so the thumbnail\n// follows its true (possibly skewed) printed footprint.\nconst AffineImage = L.Layer.extend({\n  options: { pane: 'thumbs' },\n  initialize(url, corners, opacity) { this._url = url; this._c = corners; this._op = opacity; },\n  onAdd() {\n    const el = this._el = L.DomUtil.create('img', 'affine-img leaflet-zoom-hide');\n    el.src = this._url; el.draggable = false; el.alt = ''; if (this._op != null) el.style.opacity = this._op;\n    this.getPane().appendChild(el); this._update();\n  },\n  onRemove() { L.DomUtil.remove(this._el); },\n  getEvents() { return { zoom: this._update, zoomend: this._update, viewreset: this._update }; },\n  _update() {\n    if (!this._map || !this._el) return;\n    const [tl, tr, bl] = this._c.map(ll => this._map.latLngToLayerPoint(ll)), S = 100;\n    this._el.style.transform = `matrix(${(tr.x - tl.x) / S},${(tr.y - tl.y) / S},${(bl.x - tl.x) / S},${(bl.y - tl.y) / S},${tl.x},${tl.y})`;\n  },\n});\n\nfunction renderMap() {\n  frameLayer.clearLayers(); annotLayer.clearLayers();\n  const st = selStep(), i = stepIdx(st), prev = plan.steps[i - 1], next = plan.steps[i + 1];\n  const outline = (step, style, label) => {\n    const g = geom(step); if (!g.ok) return;\n    const r = ring(g, g, 32);\n    L.polygon(r, Object.assign({ fill: false, interactive: false }, style)).addTo(frameLayer);\n    if (label) {\n      const [lon, lat] = g.proj.inverse([g.xmin, g.ymax]);\n      L.marker([lat, lon], { interactive: false, keyboard: false, icon: L.divIcon({ className: 'frame-label', html: label, iconSize: null, iconAnchor: [0, 18] }) }).addTo(frameLayer);\n    }\n  };\n  if (next) outline(next, { color: '#666', weight: 1, opacity: 0.45 }, `<span style=\"opacity:.6\">next: step ${next.id} · ${fmtScale(next.scale)}</span>`);\n  if (prev) outline(prev, { color: '#333', weight: 2, dashArray: '8 6', opacity: 0.8 }, `prev: step ${prev.id} · ${fmtScale(prev.scale)}`);\n  const g = geom(st);\n  if (g.ok) {\n    for (const p of g.pages) {\n      L.polygon(ring(g, p, 24), { color: '#c62828', weight: 1.5, fillColor: '#c62828', fillOpacity: 0.04, interactive: false }).addTo(frameLayer);\n      const [lon, lat] = g.proj.inverse([(p.xmin + p.xmax) / 2, (p.ymin + p.ymax) / 2]);\n      L.marker([lat, lon], { interactive: false, keyboard: false, icon: L.divIcon({ className: 'page-num', html: String(p.n), iconSize: [40, 30], iconAnchor: [20, 15] }) }).addTo(frameLayer);\n    }\n    L.polygon(ring(g, g, 32), { color: '#c62828', weight: 3, fill: false, interactive: false }).addTo(frameLayer);\n    L.circleMarker([st.center[0], st.center[1]], { radius: 3, color: '#c62828', weight: 1, fillOpacity: 1, interactive: false, renderer: dotsRenderer }).addTo(frameLayer);\n    outline(st, { opacity: 0 }, `<b>step ${st.id} · ${fmtScale(st.scale)}</b>`);\n  }\n  // annotations of the selected step\n  for (const a of plan.annotations) {\n    if (a.lat == null) continue;\n    const sel = a.id === ui.selectedAnnot;\n    const tg = g.ok ? thumbGeom(a, st) : null;\n    if (!tg || !tg.st.enabled) {\n      if (sel) L.circleMarker([a.lat, a.lon], { radius: 6, color: '#0a6cff', weight: 2, fill: false, dashArray: '3 3', interactive: false, renderer: dotsRenderer }).addTo(annotLayer);\n      continue;\n    }\n    const ll = (x, y) => { const [lon, lat] = g.proj.inverse([x, y]); return L.latLng(lat, lon); };\n    // leader line from the point to the nearest edge of the thumbnail\n    const nx = Math.min(Math.max(tg.px, tg.xmin), tg.xmax), ny = Math.min(Math.max(tg.py, tg.ymin), tg.ymax);\n    if (nx !== tg.px || ny !== tg.py) L.polyline([[a.lat, a.lon], ll(nx, ny)], { color: '#222', weight: 1.5, interactive: false, renderer: dotsRenderer }).addTo(annotLayer);\n    const url = imageUrl(a.id);\n    if (url) new AffineImage(url, [ll(tg.xmin, tg.ymax), ll(tg.xmax, tg.ymax), ll(tg.xmin, tg.ymin)]).addTo(annotLayer);\n    L.polygon(ring(g, tg, 4), { color: sel ? '#0a6cff' : '#333', weight: sel ? 2.5 : 1, fill: !url, fillColor: '#999', fillOpacity: 0.4, interactive: false, renderer: dotsRenderer }).addTo(annotLayer);\n    L.circleMarker([a.lat, a.lon], { radius: 4.5, color: '#fff', weight: 1.5, fillColor: sel ? '#0a6cff' : '#e00', fillOpacity: 1, interactive: false, renderer: dotsRenderer }).addTo(annotLayer);\n  }\n}\n\nfunction frameBounds(steps) {\n  const pts = [];\n  for (const s of steps) { const g = geom(s); if (g.ok) pts.push(...ring(g, g, 8)); }\n  return pts.length ? L.latLngBounds(pts) : null;\n}\nfunction fitFrame() { const b = frameBounds([selStep()]); if (b) map.fitBounds(b, { padding: [40, 40] }); else map.setView(selStep().center, 12); }\nfunction fitAll() { const b = frameBounds(plan.steps); if (b) map.fitBounds(b, { padding: [40, 40] }); }\n\n// ---------- map interaction: frame drag / thumbnail drag / place point ----------\nconst mc = map.getContainer();\nlet drag = null, suppressClickUntil = 0;\n\nfunction hitTest(ll) {\n  const st = selStep(), g = geom(st); if (!g.ok) return null;\n  const p = fwd(g, ll.lat, ll.lng); if (!p) return null;\n  if (ui.selectedAnnot) {\n    const a = getAnnot(ui.selectedAnnot), tg = a && thumbGeom(a, st);\n    if (tg && tg.st.enabled && inRect(tg, p[0], p[1])) return { type: 'thumb', a, tg, g, p0: p, orig: [...tg.st.offset_mm] };\n  }\n  if (ui.moveFrame && inRect(g, p[0], p[1])) return { type: 'frame', st, g, p0: p, c0: [g.cx, g.cy], orig: [...st.center] };\n  return null;\n}\nfunction setCursor(kind) {\n  mc.classList.toggle('cur-move', kind === 'move');\n  mc.classList.toggle('cur-grab', kind === 'grab');\n  mc.classList.toggle('cur-place', kind === 'place');\n}\nlet mapRaf = 0;\nfunction requestMapRender() { if (!mapRaf) mapRaf = requestAnimationFrame(() => { mapRaf = 0; renderMap(); }); }\n\nmc.addEventListener('pointerdown', e => {\n  if (e.button !== 0 || ui.mode !== 'normal' || e.target.closest('.leaflet-control')) return;\n  const hit = hitTest(map.mouseEventToLatLng(e)); if (!hit) return;\n  map.dragging.disable();\n  e.preventDefault(); e.stopPropagation();\n  drag = Object.assign(hit, { pointerId: e.pointerId, moved: false });\n  try { mc.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ }\n  renderToolbar();\n}, true);\n\nmc.addEventListener('pointermove', e => {\n  if (!drag) {\n    if (e.pointerType === 'mouse') {\n      if (ui.mode === 'place') setCursor('place');\n      else { const h = e.buttons ? null : hitTest(map.mouseEventToLatLng(e)); setCursor(h ? (h.type === 'thumb' ? 'grab' : 'move') : null); }\n    }\n    return;\n  }\n  if (e.pointerId !== drag.pointerId) return;\n  const ll = map.mouseEventToLatLng(e), p = fwd(drag.g, ll.lat, ll.lng); if (!p) return;\n  const dx = p[0] - drag.p0[0], dy = p[1] - drag.p0[1];\n  if (drag.type === 'frame') {\n    const [lon, lat] = drag.g.proj.inverse([drag.c0[0] + dx, drag.c0[1] + dy]);\n    if (!isFinite(lat) || !isFinite(lon)) return;\n    drag.st.center = [round6(lat), round6(wrapLon(lon))];\n    const fl = document.getElementById('f_step.lat'), fo = document.getElementById('f_step.lon');\n    if (fl) fl.value = drag.st.center[0]; if (fo) fo.value = drag.st.center[1];\n  } else {\n    const k = drag.g.k, tg = drag.tg;\n    const ox = Math.round(((tg.cx + dx - tg.px) / k) * 2) / 2, oy = Math.round(((tg.cy + dy - tg.py) / k) * 2) / 2;\n    tg.st.offset_mm = [ox, oy];\n  }\n  drag.moved = true; invalidate(); requestMapRender();\n}, true);\n\nfunction endDrag(cancel) {\n  if (!drag) return;\n  const d = drag; drag = null;\n  try { mc.releasePointerCapture(d.pointerId); } catch (err) { /* ignore */ }\n  map.dragging.enable();\n  if (cancel) { if (d.type === 'frame') d.st.center = d.orig; else d.tg.st.offset_mm = d.orig; }\n  if (d.type === 'frame') applyAutoCrs(d.st);\n  if (d.moved) suppressClickUntil = Date.now() + 350;\n  commit();\n}\nmc.addEventListener('pointerup', e => { if (drag && e.pointerId === drag.pointerId) endDrag(false); }, true);\nmc.addEventListener('pointercancel', e => { if (drag && e.pointerId === drag.pointerId) endDrag(true); }, true);\n\nmap.on('click', e => {\n  if (Date.now() < suppressClickUntil) return;\n  if (ui.mode === 'place') {\n    const a = getAnnot(ui.placeTarget);\n    if (a) placeAnnotation(a, e.latlng, ui.placeIsNew);\n    exitMode(false);\n    return;\n  }\n  // select an annotation by clicking its thumbnail or dot on the selected step\n  const st = selStep(), g = geom(st); if (!g.ok) return;\n  const p = fwd(g, e.latlng.lat, e.latlng.lng); if (!p) return;\n  const tol = 8 * 156543.03 * Math.cos(e.latlng.lat * Math.PI / 180) / Math.pow(2, map.getZoom()); // ~8 px in metres\n  for (const a of [...plan.annotations].reverse()) {\n    const tg = thumbGeom(a, st); if (!tg || !tg.st.enabled) continue;\n    if (inRect(tg, p[0], p[1]) || Math.hypot(p[0] - tg.px, p[1] - tg.py) < tol) { ui.selectedAnnot = a.id; commit(); return; }\n  }\n});\nmap.on('moveend', () => { const c = map.getCenter(); ui.view = { c: [round6(c.lat), round6(c.lng)], z: map.getZoom() }; saveUi(); });\n\nfunction placeAnnotation(a, ll, isNew) {\n  a.lat = round6(ll.lat); a.lon = round6(wrapLon(ll.lng));\n  invalidate();\n  if (isNew) {\n    const st = selStep();\n    if (covers(st, a)) a.steps[st.id] = { enabled: true, size_mm: DEFAULT_THUMB_MM, offset_mm: [0, 0] };\n    else toast(`The point is outside step ${st.id}'s frame: enable it on a step that covers it, in the annotation panel.`);\n  }\n  commit();\n}\nfunction enterPlaceMode(id, isNew) { ui.mode = 'place'; ui.placeTarget = id; ui.placeIsNew = isNew; setCursor('place'); commit(); }\nfunction exitMode(cancelled) {\n  if (ui.mode === 'place' && cancelled && ui.placeIsNew) {\n    const a = getAnnot(ui.placeTarget);\n    if (a && a.lat == null) deleteAnnotation(a.id, true);\n  }\n  ui.mode = 'normal'; ui.placeTarget = null; ui.placeIsNew = false; setCursor(null); commit();\n}\ndocument.addEventListener('keydown', e => {\n  if (e.key !== 'Escape') return;\n  if (drag) endDrag(true);\n  else if (ui.mode !== 'normal') exitMode(true);\n});\n\n// ---------- rendering: toolbar & side panel ----------\nfunction renderToolbar() {\n  const a = getAnnot(ui.placeTarget);\n  const mode = drag ? `<span class=\"mode drag\">Dragging ${drag.type === 'frame' ? 'frame' : 'thumbnail'}… (Esc to cancel)</span>`\n    : ui.mode === 'place' ? `<span class=\"mode place\">📍 Click the map to place “${esc(a?.title || 'point')}” — Esc to cancel</span>`\n    : `<span class=\"mode\">Normal</span>`;\n  $('#toolbar').innerHTML = `\n    <label class=\"inline\" title=\"ON: drag the selected step's frame to re-centre it (drag elsewhere pans). OFF: dragging always pans.\">\n      <input type=\"checkbox\" id=\"tb-move\" ${ui.moveFrame ? 'checked' : ''}> Move frame</label>\n    ${mode}\n    <button data-act=\"fit-frame\" title=\"Zoom to the selected step's frame\">Fit frame</button>\n    <button data-act=\"fit-all\" title=\"Zoom to all steps\">Fit all</button>\n    <button data-act=\"annot-add\" title=\"Add an image annotation\">+ Image</button>`;\n}\n\nconst fld = (df, extra = '') => `id=\"f_${df}\" data-f=\"${df}\" ${extra}`;\nfunction pageFields(prefix, p, disabled) {\n  const dis = disabled ? 'disabled' : '';\n  const sizes = [...Object.keys(PAGE_SIZES), 'custom'].map(s => `<option value=\"${s}\" ${p.size === s ? 'selected' : ''}>${s}${PAGE_SIZES[s] ? ` (${PAGE_SIZES[s].join('×')})` : ''}</option>`).join('');\n  return `<div class=\"grid2\">\n    <label>Page size<select ${fld(prefix + '.size', dis)}>${sizes}</select></label>\n    <label>Orientation<select ${fld(prefix + '.orientation', dis)}>\n      <option value=\"portrait\" ${p.orientation === 'portrait' ? 'selected' : ''}>portrait</option>\n      <option value=\"landscape\" ${p.orientation === 'landscape' ? 'selected' : ''}>landscape</option></select></label>\n    <label>Width (mm)<input type=\"number\" min=\"10\" step=\"any\" ${fld(prefix + '.width_mm', dis)} value=\"${p.width_mm}\"></label>\n    <label>Height (mm)<input type=\"number\" min=\"10\" step=\"any\" ${fld(prefix + '.height_mm', dis)} value=\"${p.height_mm}\"></label>\n    <label>Margin (mm)<input type=\"number\" min=\"0\" step=\"any\" ${fld(prefix + '.margin_mm', dis)} value=\"${p.margin_mm}\"></label>\n    <label>Overlap (mm)<input type=\"number\" min=\"0\" step=\"any\" ${fld(prefix + '.overlap_mm', dis)} value=\"${p.overlap_mm}\"></label>\n  </div>`;\n}\nfunction layoutFields(prefix, l, disabled) {\n  const dis = disabled ? 'disabled' : '';\n  return `<div class=\"grid2\">\n    <label>Columns<input type=\"number\" min=\"1\" max=\"20\" step=\"1\" ${fld(prefix + '.cols', dis)} value=\"${l.cols}\"></label>\n    <label>Rows<input type=\"number\" min=\"1\" max=\"20\" step=\"1\" ${fld(prefix + '.rows', dis)} value=\"${l.rows}\"></label></div>`;\n}\nfunction warnList(ws) {\n  return ws.length ? `<ul class=\"warnings\">${ws.map(w => `<li class=\"${w.level}\">${w.level === 'err' ? '⛔' : '⚠'} ${esc(w.text)}</li>`).join('')}</ul>` : '';\n}\n\nfunction renderSide() {\n  const side = $('#side');\n  const act = document.activeElement, aid = act?.id; let selRange = null;\n  try { if (act && act.selectionStart != null) selRange = [act.selectionStart, act.selectionEnd]; } catch (e) { /* ignore */ }\n  const scroll = side.scrollTop;\n\n  const st = selStep(), g = geom(st), idx = stepIdx(st);\n  const totalPages = plan.steps.reduce((n, s) => { const l = effLayout(s); return n + Math.max(1, l.cols | 0) * Math.max(1, l.rows | 0); }, 0);\n  const sw = stepWarnings(st);\n\n  const banners = [];\n  if (location.protocol === 'file:') banners.push('This page is opened as <code>file://</code>: OpenStreetMap tiles will be blocked (no Referer). Serve it over http(s), e.g. <code>python3 -m http.server</code>.');\n  if (!storageOk.ls) banners.push('Browser storage is unavailable: the plan will not be autosaved. Export it before closing.');\n  if (!storageOk.idb && plan.annotations.length) banners.push('IndexedDB is unavailable: images will not survive a reload. Export the archive before closing.');\n\n  const stepsHtml = plan.steps.map((s, i) => {\n    const l = effLayout(s), p = effPage(s), ws = stepWarnings(s);\n    const nErr = ws.filter(w => w.level === 'err').length, nW = ws.length - nErr;\n    return `<li class=\"step-row ${s.id === st.id ? 'sel' : ''}\" data-act=\"step-select\" data-id=\"${s.id}\">\n      <span class=\"sn\">${s.id}</span>\n      <span class=\"sd\"><b>${fmtScale(s.scale)}</b> <span class=\"muted small\">1 cm = ${fmtDist(s.scale / 100)}</span>\n        <small>${l.cols}×${l.rows} · ${esc(pageLabel(p))}${s.page || s.layout ? ' (override)' : ''} · ${esc(s.crs)}</small></span>\n      ${nErr ? `<span class=\"badge err\" title=\"${esc(ws.map(w => w.text).join('\\n'))}\">⛔ ${nErr}</span>` : ''}\n      ${nW ? `<span class=\"badge warn\" title=\"${esc(ws.map(w => w.text).join('\\n'))}\">⚠ ${nW}</span>` : ''}\n      <span class=\"sbtns\">\n        <button data-act=\"step-up\" data-id=\"${s.id}\" title=\"Move up\" ${i === 0 ? 'disabled' : ''}>▲</button>\n        <button data-act=\"step-down\" data-id=\"${s.id}\" title=\"Move down\" ${i === plan.steps.length - 1 ? 'disabled' : ''}>▼</button>\n        <button data-act=\"step-del\" data-id=\"${s.id}\" title=\"Delete step\" ${plan.steps.length === 1 ? 'disabled' : ''}>✕</button>\n      </span></li>`;\n  }).join('');\n\n  const crsLookup = sw.some(w => w.unknownCrs) ? `\n    <div class=\"row\" style=\"margin-top:4px\"><button data-act=\"crs-lookup\">Look up ${esc(st.crs)} on epsg.io</button></div>\n    <label>…or paste a proj4 definition<input type=\"text\" ${fld('crs.def')} placeholder=\"+proj=… +units=m\"></label>` : '';\n\n  const info = g.ok ? `<table class=\"info\">\n      <tr><td>Scale</td><td><b>${fmtScale(st.scale)}</b> · 1 cm = ${fmtDist(st.scale / 100)}</td></tr>\n      <tr><td>One page</td><td>${fmtNum(g.pw, 1)} × ${fmtNum(g.ph, 1)} mm printable → ${fmtDist(g.pw * g.k)} × ${fmtDist(g.ph * g.k)}</td></tr>\n      <tr><td>Layout ${g.cols}×${g.rows}</td><td>${fmtNum(g.wmm, 1)} × ${fmtNum(g.hmm, 1)} mm → <b>${fmtDist(g.wmm * g.k)} × ${fmtDist(g.hmm * g.k)}</b></td></tr>\n      <tr><td>Pages</td><td>${g.cols * g.rows} in this step · ${totalPages} in all steps</td></tr>\n      <tr><td>CRS</td><td>${esc(g.info?.name || '?')}</td></tr></table>` : '';\n\n  const ep = effPage(st), el = effLayout(st);\n  const stepHtml = `<section>\n    <h2>Step ${st.id} <span class=\"row\">\n      <button data-act=\"fit-frame\">Fit</button>\n      <button data-act=\"step-next\" data-f=\"4\" title=\"New step after this one, ×4 scale, same centre\">+ Next ×4</button>\n      <button data-act=\"step-next\" data-f=\"2.5\" title=\"New step after this one, ×2.5 scale, same centre\">+ Next ×2.5</button></span></h2>\n    <div class=\"grid2\">\n      <label>Scale 1:<input type=\"text\" inputmode=\"numeric\" list=\"scale-presets\" ${fld('step.scale')} value=\"${fmtInt(st.scale)}\"></label>\n      <label>&nbsp;<span style=\"color:#222\">1 cm = ${fmtDist(st.scale / 100)}</span></label>\n      <label>Centre latitude<input type=\"number\" step=\"any\" ${fld('step.lat')} value=\"${st.center[0]}\"></label>\n      <label>Centre longitude<input type=\"number\" step=\"any\" ${fld('step.lon')} value=\"${st.center[1]}\"></label>\n      <label>CRS<input type=\"text\" ${fld('step.crs', st.crs_auto ? 'disabled' : '')} value=\"${esc(st.crs)}\"></label>\n      <label>&nbsp;<label class=\"inline\" title=\"≤ 1:250,000 → MGA zone from the centre; ≥ 1:1,000,000 → Australian Albers\"><input type=\"checkbox\" ${fld('step.crs_auto')} ${st.crs_auto ? 'checked' : ''}> auto by scale</label></label>\n    </div>\n    ${crsLookup}\n    <div style=\"margin-top:6px\"><label class=\"inline\"><input type=\"checkbox\" ${fld('step.page_override')} ${st.page ? 'checked' : ''}> Override page settings for this step</label></div>\n    ${st.page ? pageFields('step.page', ep, false) : ''}\n    <div><label class=\"inline\"><input type=\"checkbox\" ${fld('step.layout_override')} ${st.layout ? 'checked' : ''}> Override layout for this step</label></div>\n    ${st.layout ? layoutFields('step.layout', el, false) : ''}\n    <div style=\"margin-top:6px\">${info}</div>\n    ${warnList(sw)}\n  </section>`;\n\n  const sel = getAnnot(ui.selectedAnnot);\n  const annotRows = plan.annotations.map(a => {\n    const url = imageUrl(a.id);\n    const on = Object.entries(a.steps).filter(([, v]) => v.enabled).map(([k]) => k);\n    return `<li class=\"annot-row ${a.id === ui.selectedAnnot ? 'sel' : ''}\" data-act=\"annot-select\" data-id=\"${a.id}\">\n      ${url ? `<img src=\"${url}\" alt=\"\">` : '<span class=\"noimg\"></span>'}\n      <span class=\"ad\"><b>${esc(a.title || 'Untitled')}</b>\n      <small>${a.lat == null ? '⚠ not placed' : on.length ? 'shown on step ' + on.join(', ') : 'not shown on any step'}${url ? '' : ' · ⚠ image missing'}</small></span></li>`;\n  }).join('');\n\n  let annotEditor = '';\n  if (sel) {\n    const blob = images.get(sel.id)?.blob, url = imageUrl(sel.id);\n    const rows = plan.steps.map(s => {\n      const e = sel.steps[s.id], cov = covers(s, sel);\n      if (!cov) return `<tr class=\"off\"><td>${s.id}</td><td colspan=\"4\" class=\"small\">${sel.lat == null ? 'not placed yet' : 'point outside this frame'}${e ? ' (settings kept)' : ''}</td></tr>`;\n      const on = !!e?.enabled, v = e || { size_mm: DEFAULT_THUMB_MM, offset_mm: [0, 0] }, dis = e ? '' : 'disabled';\n      const pre = `as.${s.id}`;\n      return `<tr class=\"${on ? '' : 'off'}\"><td>${s.id}${s.id === st.id ? ' ◀' : ''}</td>\n        <td><input type=\"checkbox\" ${fld(pre + '.enabled')} ${on ? 'checked' : ''} title=\"Show dot + thumbnail on step ${s.id}\"></td>\n        <td><input type=\"number\" min=\"1\" step=\"any\" ${fld(pre + '.size', dis)} value=\"${v.size_mm}\"></td>\n        <td><input type=\"number\" step=\"any\" ${fld(pre + '.offx', dis)} value=\"${v.offset_mm[0]}\"> <input type=\"number\" step=\"any\" ${fld(pre + '.offy', dis)} value=\"${v.offset_mm[1]}\"></td>\n        <td>${e && (v.offset_mm[0] || v.offset_mm[1]) ? `<button data-act=\"annot-reset-offset\" data-id=\"${s.id}\" title=\"Reset offset\">⟲</button>` : ''}</td></tr>`;\n    }).join('');\n    annotEditor = `<div style=\"margin-top:8px;border-top:1px solid var(--line);padding-top:6px\">\n      ${url ? `<img class=\"preview\" src=\"${url}\" alt=\"\">` : '<div class=\"banner\">Image missing: replace it.</div>'}\n      <div class=\"small muted\">${sel.image_width_px || '?'}×${sel.image_height_px || '?'} px${blob ? ' · ' + fmtBytes(blob.size) : ''}${sel.original_filename ? ' · from ' + esc(sel.original_filename) : ''}\n        <button data-act=\"annot-replace\" style=\"float:right\">Replace image</button></div>\n      <label>Title<input type=\"text\" maxlength=\"80\" ${fld('annot.title', 'data-live')} value=\"${esc(sel.title)}\"></label>\n      <label>Description (printed, max 150) <span class=\"counter\" id=\"desc-count\">${sel.description.length}/150</span>\n        <textarea maxlength=\"150\" ${fld('annot.description', 'data-live')}>${esc(sel.description)}</textarea></label>\n      <div class=\"grid3\" style=\"align-items:end\">\n        <label>Latitude<input type=\"number\" step=\"any\" ${fld('annot.lat')} value=\"${sel.lat ?? ''}\"></label>\n        <label>Longitude<input type=\"number\" step=\"any\" ${fld('annot.lon')} value=\"${sel.lon ?? ''}\"></label>\n        <button data-act=\"annot-place\" title=\"Click the map to set the location\">📍 Place on map</button>\n      </div>\n      <table class=\"ast\"><tr><th>Step</th><th>Show dot + thumb</th><th>Size mm</th><th>Offset x, y mm</th><th></th></tr>${rows}</table>\n      <div class=\"small muted\" style=\"margin:4px 0\">Offset: drag the thumbnail on the map (selected annotation only); x right, y up on paper.</div>\n      <button class=\"danger\" data-act=\"annot-del\">Delete annotation</button>\n    </div>`;\n  }\n\n  side.innerHTML = `\n    <h1>🗺️ Print map planner</h1>\n    ${banners.map(b => `<div class=\"banner\">${b}</div>`).join('')}\n    <section>\n      <label>Plan name<input type=\"text\" ${fld('plan.name', 'data-live')} value=\"${esc(plan.name)}\"></label>\n      <div class=\"row\" style=\"margin-top:6px\">\n        <button class=\"primary\" data-act=\"export-zip\" title=\"config.json + images/ in a zip\">Export archive</button>\n        <button data-act=\"export-json\">Export JSON only</button>\n        <button data-act=\"copy-json\">Copy JSON</button>\n      </div>\n      <div class=\"row\" style=\"margin-top:6px\">\n        <button data-act=\"import\">Import…</button>\n        <button class=\"danger\" data-act=\"new-plan\">New plan</button>\n        <span class=\"muted small\">${plan.steps.length} steps · ${totalPages} pages</span>\n      </div>\n    </section>\n    <section><h2>Steps</h2><ul class=\"steps\">${stepsHtml}</ul></section>\n    ${stepHtml}\n    <section><h2>Image annotations <button data-act=\"annot-add\">+ Add image</button></h2>\n      ${plan.annotations.length ? `<ul class=\"annots\">${annotRows}</ul>` : '<div class=\"muted small\">None yet. Add an image (or drop one on the map), then click the map to place its point.</div>'}\n      ${annotEditor}\n    </section>\n    <section><details id=\"d-defaults\" ${ui.open.defaults ? 'open' : ''}><summary>Defaults (all steps)</summary>\n      <div style=\"margin-top:6px\">${pageFields('def.page', plan.defaults.page, false)}${layoutFields('def.layout', plan.defaults.layout, false)}\n      <label style=\"margin-top:6px\">Thumbnail max long side (px, applied at upload)<input type=\"number\" min=\"50\" max=\"4000\" step=\"10\" ${fld('ui.maxImagePx')} value=\"${ui.maxImagePx}\"></label></div>\n    </details></section>\n    <div class=\"muted small\">Map data &copy; OpenStreetMap contributors. Tiles are only shown, never pre-fetched or cached. Plan autosaved in this browser; images stay local until exported.</div>\n    <datalist id=\"scale-presets\">${SCALE_PRESETS.map(s => `<option value=\"${fmtInt(s)}\">`).join('')}</datalist>`;\n\n  side.scrollTop = scroll;\n  if (aid) {\n    const el = document.getElementById(aid);\n    if (el) { el.focus(); if (selRange) try { el.setSelectionRange(...selRange); } catch (e) { /* ignore */ } }\n  }\n}\n\nlet renderRaf = 0;\nfunction render() { if (!renderRaf) renderRaf = requestAnimationFrame(() => { renderRaf = 0; renderSide(); renderMap(); renderToolbar(); }); }\nfunction commit() { invalidate(); save(); render(); }\n\n// ---------- field changes ----------\nfunction setPageField(obj, effectiveBase, k, v) {\n  if (k === 'size') {\n    if (PAGE_SIZES[v]) { obj.size = v; [obj.width_mm, obj.height_mm] = PAGE_SIZES[v]; } else obj.size = 'custom';\n    return;\n  }\n  if (k === 'orientation') { obj.orientation = v; return; }\n  const n = parseFloat(v); if (!isFinite(n) || n < 0) { toast('Enter a number ≥ 0', 'err'); return; }\n  obj[k] = n;\n  if (k === 'width_mm' || k === 'height_mm') {\n    const e = Object.assign({}, effectiveBase, obj), w = Math.min(e.width_mm, e.height_mm), h = Math.max(e.width_mm, e.height_mm);\n    obj.size = Object.keys(PAGE_SIZES).find(s => PAGE_SIZES[s][0] === w && PAGE_SIZES[s][1] === h) || 'custom';\n  }\n}\nfunction onField(f, v, live) {\n  const st = selStep(), a = getAnnot(ui.selectedAnnot);\n  if (f === 'plan.name') { plan.name = v; save(); return; }\n  if (f === 'annot.title' && a) { a.title = v; save(); if (!live) render(); return; }\n  if (f === 'annot.description' && a) { a.description = v.slice(0, 150); const c = $('#desc-count'); if (c) c.textContent = `${a.description.length}/150`; save(); return; }\n  if (live) return;\n  let refit = false;\n  if (f === 'step.scale') { const n = parseScale(v); if (!n) { toast('Invalid scale', 'err'); render(); return; } st.scale = n; applyAutoCrs(st); refit = true; }\n  else if (f === 'step.lat' || f === 'step.lon') {\n    const n = parseFloat(v); if (!isFinite(n)) { render(); return; }\n    if (f === 'step.lat') st.center[0] = Math.max(-85, Math.min(85, n)); else st.center[1] = wrapLon(n);\n    applyAutoCrs(st); refit = true;\n  }\n  else if (f === 'step.crs') { st.crs = v.trim().toUpperCase(); st.crs_auto = false; }\n  else if (f === 'step.crs_auto') { st.crs_auto = v; applyAutoCrs(st); }\n  else if (f === 'step.page_override') { if (v) st.page = {}; else delete st.page; }\n  else if (f === 'step.layout_override') { if (v) st.layout = {}; else delete st.layout; }\n  else if (f.startsWith('step.page.')) { st.page = st.page || {}; setPageField(st.page, plan.defaults.page, f.slice(10), v); }\n  else if (f.startsWith('def.page.')) setPageField(plan.defaults.page, {}, f.slice(9), v);\n  else if (f.startsWith('step.layout.') || f.startsWith('def.layout.')) {\n    const n = Math.round(parseFloat(v)); if (!(n >= 1 && n <= 20)) { toast('Columns/rows must be 1–20', 'err'); render(); return; }\n    if (f.startsWith('step.')) { st.layout = st.layout || {}; st.layout[f.slice(12)] = n; } else plan.defaults.layout[f.slice(11)] = n;\n  }\n  else if (f === 'ui.maxImagePx') { const n = Math.round(parseFloat(v)); if (n >= 50) ui.maxImagePx = n; }\n  else if (f === 'crs.def') {\n    const d = v.trim(); if (!d) return;\n    if (!/\\+proj=/.test(d)) { toast('That does not look like a proj4 definition', 'err'); return; }\n    try { proj4('EPSG:4326', d); } catch (e) { toast('proj4 rejected the definition: ' + e.message, 'err'); return; }\n    customDefs[st.crs.toUpperCase()] = d; lsSet(LS_CRS, customDefs);\n  }\n  else if ((f === 'annot.lat' || f === 'annot.lon') && a) {\n    const n = parseFloat(v); if (!isFinite(n)) { render(); return; }\n    if (f === 'annot.lat') a.lat = Math.max(-85, Math.min(85, n)); else a.lon = wrapLon(n);\n    if (a.lat != null && a.lon == null) a.lon = st.center[1];\n    if (a.lon != null && a.lat == null) a.lat = st.center[0];\n  }\n  else if (f.startsWith('as.') && a) {\n    const [, sid, key] = f.split('.');\n    let e = a.steps[sid];\n    if (key === 'enabled') {\n      if (!e) e = a.steps[sid] = { enabled: false, size_mm: DEFAULT_THUMB_MM, offset_mm: [0, 0] };\n      e.enabled = v;\n    } else if (e) {\n      const n = parseFloat(v); if (!isFinite(n)) { render(); return; }\n      if (key === 'size') e.size_mm = Math.max(1, n); else if (key === 'offx') e.offset_mm[0] = n; else e.offset_mm[1] = n;\n    }\n  }\n  commit();\n  if (refit) requestAnimationFrame(fitFrame);\n}\nconst side = $('#side');\nside.addEventListener('change', e => { const el = e.target.closest('[data-f]'); if (el) onField(el.dataset.f, el.type === 'checkbox' ? el.checked : el.value, false); });\nside.addEventListener('input', e => { const el = e.target.closest('[data-f]'); if (el && el.hasAttribute('data-live')) onField(el.dataset.f, el.value, true); });\nside.addEventListener('toggle', e => { if (e.target.id === 'd-defaults') { ui.open.defaults = e.target.open; saveUi(); } }, true);\ndocument.addEventListener('change', e => { if (e.target.id === 'tb-move') { ui.moveFrame = e.target.checked; saveUi(); } });\n\n// ---------- actions ----------\ndocument.addEventListener('click', async e => {\n  const el = e.target.closest('[data-act]'); if (!el) return;\n  const act = el.dataset.act, id = el.dataset.id;\n  try { await doAction(act, id, el); } catch (err) { console.error(err); toast(err.message || String(err), 'err', 6000); }\n});\nasync function doAction(act, id, el) {\n  const st = selStep();\n  switch (act) {\n    case 'step-select': if (+id !== ui.selectedStep) { ui.selectedStep = +id; commit(); requestAnimationFrame(fitFrame); } break;\n    case 'step-up': case 'step-down': {\n      const s = plan.steps.find(x => x.id === +id), i = stepIdx(s), j = act === 'step-up' ? i - 1 : i + 1;\n      if (j < 0 || j >= plan.steps.length) return;\n      [plan.steps[i], plan.steps[j]] = [plan.steps[j], plan.steps[i]];\n      renumber(plan); ui.selectedStep = st.id; commit(); break;\n    }\n    case 'step-del': {\n      const s = plan.steps.find(x => x.id === +id); if (!s || plan.steps.length === 1) return;\n      if (!confirm(`Delete step ${s.id} (${fmtScale(s.scale)})? Its annotation settings are removed too.`)) return;\n      const i = stepIdx(s);\n      plan.steps.splice(i, 1);\n      for (const a of plan.annotations) delete a.steps[s.id];\n      const keep = s === st ? plan.steps[Math.min(i, plan.steps.length - 1)] : st;\n      renumber(plan); ui.selectedStep = keep.id; commit(); break;\n    }\n    case 'step-next': {\n      const f = parseFloat(el.dataset.f), scale = Math.round(st.scale * f);\n      const ns = { id: 0, scale, center: [...st.center], crs: '', crs_auto: true }; applyAutoCrs(ns);\n      plan.steps.splice(stepIdx(st) + 1, 0, ns);\n      renumber(plan); ui.selectedStep = ns.id; commit(); requestAnimationFrame(fitFrame); break;\n    }\n    case 'fit-frame': fitFrame(); break;\n    case 'fit-all': fitAll(); break;\n    case 'crs-lookup': {\n      const m = st.crs.match(/^EPSG:(\\d+)$/i); if (!m) { toast('Only EPSG:<number> codes can be looked up', 'err'); return; }\n      const r = await fetch(`https://epsg.io/${m[1]}.proj4`); const t = (await r.text()).trim();\n      if (!r.ok || !/^\\+proj=/.test(t)) throw new Error(`epsg.io has no proj4 definition for ${st.crs}`);\n      customDefs[st.crs.toUpperCase()] = t; lsSet(LS_CRS, customDefs); toast(`Loaded ${st.crs}`); commit(); break;\n    }\n    case 'annot-add': pickImage(null); break;\n    case 'annot-select': ui.selectedAnnot = id === ui.selectedAnnot ? null : id; commit(); break;\n    case 'annot-place': if (ui.selectedAnnot) enterPlaceMode(ui.selectedAnnot, false); break;\n    case 'annot-replace': if (ui.selectedAnnot) pickImage(ui.selectedAnnot); break;\n    case 'annot-reset-offset': { const a = getAnnot(ui.selectedAnnot); if (a?.steps[id]) { a.steps[id].offset_mm = [0, 0]; commit(); } break; }\n    case 'annot-del': {\n      const a = getAnnot(ui.selectedAnnot); if (!a) return;\n      if (confirm(`Delete annotation “${a.title || 'Untitled'}” and its image?`)) deleteAnnotation(a.id);\n      break;\n    }\n    case 'export-zip': await exportZip(); break;\n    case 'export-json': download(new Blob([JSON.stringify(exportConfig(), null, 2)], { type: 'application/json' }), `plan-${slug(plan.name)}.json`); break;\n    case 'copy-json':\n      try { await navigator.clipboard.writeText(JSON.stringify(exportConfig(), null, 2)); toast('JSON copied to the clipboard'); }\n      catch (err) { toast('Clipboard unavailable: use Export JSON', 'err'); }\n      break;\n    case 'import': $('#fileImport').click(); break;\n    case 'new-plan': {\n      if (!confirm('Start a new plan? This clears the saved plan and all images from this browser (export first if needed).')) return;\n      lsDel(LS_PLAN); await idbClear(); for (const k of [...images.keys()]) dropImage(k);\n      plan = defaultPlan(); ui.selectedStep = 1; ui.selectedAnnot = null;\n      commit(); requestAnimationFrame(fitFrame); break;\n    }\n  }\n}\nfunction deleteAnnotation(id, silent) {\n  plan.annotations = plan.annotations.filter(a => a.id !== id);\n  dropImage(id); idbDel('img:' + id);\n  if (ui.selectedAnnot === id) ui.selectedAnnot = null;\n  if (!silent) commit();\n}\n\n// ---------- adding / replacing images ----------\nlet pickTarget = null;\nfunction pickImage(replaceId) { pickTarget = replaceId; const i = $('#fileImage'); i.value = ''; i.click(); }\n$('#fileImage').addEventListener('change', e => {\n  const f = e.target.files[0]; if (!f) return;\n  if (pickTarget) replaceImage(pickTarget, f); else addAnnotationFromFile(f, null);\n});\nasync function addAnnotationFromFile(file, latlng) {\n  toast('Resizing image…', 'info', 1500);\n  let r;\n  try { r = await processImage(file); } catch (e) { toast(`Could not read “${file.name}”: ${e.message}`, 'err', 6000); return; }\n  const id = uuid();\n  const a = {\n    id, lat: null, lon: null, title: (file.name || 'Image').replace(/\\.[^.]+$/, ''), description: '',\n    image: `images/${id}.jpg`, original_filename: file.name || '', image_width_px: r.width, image_height_px: r.height, steps: {},\n  };\n  await storeImage(id, r.blob);\n  plan.annotations.push(a); ui.selectedAnnot = id;\n  toast(`Image resized to ${r.width}×${r.height} px, ${fmtBytes(r.blob.size)}`);\n  if (latlng) placeAnnotation(a, latlng, true);\n  else enterPlaceMode(id, true);\n}\nasync function replaceImage(id, file) {\n  const a = getAnnot(id); if (!a) return;\n  let r;\n  try { r = await processImage(file); } catch (e) { toast(`Could not read “${file.name}”: ${e.message}`, 'err', 6000); return; }\n  await storeImage(id, r.blob);\n  Object.assign(a, { original_filename: file.name || '', image_width_px: r.width, image_height_px: r.height, image: `images/${id}.jpg` });\n  commit();\n}\n\n// ---------- export / import ----------\nfunction exportConfig() {\n  const c = JSON.parse(JSON.stringify(plan));\n  c.steps.forEach(s => {\n    if (s.page && !Object.keys(s.page).length) delete s.page;\n    if (s.layout && !Object.keys(s.layout).length) delete s.layout;\n  });\n  c.annotations = c.annotations.filter(a => a.lat != null && a.lon != null);\n  return c;\n}\nasync function exportZip() {\n  const c = exportConfig(), files = { 'config.json': fflate.strToU8(JSON.stringify(c, null, 2)) };\n  const missing = [];\n  for (const a of c.annotations) {\n    const r = images.get(a.id);\n    if (r) files[a.image] = [new Uint8Array(await r.blob.arrayBuffer()), { level: 0 }]; // JPEGs stored, not recompressed\n    else missing.push(a.title || a.id);\n  }\n  const zip = fflate.zipSync(files, { level: 6 });\n  download(new Blob([zip], { type: 'application/zip' }), `plan-${slug(plan.name)}.zip`);\n  const unplaced = plan.annotations.length - c.annotations.length;\n  if (missing.length) toast(`Exported, but missing images for: ${missing.join(', ')}`, 'err', 6000);\n  else if (unplaced) toast(`Exported (${unplaced} unplaced annotation(s) skipped)`);\n  else toast('Archive exported');\n}\nasync function importFile(file) {\n  if (!confirm(`Replace the current plan with “${file.name}”? The current plan and its images will be removed from this browser.`)) return;\n  let cfg; const imgs = {};\n  if (/\\.zip$/i.test(file.name) || /zip/.test(file.type)) {\n    const files = fflate.unzipSync(new Uint8Array(await file.arrayBuffer()));\n    const names = Object.keys(files);\n    const cfgName = names.find(n => n === 'config.json') || names.find(n => /(^|\\/)config\\.json$/.test(n)) || names.find(n => /\\.json$/i.test(n) && !n.startsWith('__MACOSX'));\n    if (!cfgName) throw new Error('no config.json in the archive');\n    const base = cfgName.slice(0, cfgName.lastIndexOf('/') + 1);\n    cfg = JSON.parse(fflate.strFromU8(files[cfgName]));\n    for (const a of cfg.annotations || []) {\n      const data = a.image && (files[base + a.image] || files[a.image]);\n      if (data) imgs[a.id] = new Blob([data], { type: 'image/jpeg' });\n    }\n  } else {\n    cfg = JSON.parse(await file.text());\n  }\n  cfg = normalisePlan(cfg);\n  for (const k of [...images.keys()]) dropImage(k);\n  await idbClear();\n  for (const a of cfg.annotations) {\n    const b = imgs[a.id]; if (!b) continue;\n    if (!a.image_width_px || !a.image_height_px) {\n      try { const bm = await createImageBitmap(b); a.image_width_px = bm.width; a.image_height_px = bm.height; bm.close?.(); } catch (e) { /* keep unknown */ }\n    }\n    await storeImage(a.id, b);\n  }\n  plan = cfg; ui.selectedStep = plan.steps[0].id; ui.selectedAnnot = null;\n  const missing = plan.annotations.filter(a => !images.has(a.id)).length;\n  commit(); requestAnimationFrame(fitFrame);\n  toast(`Imported “${plan.name}”: ${plan.steps.length} steps, ${plan.annotations.length} annotations` + (missing ? ` (${missing} without image)` : ''));\n}\n$('#fileImport').addEventListener('change', async e => {\n  const f = e.target.files[0]; e.target.value = ''; if (!f) return;\n  try { await importFile(f); } catch (err) { toast('Import failed: ' + err.message, 'err', 6000); }\n});\n\n// ---------- drag & drop (plan files anywhere; images anywhere or onto the map) ----------\nlet dragDepth = 0;\nconst hasFiles = e => [...(e.dataTransfer?.types || [])].includes('Files');\ndocument.addEventListener('dragenter', e => { if (!hasFiles(e)) return; e.preventDefault(); dragDepth++; document.body.classList.add('dragover'); });\ndocument.addEventListener('dragleave', e => { if (!hasFiles(e)) return; if (--dragDepth <= 0) { dragDepth = 0; document.body.classList.remove('dragover'); } });\ndocument.addEventListener('dragover', e => { if (hasFiles(e)) e.preventDefault(); });\ndocument.addEventListener('drop', async e => {\n  if (!hasFiles(e)) return;\n  e.preventDefault(); dragDepth = 0; document.body.classList.remove('dragover');\n  const files = [...e.dataTransfer.files]; if (!files.length) return;\n  const f = files[0];\n  if (files.length > 1) toast('Only the first dropped file is used');\n  try {\n    if (/\\.(zip|json)$/i.test(f.name) || /zip|json/.test(f.type)) await importFile(f);\n    else if (/^image\\//.test(f.type) || /\\.(heic|heif|jpe?g|png|webp|gif)$/i.test(f.name)) {\n      const onMap = e.target.closest && e.target.closest('#map');\n      await addAnnotationFromFile(f, onMap ? map.mouseEventToLatLng(e) : null);\n    } else toast(`Unsupported file: ${f.name}`, 'err');\n  } catch (err) { toast(err.message, 'err', 6000); }\n});\n\n// ---------- start ----------\n(async function init() {\n  if (ui.view?.c) map.setView(ui.view.c, ui.view.z); else map.setView(selStep().center, 12);\n  renderSide(); renderMap(); renderToolbar();\n  if (!ui.view) fitFrame();\n  // restore images from IndexedDB\n  let n = 0;\n  for (const a of plan.annotations) {\n    const b = await idbGet('img:' + a.id);\n    if (b instanceof Blob) { images.set(a.id, { blob: b }); n++; }\n  }\n  if (n) render();\n  if (location.protocol === 'file:') toast('Serve this page over http(s): OSM tiles are blocked on file://', 'err', 8000);\n})();\n</script>\n</body>\n</html>\n"}

[TOOL RESULT]
File created successfully at: /Users/gabriel.damour/IdeaProjects/tools/print-map-planner/index.html (file state is current in your context — no need to Read it back)


[ASSISTANT]
Syntax-checking the inline script, then checking the geometry maths against the scale table in the notes.

[TOOL CALL: Bash]
{"command":"S=/private/tmp/claude-501/s/482049150630/scratchpad && mkdir -p $S && python3 - <<'EOF'\nimport re\nh=open('index.html').read()\njs=re.findall(r'<script>\\n(.*?)</script>',h,re.S)[-1]\nopen('/private/tmp/claude-501/s/482049150630/scratchpad/app.js','w').write(js)\nEOF\nnode --check $S/app.js && echo SYNTAX_OK; ls $S","description":"Extract the inline script and syntax-check it with node"}

[TOOL RESULT]
SYNTAX_OK
app.js


[TOOL CALL: Bash]
{"command":"ls \"/Applications/Google Chrome.app/Contents/MacOS/\" 2>/dev/null; which npx playwright 2>/dev/null; ls ~/Library/Caches/ms-playwright 2>/dev/null","description":"Check for a headless browser to test the page"}

[TOOL RESULT]
Google Chrome
/opt/homebrew/bin/npx
playwright not found
chromium_headless_shell-1223
chromium-1223
ffmpeg-1011

[TOOL CALL: Bash]
{"command":"S=/private/tmp/claude-501/s/482049150630/scratchpad; cd $S && (npm ls playwright >/dev/null 2>&1 || npm i --silent playwright@1 >/dev/null 2>&1); node -e \"require('playwright');console.log('ok')\"","description":"Install Playwright in the scratchpad for a headless test","timeout":180000}

[TOOL RESULT]
ok
Shell cwd was reset to /Users/gabriel.damour/IdeaProjects/tools/print-map-planner


[TOOL CALL: Bash]
{"command":"S=/private/tmp/claude-501/s/482049150630/scratchpad; cat > $S/test.js <<'EOF'\nconst { chromium } = require('playwright');\n(async () => {\n  const b = await chromium.launch();\n  const p = await b.newPage({ viewport: { width: 1400, height: 900 } });\n  const errs = [];\n  p.on('pageerror', e => errs.push('PAGEERROR ' + e.message));\n  p.on('console', m => { if (m.type() === 'error') errs.push('CONSOLE ' + m.text()); });\n  await p.goto('http://localhost:8765/index.html');\n  await p.waitForTimeout(2500);\n  const r = await p.evaluate(() => plan.steps.map(s => { const g = geom(s); return [s.id, s.scale, s.crs, g.ok, fmtDist(g.pw*g.k)+' x '+fmtDist(g.ph*g.k), fmtDist(g.wmm*g.k)+' x '+fmtDist(g.hmm*g.k), stepWarnings(s).map(w=>w.text)]; }));\n  console.log(JSON.stringify(r, null, 1));\n  await p.screenshot({ path: process.argv[2] + '/s1.png' });\n  // frame drag\n  const before = await p.evaluate(() => [...selStep().center]);\n  await p.mouse.move(900, 450); await p.mouse.down(); await p.mouse.move(950, 480, { steps: 5 }); await p.mouse.up();\n  const after = await p.evaluate(() => [...selStep().center]);\n  console.log('drag', before, after);\n  // annotation via synthetic image dropped at the centre\n  await p.evaluate(async () => {\n    const c = document.createElement('canvas'); c.width = 3000; c.height = 2000; const x = c.getContext('2d');\n    x.fillStyle = 'orange'; x.fillRect(0, 0, 3000, 2000); x.fillStyle = 'blue'; x.fillRect(500, 500, 1000, 1000);\n    const blob = await new Promise(r => c.toBlob(r, 'image/png'));\n    const f = new File([blob], 'IMG_1.png', { type: 'image/png' });\n    const st = selStep(); await addAnnotationFromFile(f, L.latLng(st.center[0], st.center[1]));\n  });\n  await p.waitForTimeout(500);\n  const a = await p.evaluate(() => { const c = exportConfig(); return [c.annotations, annotWarnings(selStep())]; });\n  console.log(JSON.stringify(a));\n  // thumbnail drag\n  await p.mouse.move(950, 480); await p.mouse.down(); await p.mouse.move(1050, 380, { steps: 5 }); await p.mouse.up();\n  console.log('offset', await p.evaluate(() => JSON.stringify(plan.annotations[0].steps)));\n  await p.screenshot({ path: process.argv[2] + '/s2.png' });\n  // step 8 view\n  await p.evaluate(() => { ui.selectedStep = 8; commit(); }); await p.waitForTimeout(300);\n  await p.evaluate(() => fitFrame()); await p.waitForTimeout(1500);\n  await p.screenshot({ path: process.argv[2] + '/s3.png' });\n  // export zip roundtrip\n  const zipOk = await p.evaluate(async () => { const c = exportConfig(); return Object.keys(fflate.unzipSync(fflate.zipSync({'config.json': fflate.strToU8(JSON.stringify(c))}))); });\n  console.log('zip', zipOk);\n  // reload persistence\n  await p.reload(); await p.waitForTimeout(2000);\n  console.log('after reload', await p.evaluate(() => [plan.annotations.length, images.size, plan.steps.length]));\n  console.log('ERRORS', errs);\n  await b.close();\n})();\nEOF\ncd /Users/gabriel.damour/IdeaProjects/tools/print-map-planner && (python3 -m http.server 8765 >/dev/null 2>&1 &) ; sleep 1; cd $S && node test.js $S; pkill -f \"http.server 8765\"","description":"Run a headless browser test of the planner page","timeout":120000}

[TOOL RESULT]
node:internal/process/promises:324
    triggerUncaughtException(err, true /* fromPromise */);
    ^

browserType.launch: Executable doesn't exist at /Users/gabriel.damour/Library/Caches/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-mac-arm64/chrome-headless-shell
╔════════════════════════════════════════════════════════════╗
║ Looks like Playwright was just installed or updated.       ║
║ Please run the following command to download new browsers: ║
║                                                            ║
║     npx playwright install                                 ║
║                                                            ║
║ <3 Playwright Team                                         ║
╚════════════════════════════════════════════════════════════╝
    at /private/tmp/claude-501/s/482049150630/scratchpad/test.js:3:28
    at Object.<anonymous> (/private/tmp/claude-501/s/482049150630/scratchpad/test.js:45:3) {
  log: [],
  name: 'Error'
}

Node.js v26.13.0
Shell cwd was reset to /Users/gabriel.damour/IdeaProjects/tools/print-map-planner

[ASSISTANT]
Using the installed Chrome instead of downloading another browser:

[TOOL CALL: Bash]
{"command":"S=/private/tmp/claude-501/s/482049150630/scratchpad; sed -i '' \"s|chromium.launch()|chromium.launch({ channel: 'chrome' })|\" $S/test.js; cd /Users/gabriel.damour/IdeaProjects/tools/print-map-planner && (python3 -m http.server 8765 >/dev/null 2>&1 &) ; sleep 1; cd $S && node test.js $S; pkill -f \"http.server 8765\"","description":"Run the headless test with the installed Chrome","timeout":120000}

[TOOL RESULT]
[
 [
  1,
  2500,
  "EPSG:7856",
  true,
  "693 m x 1 km",
  "1.385 km x 2 km",
  []
 ],
 [
  2,
  10000,
  "EPSG:7856",
  true,
  "2.77 km x 4 km",
  "5.54 km x 8 km",
  []
 ],
 [
  3,
  25000,
  "EPSG:7856",
  true,
  "6.925 km x 10 km",
  "13.85 km x 20 km",
  []
 ],
 [
  4,
  100000,
  "EPSG:7856",
  true,
  "27.7 km x 40 km",
  "55.4 km x 80 km",
  []
 ],
 [
  5,
  250000,
  "EPSG:7856",
  true,
  "69.25 km x 100 km",
  "138.5 km x 200 km",
  []
 ],
 [
  6,
  1000000,
  "EPSG:3577",
  true,
  "277 km x 400 km",
  "554 km x 800 km",
  []
 ],
 [
  7,
  2500000,
  "EPSG:3577",
  true,
  "692.5 km x 1,000 km",
  "1,385 km x 2,000 km",
  []
 ],
 [
  8,
  10000000,
  "EPSG:3577",
  true,
  "2,770 km x 4,000 km",
  "5,540 km x 8,000 km",
  [
   "Frame extends outside the valid area of EPSG:3577 (lon 93.41…173.77, lat -60.55…-8.47)."
  ]
 ]
]
drag [ -33.87, 151.21 ] [ -33.878551, 151.227166 ]
[[{"id":"150cbc48-594a-444d-beac-c60526fe8dfe","lat":-33.878551,"lon":151.227166,"title":"IMG_1","description":"","image":"images/150cbc48-594a-444d-beac-c60526fe8dfe.jpg","original_filename":"IMG_1.png","image_width_px":500,"image_height_px":333,"steps":{"1":{"enabled":true,"size_mm":40,"offset_mm":[0,0]}}}],[{"level":"warn","text":"“IMG_1”: thumbnail crosses a page join (it would be cut across two sheets).","annot":"150cbc48-594a-444d-beac-c60526fe8dfe"}]]
offset {"1":{"enabled":true,"size_mm":40,"offset_mm":[1249,1286.5]}}
zip [ 'config.json' ]
after reload [ 1, 1, 8 ]
ERRORS [
  'CONSOLE Failed to load resource: the server responded with a status of 404 (File not found)'
]
Shell cwd was reset to /Users/gabriel.damour/IdeaProjects/tools/print-map-planner


[ASSISTANT]
Ground sizes match the table in `notes.md` exactly, and frame drag, autosave and reload all work. One bug: the dragged thumbnail offset came out about 20× too large. Checking the screenshot:

[TOOL CALL: Read]
{"file_path":"/private/tmp/claude-501/s/482049150630/scratchpad/s2.png"}

[TOOL RESULT]



[THINKING]
The drag math checks out; the real bug is that the initial fit-to-frame never ran, because setView fires moveend synchronously and saves ui.view before the check. I'm fixing that now.



[TOOL CALL: Edit]
{"replace_all":false,"file_path":"/Users/gabriel.damour/IdeaProjects/tools/print-map-planner/index.html","old_string":"  if (ui.view?.c) map.setView(ui.view.c, ui.view.z); else map.setView(selStep().center, 12);\n  renderSide(); renderMap(); renderToolbar();\n  if (!ui.view) fitFrame();","new_string":"  const hadView = !!ui.view?.c; // read first: setView fires moveend, which stores ui.view\n  if (hadView) map.setView(ui.view.c, ui.view.z); else map.setView(selStep().center, 12);\n  renderSide(); renderMap(); renderToolbar();\n  if (!hadView) fitFrame();"}

[TOOL CALL: Bash]
{"command":"S=/private/tmp/claude-501/s/482049150630/scratchpad; cd /Users/gabriel.damour/IdeaProjects/tools/print-map-planner && (python3 -m http.server 8765 >/dev/null 2>&1 &) ; sleep 1; cd $S && node test.js $S 2>&1 | grep -E \"^(drag|offset|zip|after|ERRORS)|annot\" | cut -c1-300; pkill -f \"http.server 8765\"","description":"Re-run the headless test after the fix","timeout":120000}

[TOOL RESULT]
The file /Users/gabriel.damour/IdeaProjects/tools/print-map-planner/index.html has been updated successfully. (file state is current in your context — no need to Read it back)

[TOOL RESULT]
drag [ -33.87, 151.21 ] [ -33.870756, 151.211517 ]
[[{"id":"ca6e9443-a5a7-4f7b-ac36-ebc36405c5dc","lat":-33.870756,"lon":151.211517,"title":"IMG_1","description":"","image":"images/ca6e9443-a5a7-4f7b-ac36-ebc36405c5dc.jpg","original_filename":"IMG_1.png","image_width_px":500,"image_height_px":333,"steps":{"1":{"enabled":true,"size_mm":40,"offset_mm"
offset {"1":{"enabled":true,"size_mm":40,"offset_mm":[110.5,113.5]}}
zip [ 'config.json' ]
after reload [ 1, 1, 8 ]
ERRORS [
Shell cwd was reset to /Users/gabriel.damour/IdeaProjects/tools/print-map-planner

[TOOL CALL: Read]
{"file_path":"/private/tmp/claude-501/s/482049150630/scratchpad/s2.png"}

[TOOL RESULT]


[TOOL CALL: Read]
{"file_path":"/private/tmp/claude-501/s/482049150630/scratchpad/s3.png"}

[TOOL RESULT]



[ASSISTANT]
I followed `PROMPT.md` and built Part 1 of `notes.md`, the Planner. It's a single new file, `print-map-planner/index.html`, with inline JS/CSS and libraries from a CDN (Leaflet, proj4js, fflate, idb-keyval). The root `index.html` already links to it. Nothing is committed.

**How I checked it:** I ran it in headless Chrome:
- **Sizes:** the ground sizes for all 8 steps match the scale table in `notes.md` exactly (e.g. 1:25,000 gives 6.925 × 10 km per page and 13.85 × 20 km for the 2×2 layout).
- **Map:** dragging a frame re-centres it. At 1:10,000,000 the Australian Albers frame comes out curved and skewed, as the notes expect.
- **Images:** a 3000×2000 test image was shrunk to 500×333 px (4 KB). Its thumbnail can be dragged to set its offset, with a leader line, and the "crosses a page join" warning fired.
- **Persistence:** the plan and images survived a page reload.

I fixed one bug the test found: on first load the map didn't zoom to the selected frame. No other errors came up apart from the missing favicon.

**What it does:**
- **New plan:** starts with your chosen approach: 8 steps from 1:2,500 to 1:10,000,000 on a 2×2 A3 portrait layout, centred on Sydney. The last step is centred on Australia.
- **Steps:** add, remove and reorder steps, and create the next one at ×4 or ×2.5. Page and layout settings can be overridden per step.
- **CRS:** chosen automatically from the scale. Up to 1:250,000 it uses the GDA2020 MGA zone for the centre; from 1:1,000,000 it uses Australian Albers (`EPSG:3577`). You can untick "auto" and type another code. For an unknown code you can look it up on epsg.io or paste a proj4 definition.
- **Warnings:** a frame that doesn't contain the previous step's frame, an unknown CRS, or a frame outside the CRS's valid area. Thumbnail warnings cover page joins, the margin, and overlaps between thumbnails.
- **Interaction:**
  - The "Move frame" toggle is on by default.
  - Placing a point is a one-shot mode; Esc cancels any mode.
  - Only the selected annotation's thumbnail can be dragged.
  - Dropping an image on the map places it at the drop point.
- **Images:** shrunk in the browser to 500 px on the long side (adjustable in Defaults) and saved as JPEG at quality 0.85, on a white background. HEIC photos are converted by a library that only loads when needed. Each step has its own "show dot + thumbnail" checkbox, size and offset.
- **Saving and files:** the plan autosaves to localStorage and images to IndexedDB. It can export the archive, export or copy the JSON, and import a zip or JSON by file picker or drag-and-drop.

**Choices that go beyond the spec:**
- Each step also stores `crs_auto`, and each annotation stores `image_width_px` and `image_height_px`. The renderer can ignore these.
- Step ids are renumbered when steps are reordered, so they always match their position. Annotation settings follow their steps.
- Annotations that were never placed on the map are left out of exports.

To try it, run `python3 -m http.server` in the repo folder and open `/print-map-planner/`. OpenStreetMap blocks map tiles for pages opened as `file://`.

