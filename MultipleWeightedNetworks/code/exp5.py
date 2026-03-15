import os
import numpy as np
from math import sqrt, log
import generator as g
import utils as u
import lowRank as lr
from scipy.linalg import sqrtm
import sys
import matplotlib.pyplot as plt


def improved_eigvec(U):
    Uhat = np.zeros_like(U)
    U = np.real(U)
    UUl = np.sum(U**2, axis=0, keepdims=True)  # shape (1, r)
    Uhat = np.sign(U) * np.minimum(np.sqrt(np.abs(U**2 / UUl)), 1)
    return Uhat
    
def asymm_arrange(M1, M2):
    M = M2
    i_lower = np.tril_indices_from(M1, k=-1)
    M[i_lower] = M1[i_lower]
    return M

def get_Uhat_Mhat_util(eigvals_r, U, M1, M2):
    evs_rinv = np.diag(1/eigvals_r)
    evs_r = np.diag(eigvals_r)
    G = np.linalg.inv(evs_rinv @ U.T @ M1 @ M2 @ U @ evs_rinv)
    Gsymm = (G + G.T) / 2
    Psihat = sqrtm(Gsymm)
    Uhat = U @ Psihat
    Mhat = Uhat @ evs_r @ Uhat.T
    return Uhat, Mhat

def get_Uhat_Mhat(M11, M12, M21, M22, r):
    M = asymm_arrange(M11, M12)
    _, U, eigvals_r = lr.top_r_low_rank_asymmetric(M, r)
    Uhat, Mhat = get_Uhat_Mhat_util(eigvals_r, U, M21, M22)
    
    return Uhat, Mhat

def get_Uhat_Mhat_base(M11, M12, M21, M22, r):
    M1 = asymm_arrange(M11, M12)
    M2 = asymm_arrange(M21, M22)
    M = (M1 + M2) / 2
    del M1, M2
    
    U, eigvals_r = lr.top_r_low_rank_asymmetric_right(M, r)
    evs_r = np.diag(eigvals_r)
    Uhat = improved_eigvec(U)
    Mhat = Uhat @ evs_r @ Uhat.T
    return Uhat, Mhat

def exp5(
        n:int, mu:float, mu_rate:str, 
        lambdamin:float, lambdamin_rate:str,
        r:int = 3,
    ):
    
    results = {}
    
    delta = log(n)
    delta_rate = r"$\log(n)$"
    
    evs = delta * np.arange(r) + lambdamin
        
    Mstar, Ustar = g.generate_low_rank_coherent_signal(n, r, eigenvalues=evs, mu=mu)
    M11 = Mstar + g.symmetric_gaussian_noise_homo(n)
    M12 = Mstar + g.symmetric_gaussian_noise_homo(n)
    M21 = Mstar + g.symmetric_gaussian_noise_homo(n)
    M22 = Mstar + g.symmetric_gaussian_noise_homo(n)
    
    Uhat, Mhat = get_Uhat_Mhat(M11, M12, M21, M22, r)
    
    # Gamma, _, Rt = np.linalg.svd(U.T @ Ustar, full_matrices=False)
    # O = Gamma @ Rt
    
    results["Uhat_error"] = u.tti_approx(Uhat, Ustar)
    results["Mhat_error"] = u.max_abs(Mhat - Mstar)
    
    Uhat, Mhat = get_Uhat_Mhat_base(M11, M12, M21, M22, r)
    results["Ubase_error"] = u.tti_approx(Uhat, Ustar)
    results["Mbase_error"] = u.max_abs(Mhat - Mstar)

    Mhat, Uhat, _ = lr.top_r_low_rank_symmetric((M11+M12+M21+M22)/4, r)
    results["Uspec_error"] = u.tti_approx(Uhat, Ustar)
    results["Mspec_error"] = u.max_abs(Mhat - Mstar)
    
    results["n"] = n
    results["mu"] = mu
    results["mu_rate"] = mu_rate
    results["lambdamin"] = lambdamin
    results["lambdamin_rate"] = lambdamin_rate
    results["delta"] = delta
    results["delta_rate"] = delta_rate
    results["r"] = r
    
    return results


def run_exp5_sweep_mu1(
    n_min: int = 4000,
    n_max: int = 10000,
    n_step: int = 1000,
    n_repeat: int = 10,
    mu: float = 2.0,
    mu_rate: str = r"$2$",
    lambdamin_coef: float = 2.0,
    lambdamin_rate: str = r"$2\sqrt{n}$",
    r: int = 3,
):
    """
    Run exp5 for n = n_min, n_min+n_step, ..., n_max, with n_repeat runs per n.
    Plot mean Uhat, Ubase, Uspec estimation errors (with std error bars).
    Default: mu=2, smallest eigenvalue 2*sqrt(n), n_repeat=10.
    """
    ns = list(range(n_min, n_max + 1, n_step))

    # Collect all runs: for each n, list of results
    runs_per_n = {n: [] for n in ns}
    for n in ns:
        lambdamin = lambdamin_coef * sqrt(n)
        for _ in range(n_repeat):
            res = exp5(n, mu, mu_rate, lambdamin, lambdamin_rate, r=r)
            runs_per_n[n].append(res)

    # Aggregate: mean and std per n
    uhat_mean = np.array([np.mean([r["Uhat_error"] for r in runs_per_n[n]]) for n in ns])
    uhat_std = np.array([np.std([r["Uhat_error"] for r in runs_per_n[n]]) for n in ns])
    ubase_mean = np.array([np.mean([r["Ubase_error"] for r in runs_per_n[n]]) for n in ns])
    ubase_std = np.array([np.std([r["Ubase_error"] for r in runs_per_n[n]]) for n in ns])
    uspec_mean = np.array([np.mean([r["Uspec_error"] for r in runs_per_n[n]]) for n in ns])
    uspec_std = np.array([np.std([r["Uspec_error"] for r in runs_per_n[n]]) for n in ns])

    for i, n in enumerate(ns):
        print(
            f"n={n} (mean over {n_repeat} runs): "
            f"Uhat={uhat_mean[i]:.6f}±{uhat_std[i]:.6f}, "
            f"Ubase={ubase_mean[i]:.6f}±{ubase_std[i]:.6f}, "
            f"Uspec={uspec_mean[i]:.6f}±{uspec_std[i]:.6f}"
        )

    # Plot comparison of U estimation errors (mean ± std)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.errorbar(
        ns, uhat_mean, yerr=uhat_std,
        fmt="o-", label="Uhat", color="C0", linewidth=2, markersize=8, capsize=4,
    )
    ax.errorbar(
        ns, ubase_mean, yerr=ubase_std,
        fmt="s-", label="Ubase", color="C1", linewidth=2, markersize=8, capsize=4,
    )
    ax.errorbar(
        ns, uspec_mean, yerr=uspec_std,
        fmt="^-", label="Uspec", color="C2", linewidth=2, markersize=8, capsize=4,
    )
    ax.set_xlabel("n", fontsize=12)
    ax.set_ylabel("Estimation error (TTI)", fontsize=12)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title(r"U estimation error comparison ($\mu={}$, ".format(mu) + lambdamin_rate + f", {n_repeat} runs)", fontsize=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3, which="both")
    ax.set_xticks(ns)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("exp5_U_error_comparison.png", dpi=150)
    plt.show()

    summary = {
        "ns": ns,
        "n_repeat": n_repeat,
        "uhat_mean": uhat_mean,
        "uhat_std": uhat_std,
        "ubase_mean": ubase_mean,
        "ubase_std": ubase_std,
        "uspec_mean": uspec_mean,
        "uspec_std": uspec_std,
        "runs_per_n": runs_per_n,
    }
    return summary


if __name__ == "__main__":
    if len(sys.argv) >= 5:
        n = int(sys.argv[1])
        mu = float(sys.argv[2])
        mu_rate = str(sys.argv[3])
        lambdamin = float(sys.argv[4])
        lambdamin_rate = str(sys.argv[5])
        result = exp5(n, mu, mu_rate, lambdamin, lambdamin_rate)
        print(result)
    else:
        # Run sweep with mu=2, lambdamin=2*sqrt(n), n from 4000 to 10000 step 1000, and plot
        run_exp5_sweep_mu1(n_min=4000, n_max=10000, n_step=1000)