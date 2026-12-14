"""
1D Time-Independent Schrödinger Equation (TISE) Solver via Finite Differences.

Discretizes the 1D Hamiltonian H = -hbar^2/(2m) d^2/dx^2 + V(x) on a uniform
grid with Dirichlet boundary conditions (psi = 0 outside the grid) into a
symmetric tridiagonal matrix and computes the lowest energy eigenstates.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
import numpy as np
from scipy.integrate import trapezoid
from scipy.linalg import eigh_tridiagonal


def solve_tise_1d(
    x: np.ndarray,
    V: np.ndarray,
    hbar: float = 1.0,
    m: float = 1.0,
    num_states: int = 5,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Solve the 1D Time-Independent Schrödinger Equation H psi = E psi.

    Uses second-order central finite differences on a uniform spatial grid `x`
    with implicit Dirichlet boundary conditions at the grid endpoints.

    Parameters
    ----------
    x : np.ndarray
        Uniform 1D spatial grid of shape (N,).
    V : np.ndarray
        Potential energy values V(x) of shape (N,).
    hbar : float, optional
        Reduced Planck constant (default 1.0 in atomic/natural units).
    m : float, optional
        Particle mass (default 1.0).
    num_states : int, optional
        Number of lowest eigenstates to compute.

    Returns
    -------
    eigenvalues : np.ndarray
        Sorted lowest `num_states` energy eigenvalues of shape (num_states,).
    eigenvectors : np.ndarray
        Normalized eigenstates of shape (N, num_states), where column `i`
        satisfies integral(|psi_i(x)|^2 dx) = 1.
    """
    x = np.asarray(x, dtype=float)
    V = np.asarray(V, dtype=float)
    if x.ndim != 1 or V.shape != x.shape:
        raise ValueError("x and V must be 1D arrays of identical shape.")
    if len(x) < 3:
        raise ValueError("Grid must contain at least 3 points.")
    if num_states < 1 or num_states > len(x):
        raise ValueError("num_states must satisfy 1 <= num_states <= len(x).")

    dx = float(x[1] - x[0])
    if dx <= 0 or not np.allclose(np.diff(x), dx, rtol=1e-5, atol=1e-10):
        raise ValueError("x must be strictly increasing and uniformly spaced.")

    N = len(x)
    t = hbar**2 / (2.0 * m * dx**2)

    diagonal = 2.0 * t + V
    off_diagonal = -t * np.ones(N - 1)

    eigenvalues, eigenvectors = eigh_tridiagonal(
        diagonal, off_diagonal, select="i", select_range=(0, num_states - 1)
    )

    for i in range(num_states):
        norm = np.sqrt(trapezoid(np.abs(eigenvectors[:, i]) ** 2, x))
        if norm > 0:
            eigenvectors[:, i] /= norm

    return eigenvalues, eigenvectors


def infinite_well_potential(x: np.ndarray) -> np.ndarray:
    """Zero potential inside a box bounded by the grid endpoints."""
    return np.zeros_like(x, dtype=float)


def harmonic_oscillator_potential(
    x: np.ndarray, m: float = 1.0, omega: float = 1.0
) -> np.ndarray:
    """1D quantum harmonic oscillator potential V(x) = 0.5 * m * omega^2 * x^2."""
    return 0.5 * m * (omega**2) * (x**2)


def finite_well_potential(
    x: np.ndarray, width: float = 4.0, depth: float = 10.0
) -> np.ndarray:
    """Symmetric finite square well of total `width` and barrier height `depth`."""
    return np.where(np.abs(x) <= width / 2.0, 0.0, float(depth))


def double_well_potential(
    x: np.ndarray, a: float = 1.5, barrier: float = 4.0
) -> np.ndarray:
    """Symmetric quartic double well V(x) = barrier * ((x/a)^2 - 1)^2."""
    return float(barrier) * (((x / a) ** 2) - 1.0) ** 2


def analytical_infinite_well_energies(
    n_max: int, length: float, hbar: float = 1.0, m: float = 1.0
) -> np.ndarray:
    """Analytical eigenvalues E_n = (n * pi * hbar)^2 / (2 * m * L^2)."""
    n = np.arange(1, n_max + 1, dtype=float)
    return (n**2 * np.pi**2 * hbar**2) / (2.0 * m * length**2)


def analytical_harmonic_energies(
    n_max: int, hbar: float = 1.0, omega: float = 1.0
) -> np.ndarray:
    """Analytical harmonic oscillator eigenvalues E_n = hbar * omega * (n + 0.5)."""
    n = np.arange(n_max, dtype=float)
    return hbar * omega * (n + 0.5)


def plot_eigenstates(
    x: np.ndarray,
    V: np.ndarray,
    energies: np.ndarray,
    states: np.ndarray,
    title: str,
    save_path: str | Path | None = None,
):
    """Plot potential V(x) and energy-shifted eigenstates psi_n(x) and |psi_n(x)|^2."""
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5), sharex=True)
    fig.suptitle(title, fontsize=13, fontweight="bold")

    # Determine a clean visual scale factor based on energy spacing
    if len(energies) > 1:
        scale = 0.45 * np.min(np.diff(energies))
        scale = max(scale, 0.25)
    else:
        scale = 0.5

    max_plot_y = energies[-1] + 2.0 * scale

    for ax_idx, (ax, mode_label) in enumerate(
        zip(axes, ["Dalga Fonksiyonu $\\psi_n(x)$", "Olasılık Yoğunluğu $|\\psi_n(x)|^2$"])
    ):
        ax.plot(x, np.clip(V, None, max_plot_y * 1.15), "k-", lw=1.8, label="$V(x)$")
        for i, E in enumerate(energies):
            ax.axhline(E, color="gray", ls="--", lw=0.7, alpha=0.6)
            curve = states[:, i] if ax_idx == 0 else np.abs(states[:, i]) ** 2
            peak = np.max(np.abs(curve))
            norm_curve = curve / peak if peak > 0 else curve
            ax.plot(x, E + scale * norm_curve, lw=1.6, label=f"$n={i}$ ($E={E:.4f}$)")
            if ax_idx == 1:
                ax.fill_between(x, E, E + scale * norm_curve, alpha=0.22)
        ax.set_title(mode_label)
        ax.set_xlabel("Konum $x$")
        ax.set_ylabel("Enerji / Genlik")
        ax.set_ylim(min(np.min(V), 0.0) - 0.3, max_plot_y)
        ax.grid(alpha=0.25)
        ax.legend(loc="upper right", fontsize=8)

    plt.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig


def _build_problem(potential_name: str, num_states: int):
    """Construct spatial grid, potential, and optional analytical energies."""
    if potential_name == "infinite_well":
        L = 1.0
        # Exclude exact boundary walls x=0 and x=L where psi=0 so effective box width is L
        N = 1000
        dx = L / (N + 1)
        x = np.linspace(dx, L - dx, N)
        V = infinite_well_potential(x)
        exact = analytical_infinite_well_energies(num_states, length=L)
        title = "1D Sonsuz Potansiyel Kuyusu ($L = 1.0$)"
    elif potential_name == "harmonic":
        x = np.linspace(-8.0, 8.0, 1200)
        V = harmonic_oscillator_potential(x, m=1.0, omega=1.0)
        exact = analytical_harmonic_energies(num_states, hbar=1.0, omega=1.0)
        title = "1D Kuantum Harmonik Osilatör ($\\hbar = m = \\omega = 1$)"
    elif potential_name == "finite_well":
        x = np.linspace(-6.0, 6.0, 1200)
        V = finite_well_potential(x, width=3.0, depth=15.0)
        exact = None
        title = "1D Sonlu Potansiyel Kuyusu ($L = 3.0, V_0 = 15.0$)"
    elif potential_name == "double_well":
        x = np.linspace(-5.0, 5.0, 1200)
        V = double_well_potential(x, a=1.4, barrier=5.0)
        exact = None
        title = "1D Çift Kuyu Potansiyeli (Tünelleme Yarılması)"
    else:
        raise ValueError(f"Unknown potential: {potential_name}")
    return x, V, exact, title


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="1D TISE Finite Difference Solver")
    parser.add_argument(
        "--potential",
        choices=["infinite_well", "harmonic", "finite_well", "double_well"],
        default="harmonic",
        help="Potential energy profile to solve.",
    )
    parser.add_argument("--states", type=int, default=5, help="Number of eigenstates.")
    parser.add_argument("--no-show", action="store_true", help="Run without opening GUI window.")
    parser.add_argument("--save", type=str, default=None, help="Optional output PNG path.")
    args = parser.parse_args(argv)

    if args.no_show:
        matplotlib.use("Agg")

    x, V, exact, title = _build_problem(args.potential, args.states)
    energies, states = solve_tise_1d(x, V, num_states=args.states)

    print(f"=== {title} ===")
    for i, E_num in enumerate(energies):
        norm_check = trapezoid(np.abs(states[:, i]) ** 2, x)
        if exact is not None:
            rel_err = abs(E_num - exact[i]) / exact[i] * 100.0
            print(
                f"n={i}: E_num={E_num:10.6f} | E_exact={exact[i]:10.6f} "
                f"| rel_err={rel_err:.5f}% | norm={norm_check:.8f}"
            )
        else:
            print(f"n={i}: E_num={E_num:10.6f} | norm={norm_check:.8f}")

    fig = plot_eigenstates(x, V, energies, states, title=title, save_path=args.save)
    if not args.no_show:
        import matplotlib.pyplot as plt

        plt.show()
    else:
        import matplotlib.pyplot as plt

        plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
