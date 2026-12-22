# Design figures around a question

Carry the [claim ID](research-workflow.md) into the figure. Specify the comparison and a possible refutation. Use a table for precise lookup, or a clearly identified schematic when observations are missing.

1. Check the dictionary, sampling unit, groups, units, missing codes, detection limits and repeated measures. Investigate [profile flags](../docs/tools.en.md) against original records before cleaning.
2. Define denominator, aggregation, pairing, uncertainty and provenance. Estimate uncertainty at the independent unit level and log exclusions.
3. Match encoding to the question. Keep shared scales, order and color semantics consistent.

|Question|Candidates|Check|
|---|---|---|
|Group contrasts|Dot interval, forest, grouped bars|Reference and interval type, zero baseline for bars|
|Individual change|Paired lines, difference dots, slopes|Match identities and report incomplete pairs|
|Distribution|Histogram, ECDF, box, violin, swarm|Common bins and bandwidth, raw points for small samples|
|Association|Scatter, hexbin, contour, residual|Density scale, residual zero, extrapolation|
|Time and composition|Line, step, ribbon, proportional stack|Gaps and denominators|
|Prediction|Confusion matrix, ROC, PR, calibration, observed vs predicted|Positive class, normalization, prevalence and diagonal|
|Structure|Correlation heatmap, dendrogram, PCA, UMAP, t-SNE|Scaling, distance, settings and seed. Test classification separately|
|Events|Survival or cumulative incidence|Risk set, censoring and competing events|
|Mechanism|Flowchart, Sankey, network|Distinguish data flow from causality. Verify totals and edges|

4. Compare two or three relevant examples from the author, papers or local gallery. Record ID, source, rights, useful layout and mismatches. For dense data try facets or differences. Redraw with original data and code. Keep selection task-specific, durable preferences scoped to chart kind and global decisions explicit. Design directly when references are absent.
5. Set final column width or projection aspect first. Pair categories with shapes, ordered values with luminance and signed differences with meaningful centers. Check grayscale. Label key objects directly. Show inputs, operations, outputs and training versus inference paths in diagrams.
6. Generate the figure, statistics and caption from the same version. Save configuration and script. Prefer vector marks with dense layers rasterized when useful. Check embedding, glyphs and backgrounds.
7. Audit in four passes. **Inputs** cover units, missingness, independence and pairing. **Implementation** covers rerun, filters, axes and legend mapping. **Numbers** cover a hand-checked point and difference, sample sizes, intervals, direction and text. **Rendering** covers final placement, clipping, overlap, line weights, legend, isolated punctuation and accessible contrast. Repeat from the earliest affected pass.
8. Record sources, sample sizes, estimates, transforms, exclusions and open issues. Caption the subject, reading key and finding. Deliver only requested formats.

Use the [plot commands](../docs/tools.en.md) for paired, strip, scatter, line and ECDF plots. Verify the generated qa.json and inspect the PNG. Other chart types need custom code.

At 85 mm a 170 mm design halves 16 pt to 8 pt. A 1100 px image gives about 329 ppi. Use venue thresholds and also test projection at viewing distance.
