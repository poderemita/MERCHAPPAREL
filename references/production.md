# From brief to handoff

## Shortlist
Collect only plausible items. Use one compact project record per shortlisted SKU. For each volatile fact keep value, unit, official URL or evidence path, date, confidence and missing/conflicting status. Product page, guide, regional editor and physical sample answer different questions. Prefer the exact current variant's production guide over platform defaults. Resolve conflicts before declaring readiness.

- Identity and use — supplier, product name/ID, market, role, climate/activity, fit, color, size, availability, price/currency and fulfillment if relevant.
- Construction — fiber percentages per color, weight/unit, knit, opacity, stretch, cut, seams, collar, fasteners, care, certifications if documented. Separate measurable quality evidence from marketing and judgments requiring wash/wear tests.
- Sizing — chart revision, garment vs body, flat vs circumference, measurement points, tolerance, customer measurements and ease. Never convert letter sizes across markets by label alone.
- Gallery — link only useful views (front, back, side, texture and fit). Record view, color/variant, rights and observed detail. Preserve missing views as unknown. Fetch only needed references with permitted access.
- Compatibility — one row per SKU × variant × method × location. Use SUPPORTED, CONDITIONALLY_SUPPORTED, UNSUPPORTED or UNKNOWN with evidence and explicit conditions. A general method list never establishes compatibility.

## Build
Translate brand and wearer needs into motif, palette, typography, hierarchy, placement and scale. Check the silhouette at distance and details at actual size. Use editable type and supplied authorized marks wherever exactness matters. Keep guides separate and hide template layers on export. Save one master and name outputs by SKU-variant-method-zone-revision.

For each row record template URL, revision, required panel IDs, physical size, canvas pixels, required vs recommended resolution, accepted formats, byte cap and stage, color profile, substrate, alpha/background, bleed, safe area, orientation and seam notes. Check the entire required set against exported files. Document intentionally shared files. Recheck changed variants, templates and placements.

- AOP describes coverage. Confirm actual process and substrate. Map every piece including sleeves, neck and trim where required. Extend through bleed, inspect pattern repeat, grain direction, mirroring, joins and grading at size extremes. Keep text away from seams. Never promise perfect alignment.
- DTG — check fabric/color eligibility, white underbase, negative space, partial alpha and small text on the actual garment color.
- DTF/DTFx — check transfer boundaries, isolated dots, line minimums, opacity and feel of large solid areas.
- Embroidery — use documented thread palette, stitch area, minimum strokes and lettering, backing and digitization proof. Review stitch-out.
- Screen print — check separations, spot colors, underbase, registration and minimum order. For other techniques derive limits from the specific guide.

## Inspect
Run python scripts/check.py art FILE --inches W H --dpi MIN --formats PNG JPEG --px X Y --background transparent with Pillow. Replace examples with documented constraints. Omit unknown options. Use opaque for full coverage, --max-bytes only for known local file caps. Apply to each raster panel at its actual placed dimensions. Required pixels per axis = ceil(inches × required DPI). Changing metadata or upscaling cannot restore detail. Inspect profile name, colors, JPG artifacts, edges and partial alpha at 100% on light and dark grounds. Confirm safe zones and scale in designer preview. For vector or stitch files inspect with native tools.

Classify concept when evidence is incomplete, upload candidate after file and template checks, designer verified only with actual placement evidence. Identify upload file, pending checks and sample variant. Check a physical sample for color, dimensions, seam drift, hand, wash and durability when material to approval. Never infer these from renders.
