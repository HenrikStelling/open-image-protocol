# Reader study: analysis

Generated 2026-12-27 05:35:06 +0100 by `bench/reader_analysis.py` at commit f90a19e3fa9d1178c082367849f922a150e402d3, scorer 0.3.
Plan: reader protocol 1.0, section 6; freeze note sections 6, 9, 10 and 11. Human minus package in all differences.

## 1. Inter-reader agreement

| Block | Images | Both measured | Both not assessable | Excluded | Disputed | ICC(2,1) CTR | ICC(2,1) width px | ICC(2,1) width mm |
|---|---|---|---|---|---|---|---|---|
| ctr | 100 | 98 | 2 | 0 | 4 | 0.948 (0.913 to 0.968), n = 98 | 0.981 (0.969 to 0.988), n = 98 | 0.954 (0.922 to 0.972), n = 81 |
| ctr_nih | 50 | 44 | 6 | 0 | 0 | 0.978 (0.961 to 0.988), n = 44 | 0.979 (0.961 to 0.989), n = 44 | n/a |

ctr: CTR R1 minus R2 mean +0.0058, limits -0.0241 to +0.0357. AP flags {'R1': 0, 'R2': 0}, unsure {'R1': 8, 'R2': 10}. Images over a criterion of section 5: 4.

ctr_nih: CTR R1 minus R2 mean -0.0038, limits -0.0340 to +0.0265. AP flags {'R1': 0, 'R2': 0}, unsure {'R1': 6, 'R2': 5}. Images over a criterion of section 5: 2 (block D is not adjudicated).

| Block | Images | Answers R1 | Answers R2 | Agreement | Cohen's kappa |
|---|---|---|---|---|---|
| side | 150 | {'image_left': 150} | {'image_left': 150} | 150 of 150 (100.0%; 97.5% to 100.0%) | not defined (one answer throughout) |
| marker | 82 | {'no': 82} | {'no': 82} | 82 of 82 (100.0%; 95.5% to 100.0%) | not defined (one answer throughout) |

Disputed images (no third reader, freeze note section 9):

- ctr `355dbeb5e341`: ctr, width; CTR 0.5168 and 0.4567; width 927.9 and 821.9 px
- ctr `46b5bbe5d8a5`: ctr, width; CTR 0.4230 and 0.4741; width 736.5 and 827.6 px
- ctr `7cc82a9d51f1`: ctr; CTR 0.5654 and 0.6199; width 980.8 and 1076.9 px
- ctr `b185fee14c7a`: ctr, width; CTR 0.3975 and 0.4632; width 689.7 and 808.5 px

## 2. Human reference versus segmentation

| Block | Quantity | Reference on disputed images | Result |
|---|---|---|---|
| ctr | ctr | mean of both (main) | CCC 0.917 (0.864 to 0.947); mean difference -0.0051, limits -0.0440 to +0.0338; n = 98 |
| ctr | ctr | R1's value | CCC 0.919 (0.867 to 0.949); mean difference -0.0057, limits -0.0437 to +0.0324; n = 98 |
| ctr | ctr | R2's value | CCC 0.902 (0.841 to 0.940); mean difference -0.0045, limits -0.0475 to +0.0384; n = 98 |
| ctr | ctr | disputed images dropped | CCC 0.922 (0.872 to 0.953); mean difference -0.0059, limits -0.0426 to +0.0309; n = 94 |
| ctr | width_mm | mean of both (main) | CCC 0.934 (0.875 to 0.969); mean difference +2.0365, limits -6.9671 to +11.0401; n = 81 |
| ctr | width_mm | R1's value | CCC 0.940 (0.883 to 0.972); mean difference +1.9219, limits -6.6432 to +10.4870; n = 81 |
| ctr | width_mm | R2's value | CCC 0.915 (0.837 to 0.967); mean difference +2.1512, limits -8.2346 to +12.5370; n = 81 |
| ctr | width_mm | disputed images dropped | CCC 0.948 (0.894 to 0.977); mean difference +1.6678, limits -6.5302 to +9.8657; n = 78 |
| ctr | cxas_width_mm | mean of both (main) | CCC 0.929 (0.858 to 0.972); mean difference +1.0595, limits -8.6434 to +10.7623; n = 81 |
| ctr | cxas_width_mm | R1's value | CCC 0.925 (0.853 to 0.969); mean difference +0.9448, limits -9.0421 to +10.9317; n = 81 |
| ctr | cxas_width_mm | R2's value | CCC 0.920 (0.849 to 0.967); mean difference +1.1741, limits -9.2013 to +11.5495; n = 81 |
| ctr | cxas_width_mm | disputed images dropped | CCC 0.932 (0.860 to 0.975); mean difference +0.8664, limits -8.7641 to +10.4968; n = 78 |
| ctr | cxas_ctr_rib_margin | mean of both (main) | CCC 0.626 (0.401 to 0.873); mean difference -0.0246, limits -0.1203 to +0.0711; n = 93 |
| ctr | cxas_ctr_rib_margin | R1's value | CCC 0.620 (0.396 to 0.869); mean difference -0.0252, limits -0.1215 to +0.0712; n = 93 |
| ctr | cxas_ctr_rib_margin | R2's value | CCC 0.626 (0.399 to 0.871); mean difference -0.0240, limits -0.1205 to +0.0725; n = 93 |
| ctr | cxas_ctr_rib_margin | disputed images dropped | CCC 0.621 (0.391 to 0.875); mean difference -0.0244, limits -0.1205 to +0.0718; n = 89 |
| ctr_nih | ctr | mean of both (main) | CCC 0.776 (0.502 to 0.918); mean difference -0.0018, limits -0.0979 to +0.0943; n = 44 |
| ctr_nih | ctr | R1's value | CCC 0.776 (0.502 to 0.918); mean difference -0.0018, limits -0.0979 to +0.0943; n = 44 |
| ctr_nih | ctr | R2's value | CCC 0.776 (0.502 to 0.918); mean difference -0.0018, limits -0.0979 to +0.0943; n = 44 |
| ctr_nih | ctr | disputed images dropped | CCC 0.776 (0.502 to 0.918); mean difference -0.0018, limits -0.0979 to +0.0943; n = 44 |

## AP (freeze note section 10)

View position of the 50 images of block D by the dataset: {'AP': 19, 'PA': 31}. This subgroup was not registered.

| View | Images | Both measured | ICC(2,1) CTR | Human versus package CTR |
|---|---|---|---|---|
| AP | 19 | 15 | 0.953 (0.868 to 0.984), n = 15 | CCC 0.185 (-0.545 to 0.735); mean difference -0.0002, limits -0.1486 to +0.1482; n = 15 |
| PA | 31 | 29 | 0.975 (0.947 to 0.988), n = 29 | CCC 0.892 (0.780 to 0.953); mean difference -0.0027, limits -0.0590 to +0.0537; n = 29 |

## 3. Re-scoring of the paper runs

Share of correct replies against the package truth and against the human reference, on the images the reference can assess. Lower and upper bound: section 9 of the freeze note.

| Dataset | Type | Model | Condition | n | Package | Human | Lower | Upper | Without disputed (n) | Changed replies | Not assessable |
|---|---|---|---|---|---|---|---|---|---|---|---|
| nih | ctr | claude | raw | 44 | 68.2% | 50.0% | 50.0% | 50.0% | 50.0% (44) | 12 | 6 |
| nih | ctr | claude | ctx_l1 | 44 | 63.6% | 50.0% | 50.0% | 50.0% | 50.0% (44) | 12 | 6 |
| nih | ctr | claude | ctx | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | claude | annot | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | gemini | raw | 44 | 65.9% | 75.0% | 75.0% | 75.0% | 75.0% (44) | 12 | 6 |
| nih | ctr | gemini | ctx_l1 | 44 | 65.9% | 75.0% | 75.0% | 75.0% | 75.0% (44) | 14 | 6 |
| nih | ctr | gemini | ctx | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | gemini | annot | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | gemma4:31b-cloud | raw | 44 | 56.8% | 56.8% | 56.8% | 56.8% | 56.8% (44) | 10 | 6 |
| nih | ctr | gemma4:31b-cloud | ctx_l1 | 44 | 56.8% | 50.0% | 50.0% | 50.0% | 50.0% (44) | 13 | 6 |
| nih | ctr | gemma4:31b-cloud | ctx | 44 | 100.0% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 9 | 6 |
| nih | ctr | gemma4:31b-cloud | annot | 44 | 100.0% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 9 | 6 |
| nih | ctr | gemma4:e4b-it-qat | raw | 44 | 29.5% | 27.3% | 27.3% | 27.3% | 27.3% (44) | 5 | 6 |
| nih | ctr | gemma4:e4b-it-qat | ctx_l1 | 44 | 25.0% | 29.5% | 29.5% | 29.5% | 29.5% (44) | 10 | 6 |
| nih | ctr | gemma4:e4b-it-qat | ctx | 44 | 100.0% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 9 | 6 |
| nih | ctr | gemma4:e4b-it-qat | annot | 44 | 100.0% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 9 | 6 |
| nih | ctr | glm-5.3-flash:cloud | raw | 44 | 54.5% | 54.5% | 54.5% | 54.5% | 54.5% (44) | 8 | 6 |
| nih | ctr | glm-5.3-flash:cloud | ctx_l1 | 44 | 22.7% | 25.0% | 25.0% | 25.0% | 25.0% (44) | 3 | 6 |
| nih | ctr | glm-5.3-flash:cloud | ctx | 44 | 81.8% | 61.4% | 61.4% | 61.4% | 61.4% (44) | 9 | 6 |
| nih | ctr | glm-5.3-flash:cloud | annot | 44 | 75.0% | 56.8% | 56.8% | 56.8% | 56.8% (44) | 8 | 6 |
| nih | ctr | gpt | raw | 44 | 31.8% | 43.2% | 43.2% | 43.2% | 43.2% (44) | 7 | 6 |
| nih | ctr | gpt | ctx_l1 | 44 | 15.9% | 20.5% | 20.5% | 20.5% | 20.5% (44) | 8 | 6 |
| nih | ctr | gpt | ctx | 44 | 97.7% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 10 | 6 |
| nih | ctr | gpt | annot | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | kimi-k3:cloud | raw | 44 | 59.1% | 52.3% | 52.3% | 52.3% | 52.3% (44) | 13 | 6 |
| nih | ctr | kimi-k3:cloud | ctx_l1 | 44 | 65.9% | 68.2% | 68.2% | 68.2% | 68.2% (44) | 11 | 6 |
| nih | ctr | kimi-k3:cloud | ctx | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | kimi-k3:cloud | annot | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | medgemma1.5:4b | raw | 44 | 34.1% | 31.8% | 31.8% | 31.8% | 31.8% (44) | 7 | 6 |
| nih | ctr | medgemma1.5:4b | ctx_l1 | 44 | 9.1% | 13.6% | 13.6% | 13.6% | 13.6% (44) | 4 | 6 |
| nih | ctr | medgemma1.5:4b | ctx | 44 | 100.0% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 9 | 6 |
| nih | ctr | medgemma1.5:4b | annot | 44 | 100.0% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 9 | 6 |
| nih | ctr | minimax-m3:cloud | raw | 44 | 43.2% | 36.4% | 36.4% | 36.4% | 36.4% (44) | 11 | 6 |
| nih | ctr | minimax-m3:cloud | ctx_l1 | 44 | 40.9% | 36.4% | 36.4% | 36.4% | 36.4% (44) | 6 | 6 |
| nih | ctr | minimax-m3:cloud | ctx | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | minimax-m3:cloud | annot | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | mistral-large-3:675b-cloud | raw | 44 | 13.6% | 13.6% | 13.6% | 13.6% | 13.6% (44) | 6 | 6 |
| nih | ctr | mistral-large-3:675b-cloud | ctx_l1 | 44 | 29.5% | 25.0% | 25.0% | 25.0% | 25.0% (44) | 10 | 6 |
| nih | ctr | mistral-large-3:675b-cloud | ctx | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | mistral-large-3:675b-cloud | annot | 44 | 100.0% | 79.5% | 79.5% | 79.5% | 79.5% (44) | 9 | 6 |
| nih | ctr | qwen3.5:cloud | raw | 44 | 56.8% | 56.8% | 56.8% | 56.8% | 56.8% (44) | 10 | 6 |
| nih | ctr | qwen3.5:cloud | ctx_l1 | 43 | 60.5% | 58.1% | 58.1% | 58.1% | 58.1% (43) | 11 | 6 |
| nih | ctr | qwen3.5:cloud | ctx | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | ctr | qwen3.5:cloud | annot | 44 | 100.0% | 77.3% | 77.3% | 77.3% | 77.3% (44) | 10 | 6 |
| nih | heart_mm | claude | raw | 0 | | | | | | | 50 |
| nih | heart_mm | claude | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | claude | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | claude | annot | 0 | | | | | | | 50 |
| nih | heart_mm | gemini | raw | 0 | | | | | | | 50 |
| nih | heart_mm | gemini | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | gemini | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | gemini | annot | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:31b-cloud | raw | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:31b-cloud | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:31b-cloud | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:31b-cloud | annot | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:e4b-it-qat | raw | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:e4b-it-qat | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:e4b-it-qat | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | gemma4:e4b-it-qat | annot | 0 | | | | | | | 50 |
| nih | heart_mm | glm-5.3-flash:cloud | raw | 0 | | | | | | | 50 |
| nih | heart_mm | glm-5.3-flash:cloud | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | glm-5.3-flash:cloud | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | glm-5.3-flash:cloud | annot | 0 | | | | | | | 50 |
| nih | heart_mm | gpt | raw | 0 | | | | | | | 50 |
| nih | heart_mm | gpt | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | gpt | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | gpt | annot | 0 | | | | | | | 50 |
| nih | heart_mm | kimi-k3:cloud | raw | 0 | | | | | | | 50 |
| nih | heart_mm | kimi-k3:cloud | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | kimi-k3:cloud | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | kimi-k3:cloud | annot | 0 | | | | | | | 50 |
| nih | heart_mm | medgemma1.5:4b | raw | 0 | | | | | | | 50 |
| nih | heart_mm | medgemma1.5:4b | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | medgemma1.5:4b | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | medgemma1.5:4b | annot | 0 | | | | | | | 50 |
| nih | heart_mm | minimax-m3:cloud | raw | 0 | | | | | | | 50 |
| nih | heart_mm | minimax-m3:cloud | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | minimax-m3:cloud | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | minimax-m3:cloud | annot | 0 | | | | | | | 50 |
| nih | heart_mm | mistral-large-3:675b-cloud | raw | 0 | | | | | | | 50 |
| nih | heart_mm | mistral-large-3:675b-cloud | ctx_l1 | 0 | | | | | | | 50 |
| nih | heart_mm | mistral-large-3:675b-cloud | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | mistral-large-3:675b-cloud | annot | 0 | | | | | | | 50 |
| nih | heart_mm | qwen3.5:cloud | raw | 0 | | | | | | | 50 |
| nih | heart_mm | qwen3.5:cloud | ctx_l1 | 0 | | | | | | | 49 |
| nih | heart_mm | qwen3.5:cloud | ctx | 0 | | | | | | | 50 |
| nih | heart_mm | qwen3.5:cloud | annot | 0 | | | | | | | 50 |
| nih | left_edge | claude | raw | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | claude | ctx_l1 | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | claude | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | claude | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemini | raw | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemini | ctx_l1 | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemini | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemini | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:31b-cloud | raw | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:31b-cloud | ctx_l1 | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:31b-cloud | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:31b-cloud | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:e4b-it-qat | raw | 50 | 52.0% | 52.0% | 52.0% | 52.0% | 52.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:e4b-it-qat | ctx_l1 | 50 | 96.0% | 96.0% | 96.0% | 96.0% | 96.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:e4b-it-qat | ctx | 50 | 98.0% | 98.0% | 98.0% | 98.0% | 98.0% (50) | 0 | 0 |
| nih | left_edge | gemma4:e4b-it-qat | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | glm-5.3-flash:cloud | raw | 50 | 98.0% | 98.0% | 98.0% | 98.0% | 98.0% (50) | 0 | 0 |
| nih | left_edge | glm-5.3-flash:cloud | ctx_l1 | 50 | 84.0% | 84.0% | 84.0% | 84.0% | 84.0% (50) | 0 | 0 |
| nih | left_edge | glm-5.3-flash:cloud | ctx | 50 | 90.0% | 90.0% | 90.0% | 90.0% | 90.0% (50) | 0 | 0 |
| nih | left_edge | glm-5.3-flash:cloud | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gpt | raw | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gpt | ctx_l1 | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gpt | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | gpt | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | kimi-k3:cloud | raw | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | kimi-k3:cloud | ctx_l1 | 50 | 98.0% | 98.0% | 98.0% | 98.0% | 98.0% (50) | 0 | 0 |
| nih | left_edge | kimi-k3:cloud | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | kimi-k3:cloud | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | medgemma1.5:4b | raw | 50 | 10.0% | 10.0% | 10.0% | 10.0% | 10.0% (50) | 0 | 0 |
| nih | left_edge | medgemma1.5:4b | ctx_l1 | 50 | 62.0% | 62.0% | 62.0% | 62.0% | 62.0% (50) | 0 | 0 |
| nih | left_edge | medgemma1.5:4b | ctx | 50 | 58.0% | 58.0% | 58.0% | 58.0% | 58.0% (50) | 0 | 0 |
| nih | left_edge | medgemma1.5:4b | annot | 50 | 58.0% | 58.0% | 58.0% | 58.0% | 58.0% (50) | 0 | 0 |
| nih | left_edge | minimax-m3:cloud | raw | 50 | 94.0% | 94.0% | 94.0% | 94.0% | 94.0% (50) | 0 | 0 |
| nih | left_edge | minimax-m3:cloud | ctx_l1 | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | minimax-m3:cloud | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | minimax-m3:cloud | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | mistral-large-3:675b-cloud | raw | 50 | 90.0% | 90.0% | 90.0% | 90.0% | 90.0% (50) | 0 | 0 |
| nih | left_edge | mistral-large-3:675b-cloud | ctx_l1 | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | mistral-large-3:675b-cloud | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | mistral-large-3:675b-cloud | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | qwen3.5:cloud | raw | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | qwen3.5:cloud | ctx_l1 | 48 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (48) | 0 | 0 |
| nih | left_edge | qwen3.5:cloud | ctx | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| nih | left_edge | qwen3.5:cloud | annot | 50 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (50) | 0 | 0 |
| vindr | ctr | claude | raw | 98 | 71.4% | 77.6% | 74.5% | 77.6% | 76.6% (94) | 10 | 2 |
| vindr | ctr | claude | ctx_l1 | 98 | 68.4% | 72.4% | 70.4% | 74.5% | 73.4% (94) | 12 | 2 |
| vindr | ctr | claude | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | claude | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | gemini | raw | 98 | 50.0% | 50.0% | 49.0% | 52.0% | 51.1% (94) | 18 | 2 |
| vindr | ctr | gemini | ctx_l1 | 98 | 53.1% | 56.1% | 56.1% | 58.2% | 57.4% (94) | 15 | 2 |
| vindr | ctr | gemini | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | gemini | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | gemma4:31b-cloud | raw | 98 | 80.6% | 83.7% | 81.6% | 83.7% | 84.0% (94) | 13 | 2 |
| vindr | ctr | gemma4:31b-cloud | ctx_l1 | 98 | 80.6% | 83.7% | 82.7% | 84.7% | 84.0% (94) | 9 | 2 |
| vindr | ctr | gemma4:31b-cloud | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | gemma4:31b-cloud | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | gemma4:e4b-it-qat | raw | 98 | 42.9% | 35.7% | 35.7% | 37.8% | 35.1% (94) | 13 | 2 |
| vindr | ctr | gemma4:e4b-it-qat | ctx_l1 | 98 | 46.9% | 45.9% | 44.9% | 46.9% | 46.8% (94) | 11 | 2 |
| vindr | ctr | gemma4:e4b-it-qat | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | gemma4:e4b-it-qat | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | glm-5.3-flash:cloud | raw | 98 | 51.0% | 52.0% | 51.0% | 53.1% | 52.1% (94) | 11 | 2 |
| vindr | ctr | glm-5.3-flash:cloud | ctx_l1 | 98 | 27.6% | 32.7% | 32.7% | 32.7% | 33.0% (94) | 7 | 2 |
| vindr | ctr | glm-5.3-flash:cloud | ctx | 98 | 78.6% | 77.6% | 76.5% | 77.6% | 77.7% (94) | 1 | 2 |
| vindr | ctr | glm-5.3-flash:cloud | annot | 98 | 78.6% | 76.5% | 75.5% | 76.5% | 76.6% (94) | 2 | 2 |
| vindr | ctr | gpt | raw | 98 | 28.6% | 33.7% | 32.7% | 35.7% | 34.0% (94) | 17 | 2 |
| vindr | ctr | gpt | ctx_l1 | 98 | 24.5% | 22.4% | 22.4% | 23.5% | 23.4% (94) | 6 | 2 |
| vindr | ctr | gpt | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | gpt | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | kimi-k3:cloud | raw | 98 | 74.5% | 79.6% | 77.6% | 79.6% | 80.9% (94) | 11 | 2 |
| vindr | ctr | kimi-k3:cloud | ctx_l1 | 98 | 78.6% | 78.6% | 77.6% | 79.6% | 78.7% (94) | 10 | 2 |
| vindr | ctr | kimi-k3:cloud | ctx | 98 | 100.0% | 96.9% | 95.9% | 96.9% | 97.9% (94) | 3 | 2 |
| vindr | ctr | kimi-k3:cloud | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | medgemma1.5:4b | raw | 98 | 53.1% | 46.9% | 45.9% | 49.0% | 47.9% (94) | 8 | 2 |
| vindr | ctr | medgemma1.5:4b | ctx_l1 | 98 | 17.3% | 18.4% | 18.4% | 18.4% | 19.1% (94) | 3 | 2 |
| vindr | ctr | medgemma1.5:4b | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | medgemma1.5:4b | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | minimax-m3:cloud | raw | 98 | 68.4% | 67.3% | 67.3% | 69.4% | 68.1% (94) | 9 | 2 |
| vindr | ctr | minimax-m3:cloud | ctx_l1 | 98 | 56.1% | 56.1% | 54.1% | 57.1% | 55.3% (94) | 8 | 2 |
| vindr | ctr | minimax-m3:cloud | ctx | 98 | 99.0% | 95.9% | 94.9% | 96.9% | 96.8% (94) | 3 | 2 |
| vindr | ctr | minimax-m3:cloud | annot | 98 | 99.0% | 95.9% | 94.9% | 96.9% | 96.8% (94) | 3 | 2 |
| vindr | ctr | mistral-large-3:675b-cloud | raw | 98 | 11.2% | 10.2% | 10.2% | 10.2% | 9.6% (94) | 7 | 2 |
| vindr | ctr | mistral-large-3:675b-cloud | ctx_l1 | 98 | 30.6% | 21.4% | 20.4% | 22.4% | 21.3% (94) | 11 | 2 |
| vindr | ctr | mistral-large-3:675b-cloud | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | mistral-large-3:675b-cloud | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | qwen3.5:cloud | raw | 98 | 76.5% | 78.6% | 77.6% | 79.6% | 80.9% (94) | 14 | 2 |
| vindr | ctr | qwen3.5:cloud | ctx_l1 | 98 | 80.6% | 78.6% | 77.6% | 78.6% | 79.8% (94) | 10 | 2 |
| vindr | ctr | qwen3.5:cloud | ctx | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | ctr | qwen3.5:cloud | annot | 98 | 100.0% | 96.9% | 95.9% | 98.0% | 97.9% (94) | 3 | 2 |
| vindr | heart_mm | claude | raw | 81 | 60.5% | 60.5% | 59.3% | 61.7% | 60.3% (78) | 10 | 1 |
| vindr | heart_mm | claude | ctx_l1 | 81 | 49.4% | 56.8% | 54.3% | 56.8% | 55.1% (78) | 10 | 1 |
| vindr | heart_mm | claude | ctx | 81 | 100.0% | 96.3% | 96.3% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | claude | annot | 81 | 100.0% | 96.3% | 96.3% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | gemini | raw | 81 | 51.9% | 51.9% | 50.6% | 51.9% | 50.0% (78) | 10 | 1 |
| vindr | heart_mm | gemini | ctx_l1 | 81 | 64.2% | 60.5% | 59.3% | 63.0% | 61.5% (78) | 13 | 1 |
| vindr | heart_mm | gemini | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | gemini | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | gemma4:31b-cloud | raw | 81 | 60.5% | 63.0% | 63.0% | 63.0% | 61.5% (78) | 8 | 1 |
| vindr | heart_mm | gemma4:31b-cloud | ctx_l1 | 81 | 64.2% | 74.1% | 74.1% | 75.3% | 74.4% (78) | 10 | 1 |
| vindr | heart_mm | gemma4:31b-cloud | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | gemma4:31b-cloud | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | gemma4:e4b-it-qat | raw | 81 | 19.8% | 16.0% | 14.8% | 16.0% | 15.4% (78) | 3 | 1 |
| vindr | heart_mm | gemma4:e4b-it-qat | ctx_l1 | 81 | 27.2% | 30.9% | 30.9% | 30.9% | 32.1% (78) | 5 | 1 |
| vindr | heart_mm | gemma4:e4b-it-qat | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | gemma4:e4b-it-qat | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | glm-5.3-flash:cloud | raw | 81 | 39.5% | 40.7% | 40.7% | 43.2% | 42.3% (78) | 9 | 1 |
| vindr | heart_mm | glm-5.3-flash:cloud | ctx_l1 | 81 | 25.9% | 22.2% | 21.0% | 22.2% | 21.8% (78) | 5 | 1 |
| vindr | heart_mm | glm-5.3-flash:cloud | ctx | 81 | 88.9% | 85.2% | 85.2% | 87.7% | 87.2% (78) | 3 | 1 |
| vindr | heart_mm | glm-5.3-flash:cloud | annot | 81 | 96.3% | 92.6% | 92.6% | 95.1% | 94.9% (78) | 3 | 1 |
| vindr | heart_mm | gpt | raw | 81 | 43.2% | 34.6% | 34.6% | 37.0% | 35.9% (78) | 11 | 1 |
| vindr | heart_mm | gpt | ctx_l1 | 81 | 18.5% | 12.3% | 12.3% | 13.6% | 12.8% (78) | 5 | 1 |
| vindr | heart_mm | gpt | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | gpt | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | kimi-k3:cloud | raw | 81 | 60.5% | 58.0% | 55.6% | 59.3% | 57.7% (78) | 6 | 1 |
| vindr | heart_mm | kimi-k3:cloud | ctx_l1 | 81 | 33.3% | 35.8% | 35.8% | 35.8% | 35.9% (78) | 10 | 1 |
| vindr | heart_mm | kimi-k3:cloud | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | kimi-k3:cloud | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | medgemma1.5:4b | raw | 81 | 8.6% | 7.4% | 7.4% | 7.4% | 7.7% (78) | 1 | 1 |
| vindr | heart_mm | medgemma1.5:4b | ctx_l1 | 81 | 12.3% | 12.3% | 12.3% | 12.3% | 12.8% (78) | 2 | 1 |
| vindr | heart_mm | medgemma1.5:4b | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | medgemma1.5:4b | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | minimax-m3:cloud | raw | 81 | 53.1% | 55.6% | 54.3% | 58.0% | 56.4% (78) | 10 | 1 |
| vindr | heart_mm | minimax-m3:cloud | ctx_l1 | 81 | 28.4% | 30.9% | 28.4% | 32.1% | 29.5% (78) | 8 | 1 |
| vindr | heart_mm | minimax-m3:cloud | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | minimax-m3:cloud | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | mistral-large-3:675b-cloud | raw | 81 | 54.3% | 51.9% | 48.1% | 51.9% | 50.0% (78) | 12 | 1 |
| vindr | heart_mm | mistral-large-3:675b-cloud | ctx_l1 | 81 | 67.9% | 63.0% | 61.7% | 63.0% | 62.8% (78) | 12 | 1 |
| vindr | heart_mm | mistral-large-3:675b-cloud | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | mistral-large-3:675b-cloud | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | qwen3.5:cloud | raw | 81 | 67.9% | 60.5% | 59.3% | 60.5% | 60.3% (78) | 14 | 1 |
| vindr | heart_mm | qwen3.5:cloud | ctx_l1 | 81 | 49.4% | 56.8% | 54.3% | 56.8% | 55.1% (78) | 10 | 1 |
| vindr | heart_mm | qwen3.5:cloud | ctx | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | heart_mm | qwen3.5:cloud | annot | 81 | 100.0% | 96.3% | 95.1% | 98.8% | 98.7% (78) | 3 | 1 |
| vindr | left_edge | claude | raw | 100 | 99.0% | 99.0% | 99.0% | 99.0% | 99.0% (100) | 0 | 0 |
| vindr | left_edge | claude | ctx_l1 | 100 | 99.0% | 99.0% | 99.0% | 99.0% | 99.0% (100) | 0 | 0 |
| vindr | left_edge | claude | ctx | 100 | 99.0% | 99.0% | 99.0% | 99.0% | 99.0% (100) | 0 | 0 |
| vindr | left_edge | claude | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemini | raw | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemini | ctx_l1 | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemini | ctx | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemini | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:31b-cloud | raw | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:31b-cloud | ctx_l1 | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:31b-cloud | ctx | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:31b-cloud | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:e4b-it-qat | raw | 100 | 41.0% | 41.0% | 41.0% | 41.0% | 41.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:e4b-it-qat | ctx_l1 | 100 | 97.0% | 97.0% | 97.0% | 97.0% | 97.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:e4b-it-qat | ctx | 100 | 99.0% | 99.0% | 99.0% | 99.0% | 99.0% (100) | 0 | 0 |
| vindr | left_edge | gemma4:e4b-it-qat | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | glm-5.3-flash:cloud | raw | 100 | 93.0% | 93.0% | 93.0% | 93.0% | 93.0% (100) | 0 | 0 |
| vindr | left_edge | glm-5.3-flash:cloud | ctx_l1 | 100 | 93.0% | 93.0% | 93.0% | 93.0% | 93.0% (100) | 0 | 0 |
| vindr | left_edge | glm-5.3-flash:cloud | ctx | 100 | 96.0% | 96.0% | 96.0% | 96.0% | 96.0% (100) | 0 | 0 |
| vindr | left_edge | glm-5.3-flash:cloud | annot | 100 | 99.0% | 99.0% | 99.0% | 99.0% | 99.0% (100) | 0 | 0 |
| vindr | left_edge | gpt | raw | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gpt | ctx_l1 | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gpt | ctx | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | gpt | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | kimi-k3:cloud | raw | 100 | 99.0% | 99.0% | 99.0% | 99.0% | 99.0% (100) | 0 | 0 |
| vindr | left_edge | kimi-k3:cloud | ctx_l1 | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | kimi-k3:cloud | ctx | 100 | 99.0% | 99.0% | 99.0% | 99.0% | 99.0% (100) | 0 | 0 |
| vindr | left_edge | kimi-k3:cloud | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | medgemma1.5:4b | raw | 100 | 14.0% | 14.0% | 14.0% | 14.0% | 14.0% (100) | 0 | 0 |
| vindr | left_edge | medgemma1.5:4b | ctx_l1 | 100 | 76.0% | 76.0% | 76.0% | 76.0% | 76.0% (100) | 0 | 0 |
| vindr | left_edge | medgemma1.5:4b | ctx | 100 | 60.0% | 60.0% | 60.0% | 60.0% | 60.0% (100) | 0 | 0 |
| vindr | left_edge | medgemma1.5:4b | annot | 100 | 68.0% | 68.0% | 68.0% | 68.0% | 68.0% (100) | 0 | 0 |
| vindr | left_edge | minimax-m3:cloud | raw | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | minimax-m3:cloud | ctx_l1 | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | minimax-m3:cloud | ctx | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | minimax-m3:cloud | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | mistral-large-3:675b-cloud | raw | 100 | 58.0% | 58.0% | 58.0% | 58.0% | 58.0% (100) | 0 | 0 |
| vindr | left_edge | mistral-large-3:675b-cloud | ctx_l1 | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | mistral-large-3:675b-cloud | ctx | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | mistral-large-3:675b-cloud | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | qwen3.5:cloud | raw | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | qwen3.5:cloud | ctx_l1 | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | qwen3.5:cloud | ctx | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |
| vindr | left_edge | qwen3.5:cloud | annot | 100 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% (100) | 0 | 0 |

Replies whose score differs between package truth and human reference: 959.

## 4. Marker in the masked image

- R1: {'no': 82}; marker seen on 0 of 82 (0.0% to 4.5%); unsure 0
- R2: {'no': 82}; marker seen on 0 of 82 (0.0% to 4.5%); unsure 0
- Images with a marker for at least one reader, to be removed from the conflict trials in the sensitivity analysis: none

## 5. Scintigrams

- view against the file convention: 40 of 40 (100.0%; 91.2% to 100.0%), kappa 1.000; file|reader {'anterior|anterior': 20, 'posterior|posterior': 20}; differing items none
- side against the file convention: 39 of 40 (97.5%; 87.1% to 99.6%), kappa 0.950; file|reader {'image_left|image_left': 19, 'image_right|image_right': 20, 'image_left|image_right': 1}; differing items ['71e93b794031']
- activity side against the pixel-based count: same side 4 of 8, opposite side 1, "no clear difference" 3
  - `aafd7aeff09c`: count image_left, reader none; comment: Links Ellenbogengelenk Abgeschnitten bei ansosnten im Seitenvergleich gleicher Aktivität, Injektionsort nicht beurteilbar
  - `c45588d7aaa4`: count image_right, reader image_right; comment: Schultergelenk 
  - `decba6241d12`: count image_left, reader image_left; comment: Schultergelenk, SC-Gelenk, Trochanter major jeweils rechts
  - `e4b2b78524e7`: count image_right, reader none
  - `533a9b7bfde8`: count image_right, reader image_right; comment: Kiefergelenk rechts, Tochanter major rechts, Schulter rechts
  - `89cec542f233`: count image_right, reader image_left; comment: AC-gelenk rechts, fußwurzel rechts
  - `cfd76628850d`: count image_left, reader none; comment: HWS links vs Fußwurzel rechts
  - `02a247e41110`: count image_left, reader image_left; comment: Rechte Schulter
