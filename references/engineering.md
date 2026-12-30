# Print review

Classify every supplier, SKU, size, color, method and placement combination as SUPPORTED, CONDITIONALLY_SUPPORTED (record the condition), UNSUPPORTED or UNKNOWN. Require product-specific evidence. Load only the applicable file in methods/ by slug.

- [aop](methods/aop.md)
- [dtg](methods/dtg.md)
- [dtf](methods/dtf.md)
- [dtfx](methods/dtfx.md)
- [sublimation](methods/sublimation.md)
- [screen-printing](methods/screen-printing.md)
- [embroidery](methods/embroidery.md)
- [puff-embroidery](methods/puff-embroidery.md)
- [heat-transfer](methods/heat-transfer.md)
- [woven-labels](methods/woven-labels.md)
- [patches](methods/patches.md)
- [laser-engraving](methods/laser-engraving.md)

For an unlisted technique, derive requirements from current supplier evidence. Load both AOP and the actual printing process when applicable.

## Color and alpha

Record original mode and profile, substrate, supplier target, rendering intent where relevant and proof status. Inspect untagged files before assigning any profile. Preserve masters. Convert a copy with color management only when supported. Compare gamut clipping, blacks, spot swatches and white ink behavior. Never assume CMYK is required or that RGB mode proves sRGB.

Use check.py art with --mode RGBA and --profile "sRGB built-in" only as examples. Compare exact embedded description with an approved profile name. A name match alone cannot authenticate a profile. Check actual ICC data when exact identity matters. Review the transparent region connected to the exterior, partial pixels, isolated holes and light/dark halos at 100% over both garment colors. For intentionally edge-touching art, investigate an edge failure against the mask and record an exception. Never certify a silhouette using pixel counts alone.

## Handoff

Copy [the panel template](../templates/panels.json) into the project. Transcribe required IDs and constraints independently from the official template, then populate exports with relative file paths and SHA-256 hashes from the actual files. Use inches and pixels in width-height order. Document explicit nonapplicability. For intentional repeat assets put shared_with (earlier ID in export order) and reason on the repeated specification. Run python scripts/check.py panels MAP.

Exit 1 means a failed mechanical check, 2 means invalid inputs or missing dependency, 3 means unresolved review. Exit 0 applies only to the operation performed. Never promote an exit code to supplier approval. Missing required evidence keeps a concept. Resolve all applicable unknowns and failures with dated evidence before marking an upload candidate. Inspect guide overlays, bleed, orientation, seams and placement in the designer to record designer verification. Record sample approval only with matching physical evidence. Tie reviews to the returned fingerprint. Any change invalidates prior approvals. Recheck affected exports and supersede old reviews without overwriting them.
