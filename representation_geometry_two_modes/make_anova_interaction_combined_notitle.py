import sys
from pathlib import Path

import matplotlib.pyplot as plt


MINI_ICL_ROOT = Path("/home/hao/LLM/mini-ICL")
sys.path.insert(0, str(MINI_ICL_ROOT / "src"))
sys.path.insert(0, str(MINI_ICL_ROOT))

from icl.utils.plot_config import apply_paper_style
from icl.utils.separability import (  # noqa: E402
    plot_ancova_interaction_on_ax,
    plot_anova_interaction_on_ax,
)
from icl.utils.unified_interface import get_exp_name  # noqa: E402


FIG_DIR = Path(__file__).resolve().parent / "Figs"
OUTPUT = FIG_DIR / "anova_interaction_combined_notitle.png"


def _compute_coin(vocab_size: int = 6):
    from icl.coin.analysis import plot_anova_separability_coin

    exp_name = get_exp_name("coin", -1, vocab_size=vocab_size)
    out = plot_anova_separability_coin(
        exp_name,
        layers=range(6),
        batch_size=1024,
        log_x=False,
        show=False,
        print_summary=False,
        extraction_point="post_mlp",
    )
    plt.close("all")
    return out["anova_results"]


def _compute_latent():
    from icl.latent_markov.analysis import plot_anova_separability_latent

    exp_name = get_exp_name("latent", -1, total_steps=30_000, warmup_steps=15_000)
    out = plot_anova_separability_latent(
        exp_name,
        layers=range(6),
        batch_size=1024,
        log_x=False,
        show=False,
        print_summary=False,
        extraction_point="post_mlp",
    )
    plt.close("all")
    return out["anova_results"]


def _compute_linear():
    from icl.linear.analysis import plot_ancova_separability_linear

    exp_name = get_exp_name(
        "linear",
        -1,
        n_layer=16,
        total_steps=30_000,
        warmup_steps=15_000,
        batch_size=256,
        max_grad_norm=1.0,
    )
    out = plot_ancova_separability_linear(
        exp_name,
        layers=range(4, 16, 2),
        n_minor=0,
        batch_size=1024,
        log_x=False,
        show=False,
        print_summary=False,
        extraction_point="post_mlp",
    )
    plt.close("all")
    return out["ancova_results"]


def main() -> None:
    apply_paper_style()

    coin_results = _compute_coin()
    linear_results = _compute_linear()
    latent_results = _compute_latent()

    fig, axes = plt.subplots(1, 3, figsize=(12, 3.2), sharey=False)
    plot_anova_interaction_on_ax(axes[0], coin_results, log_x=False, show_ylabel=True)
    plot_ancova_interaction_on_ax(axes[1], linear_results, log_x=False, show_ylabel=False)
    plot_anova_interaction_on_ax(axes[2], latent_results, log_x=False, show_ylabel=False)

    fig.tight_layout(w_pad=1.0)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
