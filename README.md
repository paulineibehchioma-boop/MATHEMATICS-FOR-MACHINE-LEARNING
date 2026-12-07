# Maths for Machine Learning

My notes and code for the maths behind machine learning: linear algebra, calculus, probability and statistics. Everything is written from scratch in NumPy, and I check each piece against NumPy, SciPy or scikit-learn where I can.

I finished the DeepLearning.AI *Mathematics for Machine Learning and Data Science* specialization ([certificate](assets/certificate.png), [verify](https://www.deeplearning.ai/certificates/e9376c98-1309-4624-a241-ad0c424d93c8)). These notebooks are my own write-up of those topics. The last folder applies some of the maths to medical imaging, since that is the area I want to work in.

The notebooks are saved with their outputs, so you can read them on GitHub without running anything.

**Author:** Ibeh Pauline Chioma

## What's inside

**01 Linear algebra**
- [Gaussian elimination](01-linear-algebra/01_gaussian_elimination.ipynb): a solver with partial pivoting, tested on 500 random systems
- [Linear transformations](01-linear-algebra/02_linear_transformations.ipynb): what matrices do to the plane, and warping an image
- [Regression as a single neuron](01-linear-algebra/03_regression_as_single_neuron.ipynb): gradient descent compared with least squares
- [Eigenvectors, PageRank and PCA](01-linear-algebra/04_eigenvectors_pagerank_pca.ipynb): PCA from scratch on digit images

**02 Calculus**
- [Optimising one variable](02-calculus/01_optimising_a_single_variable.ipynb): closed form, grid search, gradient descent and Newton's method
- [Gradient descent for linear regression](02-calculus/02_gradient_descent_linear_regression.ipynb): real data, cost surface, learning rates
- [Backpropagation](02-calculus/03_backpropagation_two_layer_network.ipynb): gradients by hand, checked numerically

**03 Probability and statistics**
- [Dice and distributions](03-probability-and-statistics/01_dice_random_variables_distributions.ipynb): PMFs, expectation, variance, covariance
- [Naive Bayes spam filter](03-probability-and-statistics/02_naive_bayes_spam_filter.ipynb): built from counts, with a note on dataset bias
- [CLT, confidence intervals and hypothesis tests](03-probability-and-statistics/03_sampling_clt_confidence_intervals_hypothesis_tests.ipynb): simulations, bootstrap, paired vs unpaired tests

**04 Medical imaging applications**
- [SVD compression and denoising](04-medical-imaging-applications/01_svd_image_compression_and_denoising.ipynb)
- [Convolution and edge detection](04-medical-imaging-applications/02_convolution_and_edge_detection.ipynb)
- [Segmentation metrics (Dice, IoU)](04-medical-imaging-applications/03_segmentation_metrics_dice_iou.ipynb)
- [Bayes' theorem, diagnostic tests and ROC](04-medical-imaging-applications/04_bayes_diagnostic_tests_and_roc.ipynb)

The imaging notebooks use a synthetic test image (a Shepp-Logan phantom), not real patient scans.

## Running it

```bash
git clone https://github.com/paulineibehchioma-boop/mathematics-for-machine-learning.git
cd mathematics-for-machine-learning
pip install -r requirements.txt
jupyter lab
```

Keep the folder structure as it is, because the notebooks use relative paths. Random seeds are fixed, so you should get the same numbers.

## Data

Two small CSV files in `data/` (see [data/README.md](data/README.md)). Everything else is generated in the notebooks or comes with scikit-learn.

## How this was made

I put this repository together with help from an AI assistant (Claude) for structuring the notebooks and writing parts of the code and notes, based on my coursework.

## Licence

MIT, see [LICENSE](LICENSE).
