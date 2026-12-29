---
name: surface-detail-review
description: Decide whether a visible detail on a 3D product needs geometry or a material change. Use for a comparison at a specified viewing distance. Skip full asset creation and animation reviews.
---

# Surface detail review

Start with a specific feature, its viewing distance and the expected output size. Record a reference view and preserve the original asset.

1. Identify what has to change. A printed label affects color. A brushed finish affects reflections. A raised switch can change the outer contour, hide a feature behind it or cast a visible shadow.
2. Test the cheapest plausible representation on a copy. Keep the lens, lighting, framing, exposure and output resolution fixed across variants.
3. Compare the front and an oblique view at delivery size. Check the outline against a plain background. If the difference is visible only in a close-up, find out whether that close-up is part of the deliverable.
4. If a material cannot reproduce required occlusion or silhouette, propose geometry only for the affected feature. Check for clipping and overlapping faces. Confirm that disabling the change restores the baseline.
5. Report one decision per feature with the view that justified it. Identify any missing view and distinguish a proposal from an observed result. Do not claim a performance gain without a measurement.

## Example

A desk radio needs a printed scale and a tuning dial. Use the scale as a texture. Check whether the dial hides part of the scale when viewed from the side. If only a front view exists, mark the side view as unverified. A still image cannot establish that the dial turns correctly.
