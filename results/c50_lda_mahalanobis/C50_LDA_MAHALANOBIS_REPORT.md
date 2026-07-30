# C50 LDA and Mahalanobis Covariate Report

- Input rows: 896
- Vocabulary size: 72
- Selected topic count: 2
- Selection: minimum mean leave-one-q-value-out perplexity
- ILR dimension: 1
- Maximum topic-only squared Mahalanobis distance: 2.011232
- Maximum joint squared Mahalanobis distance: 24.245569

## Topic Summaries

### Topic 1

Dominant rows: 360 (0.402)
Top tokens: shear_layer_4_norm_q5 | shear_layer_1_norm_q5 | shear_layer_2_norm_q5 | shear_layer_3_norm_q5 | shear_layer_6_norm_q5 | shear_layer_5_norm_q5 | log_scale_3_q5 | major_to_minor_ratio_q5 | total_length_q1 | shear_layer_1_norm_q4 | shear_layer_2_norm_q4 | shear_layer_5_norm_q4

### Topic 2

Dominant rows: 536 (0.598)
Top tokens: baseline_sampled_distortion_q5 | total_length_q5 | shear_layer_4_norm_q1 | shear_layer_1_norm_q1 | shear_layer_5_norm_q1 | shear_layer_6_norm_q1 | shear_layer_2_norm_q1 | shear_layer_3_norm_q1 | shear_layer_3_norm_q2 | shear_layer_2_norm_q2 | shear_layer_6_norm_q2 | shear_layer_1_norm_q2

## Interpretation Boundary

The topic proportions are compositional and were transformed to ILR coordinates before covariance inversion. Ledoit-Wolf shrinkage was then applied in Euclidean ILR and joint spaces.

This is descriptive regime and outlier analysis. Topic labels are not knot types, nominal association p-values do not account for repeated configurations or model selection, and outliers are not counterexamples to C50. The conjecture status is unchanged.
