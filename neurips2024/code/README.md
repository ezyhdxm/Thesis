# Coherence-free Entrywise Estimation of Eigenvectors in Low-rank Signal-plus-noise Matrix Models

This repository is the official implementation of Coherence-free Entrywise Estimation of Eigenvectors in Low-rank Signal-plus-noise Matrix Models.

## Requirements:

To install requirements:

~~~bash
```setup
pip install -r requirements.txt
```
~~~

## Simulations

To run the rank-one simulation with a particular combination of conditions , run this command:
	```python3 run.py n 1 a noise u_scheme```

To run the rank-r simulation for `r > 1`  with a particular combination of conditions, run this command:
	```python3 run.py n r a noise```

- `n`: matrix dimension.
- `r`: matrix rank, to run the rank the rank-one simulation, set `r=1`. 
- `a`: largest entry magnitude, taking values in the interval `(0,1)`.
- `noise`: noise type, `1` for Gaussian, `2` for Laplacian, and `3` for Rademacher.
- `u_scheme`: scheme to generate the ground truth signal eigenvector, taking binary values in the set `{0,1}`,  `0` for Bernoulli scheme and `1` for Haar scheme. When `r != 1`, `u_scheme` is set to `1` and the user cannot specify it.

### Example 1.

```{python}
>>> python3 run.py 10000 1 0.5 1 1
Infty Estimation Error:
       n  r    a     noise haar Ours.Error Spec.Error
0  10000  1  0.5  Gaussian  Yes     0.0138     0.0278
Estimation Error of the Largest Entry:
       n  r    a     noise haar   loc    U Ours.Est Spec.Est Ours.Error Spec.Error
0  10000  1  0.5  Gaussian  Yes  1307  0.5  -0.4966  -0.4722     0.0034     0.0278
```

### Example 2.

```{python}
>>> python3 run.py 10000 2 0.5 1
Infty Estimation Error:
       n  r    a  k     noise Ours.Error Spec.Error
0  10000  2  0.5  0  Gaussian     0.0088     0.0116
1  10000  2  0.5  1  Gaussian     0.0137     0.0286
Estimation Error of the Largest Entry:
       n  r    a  k     noise   loc       U Ours.Est Spec.Est Ours.Error Spec.Error
0  10000  2  0.5  0  Gaussian  5409  0.5000   0.5014   0.4884     0.0014     0.0116
1  10000  2  0.5  1  Gaussian  8229  0.5000  -0.4969  -0.4714     0.0031     0.0286
Two-to-Infty Estimation Error:
       n  r    a     noise Ours.Error Spec.Error
0  10000  2  0.5  Gaussian     0.0137     0.0286
```



