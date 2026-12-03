# THE PERCEPTRON: A PROBABILISTIC MODEL FOR INFORMATION STORAGE AND ORGANIZATION IN THE BRAIN
**Authors:** F. Rosenblatt
**Year:** 1958
**Paper:** — add manually
---
## Problem
The paper addresses how information about the physical world is stored in memory and how stored information influences recognition and behavior in biological or artificial neural systems [VERIFIED]. It provides a rigorous mathematical framework for random neural networks where exact connection structures are unknown [VERIFIED].
## Contribution
Formulated the perceptron model and the theory of statistical separability [VERIFIED]. Provided analytical equations to predict learning curves, generalization probabilities, and recognition performance based on basic physical network parameters [VERIFIED].
## Key Equations
### Probability of A-unit activation (Pa)
```latex
Pa = \sum_{e=\theta}^{x} \sum_{i=0}^{y} P(e,i)
```
**Variables:**
- e: Excitatory component of excitation [VERIFIED]
- i: Inhibitory component of excitation [VERIFIED]
- x: Number of excitatory connections to each A-unit [VERIFIED]
- y: Number of inhibitory connections to each A-unit [VERIFIED]
- theta: Threshold of A-units [VERIFIED]
- P(e,i): Binomial probability of receiving e excitatory and i inhibitory inputs [VERIFIED]

### Probability of correct response or generalization (P)
```latex
P = P(N_{ar} > 0) \times \phi(Z)
```
**Variables:**
- P(N_{ar} > 0): Probability that at least one effective A-unit in the source-set is activated [VERIFIED]
- phi(Z): Normal curve integral from -inf to Z [VERIFIED]
- Z: (c_1 * n_{sr} + c_2) / sqrt(c_3 * n_{sr}^2 + c_4 * n_{sr}) [VERIFIED]

### Asymptotic performance in a differentiated environment
```latex
P_{r\infty} = P_{g\infty} = [1 - (1 - P_a)^{N_e}] \times \phi\left(\frac{c_1}{\sqrt{c_3}}\right)
```
**Variables:**
- P_a: Expected proportion of A-units activated by a stimulus [VERIFIED]
- N_e: Number of effective A-units in each source-set [VERIFIED]
- c_1, c_3: Coefficients depending on perceptron parameters and stimulus environment [VERIFIED]

## Architecture / Algorithm
Consists of a sensory retina (S-points), a projection area of association cells (A1) with spatially constrained focalized origin points [VERIFIED], an association area (AII) with random connections from A1 [VERIFIED], and response units (R-units) with feedback connections (either excitatory to own source-set or inhibitory to complement) [VERIFIED]. Uses a fixed threshold model and value dynamics (alpha, beta, or gamma systems) where active units gain value [VERIFIED].
## Dataset
Simulated theoretical environments including an 'ideal environment' of random illumination points and a 'differentiated environment' with simple geometric forms (squares, circles, triangles) [VERIFIED]. Also mentions simulation experiments on an IBM 704 computer [VERIFIED].
## Metrics to Reproduce
| Metric | Value | Tag |
|--------|-------|-----|
| Asymptotic generalization probability (N_e = 500) | 0.998 | [VERIFIED] |
| Asymptotic generalization probability (N_e = 200) | 0.964 | [VERIFIED] |
| Asymptotic generalization probability (N_e = 100) | 0.887 | [VERIFIED] |

## Hyperparameters
| Parameter | Value | Tag |
|-----------|-------|-----|
| x (excitatory connections per A-unit) | Variable / Specified in experiments | [VERIFIED] |
| y (inhibitory connections per A-unit) | Variable / Specified in experiments | [VERIFIED] |
| theta (A-unit threshold) | Variable / Specified in experiments | [VERIFIED] |
| omega (proportion of R-units connected) | Variable / Specified in experiments | [VERIFIED] |
| N_A (number of A-units) | Variable / Specified in experiments | [VERIFIED] |
| N_R (number of R-units) | Variable / Specified in experiments | [VERIFIED] |
| N_s (number of sensory units) | Variable / Specified in experiments | [VERIFIED] |

## ⚠️ Implementation Pitfalls
Exact initial value distribution parameters if non-uniform are not fully specified [INFERRED]. Precise mathematical distribution parameters for the random variable n_{sr} when not fixed are implicit [INFERRED]. Exact physical retinal dimensions and coordinates for specific geometric shapes used in empirical simulations require approximation [INFERRED].
---
**Author:** Abdelilah Belyagoubi  
**GitHub:** https://github.com/BELYAGOUBIABDELILAH/  
**LinkedIn:** https://www.linkedin.com/in/belyagoubi/  
**Email:** belyagoubiabdillah@gmail.com
