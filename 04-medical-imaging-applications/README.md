# 04 · Applications to Medical Image Analysis

These notebooks apply the mathematics from the first three parts to problems that arise in medical imaging. They use a synthetic Shepp–Logan phantom ([`phantom.py`](phantom.py)), so they need no patient data and the ground truth is known exactly.

| Notebook | Mathematics | Imaging topic |
|---|---|---|
| [01_svd_image_compression_and_denoising_brain_mri](01_svd_image_compression_and_denoising_brain_mri.ipynb) | SVD, Eckart–Young, link to PCA | Low-rank approximation, denoising |
| [02_convolution_and_edge_detection_chest_xray](02_convolution_and_edge_detection_chest_xray.ipynb) | Derivatives, convolution, smoothing | Gradient and Laplacian edge detection |
| [03_segmentation_metrics_dice_iou_BUSI](03_segmentation_metrics_dice_iou_BUSI.ipynb) | Set overlap, chain/quotient rule | Dice, IoU, small-lesion behaviour, soft Dice loss |
| [04_bayes_diagnostic_tests_and_roc](04_bayes_diagnostic_tests_and_roc.ipynb) | Bayes' theorem, probability | Sensitivity, specificity, PPV, ROC and AUC |
