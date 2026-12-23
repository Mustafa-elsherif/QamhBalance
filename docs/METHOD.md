# Methods and assumptions

K-means uses standardized log production, yield and new-land area share. A single cross-section supports exploratory grouping only.

For zone production q after the specified shock to new-land tonnes, each block covers up to 10,000 t. Assign all B units to maximize the sum of q^p × log(1 + 10 × min(1, 10000x/q)). Values of p are 0.75, 1 and 0.5. Lower powers give smaller zones more weight relative to output. Compare with integer proportional shares rounded by largest remainder.

Each zone has a nonincreasing sequence of incremental utility because log is concave and coverage saturates. Every feasible allocation selects prefixes of these sequences. Taking the highest next marginal selects a globally best set of B gains and respects those prefixes. This argument requires identical unit costs and no cross-zone constraints. Physical tonnage can fall as utility rises. Future work needs existing stocks, placement costs and transport links.

Select the largest silhouette score among candidate K values. Compare the chosen assignment with twenty refits after resampling rows with replacement and predicting on the original data using adjusted Rand index. Preprocessing is fixed during this stability check. Descriptive clusters do not constrain planning.
