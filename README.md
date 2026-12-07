# Mathematics for Machine Learning and Data Science

Worked implementations of the linear algebra, calculus, probability and statistics that underlie machine learning, written from scratch in NumPy and extended with applications to **medical image analysis**.

I completed the DeepLearning.AI *Mathematics for Machine Learning and Data Science* specialization ([certificate](assets/certificate.png), [verification link](https://www.deeplearning.ai/certificates/e9376c98-1309-4624-a241-ad0c424d93c8)). This repository is my own write-up of that material: each topic is re-derived, implemented without ML libraries, checked numerically, and then linked to a use in imaging. Every notebook is saved with its outputs, so it can be read on GitHub without running anything.

**Author:** Ibeh Pauline Chioma

## Contents

### 01 · Linear algebra
| Notebook | Highlights |
|---|---|
| [Gaussian elimination](01-linear-algebra/01_gaussian_elimination.ipynb) | Solver with partial pivoting; validated on 500 random systems; failure of naive pivoting shown |
| [Linear transformations](01-linear-algebra/02_linear_transformations.ipynb) | Geometry of matrices, determinant as area scaling, affine warping of an image |
| [Regression as a single neuron](01-linear-algebra/03_regression_as_single_neuron.ipynb) | Vectorised gradient descent matching least squares; learning-rate limit from the Hessian eigenvalue |
| [Eigenvectors, PageRank, PCA](01-linear-algebra/04_eigenvectors_pagerank_pca.ipynb) | PCA from scratch on digit images, verified against scikit-learn |

### 02 · Calculus
| Notebook | Highlights |
|---|---|
| [Optimising one variable](02-calculus/01_optimising_a_single_variable.ipynb) | Closed-form optimum vs grid search, gradient descent and Newton's method |
| [Gradient descent for linear regression](02-calculus/02_gradient_descent_linear_regression.ipynb) | Cost-surface path, feature scaling, held-out R² ≈ 0.71 |
| [Backpropagation](02-calculus/03_backpropagation_two_layer_network.ipynb) | Hand-derived gradients checked to ~1e-10; about 97% test accuracy on a non-linear problem |

### 03 · Probability and statistics
| Notebook | Highlights |
|---|---|
| [Dice and distributions](03-probability-and-statistics/01_dice_random_variables_distributions.ipynb) | Exact vs simulated PMFs; independence vs covariance |
| [Naive Bayes spam filter](03-probability-and-statistics/02_naive_bayes_spam_filter.ipynb) | 98.3% accuracy, identical predictions to scikit-learn; discussion of dataset bias |
| [CLT, confidence intervals, hypothesis tests](03-probability-and-statistics/03_sampling_clt_confidence_intervals_hypothesis_tests.ipynb) | Coverage simulation; why paired tests matter when comparing two methods on the same images |

### 04 · Applications to medical image analysis
| Notebook | Highlights |
|---|---|
| [SVD compression and denoising](04-medical-imaging-applications/01_svd_image_compression_and_denoising.ipynb) | Eckart–Young verified; SVD ≡ PCA |
| [Convolution and edge detection](04-medical-imaging-applications/02_convolution_and_edge_detection.ipynb) | Convolution from scratch; noise vs smoothing scale, scored against ground-truth edges |
| [Segmentation metrics](04-medical-imaging-applications/03_segmentation_metrics_dice_iou.ipynb) | Dice/IoU, why accuracy misleads for small lesions, differentiable soft Dice loss |
| [Bayes, diagnostic tests and ROC](04-medical-imaging-applications/04_bayes_diagnostic_tests_and_roc.ipynb) | Base-rate neglect, PPV vs prevalence, ROC/AUC from scratch |

## Running the notebooks

```bash
git clone https://github.com/paulineibehchioma-boop/mathematics-for-machine-learning.git
cd mathematics-for-machine-learning
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Open any notebook and run it from top to bottom. Notebooks use relative paths, so keep the folder structure as it is. Random seeds are fixed, so results should match those saved in the notebooks.

## Repository layout

```
├── 01-linear-algebra/
├── 02-calculus/
├── 03-probability-and-statistics/
├── 04-medical-imaging-applications/   # includes phantom.py (synthetic test image)
├── data/                              # two small CSV files (see data/README.md)
└── assets/
```

## Acknowledgements

Course: DeepLearning.AI, *Mathematics for Machine Learning and Data Science* (Luis Serrano, Andrew Ng). The notebooks here are my own explanations and implementations of the topics; datasets are credited in [`data/README.md`](data/README.md).

## License

Code and text are released under the MIT License (see [LICENSE](LICENSE)).
