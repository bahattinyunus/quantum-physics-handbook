"""
Quantum Tunneling Through a 1D Rectangular Potential Barrier.

Combines:
  1. Overflow-safe analytical transmission T(E) and WKB approximation across
     tunneling (E < V0), critical (E = V0), and above-barrier resonance (E > V0) regimes.
  2. Time-dependent Split-Step Fourier wave-packet scattering against a barrier,
     extracting numerical transmission T_num and reflection R_num probabilities.
"""

from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

import matplotlib
import numpy as np
from scipy.integrate import trapezoid

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

_tdse = importlib.import_module("simulations.02_tdse_split_step_fourier")


def rectangular_barrier(
    x: np.ndarray, center: float = 0.0, width: float = 2.0, height: float = 5.0
) -> np.ndarray:
    """Create a 1D rectangular barrier V(x) = height inside |x - center| <= width/2."""
    x = np.asarray(x, dtype=float)
    return np.where(np.abs(x - center) <= width / 2.0, float(height), 0.0)


def analytical_barrier_transmission(
    E: np.ndarray | float,
    V0: float,
    a: float,
    m: float = 1.0,
    hbar: float = 1.0,
) -> np.ndarray:
    """
    Exact transmission probability T(E) through a rectangular barrier of height V0
    and width a, vectorized and overflow-safe for large kappa * a.
    """
    E_arr = np.atleast_1d(np.asarray(E, dtype=float))
    T = np.zeros_like(E_arr, dtype=float)

    for idx, energy in enumerate(E_arr):
        if energy <= 0.0:
            T[idx] = 0.0
        elif np.isclose(energy, V0, rtol=1e-12, atol=1e-14):
            T[idx] = 1.0 / (1.0 + (m * V0 * a**2) / (2.0 * hbar**2))
        elif energy < V0:
            kappa = np.sqrt(2.0 * m * (V0 - energy)) / hbar
            ka = kappa * a
            if ka > 300.0:
                # Overflow-safe asymptotic form: T ~ 16 E (V0 - E) / V0^2 * exp(-2 ka)
                T[idx] = (16.0 * energy * (V0 - energy) / (V0**2)) * np.exp(-2.0 * ka)
            else:
                denom = 1.0 + (V0**2 / (4.0 * energy * (V0 - energy))) * (np.sinh(ka) ** 2)
                T[idx] = 1.0 / denom
        else:
            q = np.sqrt(2.0 * m * (energy - V0)) / hbar
            denom = 1.0 + (V0**2 / (4.0 * energy * (energy - V0))) * (np.sin(q * a) ** 2)
            T[idx] = 1.0 / denom

    return T if np.ndim(E) > 0 else float(T[0])


def wkb_transmission(
    E: np.ndarray | float,
    V0: float,
    a: float,
    m: float = 1.0,
    hbar: float = 1.0,
) -> np.ndarray | float:
    """WKB tunneling approximation T_WKB = exp(-2 * kappa * a) for E < V0."""
    E_arr = np.atleast_1d(np.asarray(E, dtype=float))
    T = np.ones_like(E_arr, dtype=float)
    mask = (E_arr > 0.0) & (E_arr < V0)
    kappa = np.sqrt(2.0 * m * (V0 - E_arr[mask])) / hbar
    T[mask] = np.exp(-2.0 * kappa * a)
    T[E_arr <= 0.0] = 0.0
    return T if np.ndim(E) > 0 else float(T[0])


def simulate_barrier_tunneling(
    energy_ratio: float = 0.75,
    V0: float = 6.0,
    barrier_width: float = 1.2,
    hbar: float = 1.0,
    m: float = 1.0,
) -> dict[str, object]:
    """
    Scatter a Gaussian wave packet with mean energy E0 = energy_ratio * V0
    against a rectangular barrier centered at x = 0.
    """
    x = np.linspace(-60.0, 60.0, 2048)
    V = rectangular_barrier(x, center=0.0, width=barrier_width, height=V0)

    E0 = float(energy_ratio) * V0
    k0 = np.sqrt(2.0 * m * E0) / hbar
    x0 = -18.0
    sigma0 = 2.0
    psi0 = _tdse.gaussian_wave_packet(x, x0=x0, sigma=sigma0, k0=k0)

    # Propagate long enough for incident packet to interact and separate cleanly
    v_group = hbar * k0 / m
    total_time = 36.0 / max(v_group, 0.5)
    dt = 0.005
    steps = max(int(np.ceil(total_time / dt)), 400)
    save_every = max(steps // 120, 1)

    times, snapshots = _tdse.split_step_fourier_1d(
        x, psi0, V, dt=dt, steps=steps, hbar=hbar, m=m, save_every=save_every
    )

    psi_final = snapshots[-1]
    prob_final = np.abs(psi_final) ** 2
    left_mask = x < -barrier_width / 2.0
    right_mask = x > barrier_width / 2.0

    R_num = float(trapezoid(prob_final[left_mask], x[left_mask]))
    T_num = float(trapezoid(prob_final[right_mask], x[right_mask]))
    norm_final = float(trapezoid(prob_final, x))
    T_exact_mono = float(analytical_barrier_transmission(E0, V0=V0, a=barrier_width, m=m, hbar=hbar))

    return {
        "x": x,
        "V": V,
        "times": times,
        "snapshots": snapshots,
        "E0": E0,
        "V0": V0,
        "barrier_width": barrier_width,
        "R_num": R_num,
        "T_num": T_num,
        "norm_final": norm_final,
        "T_exact_mono": T_exact_mono,
    }


def plot_tunneling_results(result: dict[str, object], save_path: str | Path | None = None):
    """Plot final scattered wave packet + analytical T(E) vs energy curve."""
    import matplotlib.pyplot as plt

    x = result["x"]
    V = result["V"]
    snapshots = result["snapshots"]
    V0 = float(result["V0"])
    a = float(result["barrier_width"])
    E0 = float(result["E0"])

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle("Kuantum Tünelleme ve Dikdörtgen Bariyer Geçiş Analizi", fontsize=13, fontweight="bold")

    prob0 = np.abs(snapshots[0]) ** 2
    probf = np.abs(snapshots[-1]) ** 2
    scale_v = 0.8 * max(np.max(prob0), np.max(probf)) / max(V0, 1e-12)

    axes[0].plot(x, prob0, "b--", lw=1.3, label="$t=0$ (Gelen Paket)")
    axes[0].plot(x, probf, "r-", lw=1.7, label=f"Son Durum ($R={result['R_num']:.3f}, T={result['T_num']:.3f}$)")
    axes[0].fill_between(x, 0, V * scale_v, color="gray", alpha=0.35, label="Bariyer $V(x)$")
    axes[0].set_xlim(-35, 35)
    axes[0].set_title(f"Dalga Paketi Saçılması ($E_0/V_0 = {E0 / V0:.2f}$)")
    axes[0].set_xlabel("Konum $x$")
    axes[0].set_ylabel("$|\\Psi(x, t)|^2$")
    axes[0].grid(alpha=0.25)
    axes[0].legend(fontsize=8)

    energies = np.linspace(0.05 * V0, 2.5 * V0, 400)
    T_exact = analytical_barrier_transmission(energies, V0=V0, a=a)
    T_wkb = wkb_transmission(energies, V0=V0, a=a)

    axes[1].plot(energies / V0, T_exact, "k-", lw=1.8, label="Tam Analitik $T(E)$")
    axes[1].plot(energies / V0, T_wkb, "g--", lw=1.4, label="WKB Yaklaşımı ($E < V_0$)")
    axes[1].axvline(1.0, color="gray", ls=":", lw=1.2, label="$E = V_0$ Sınırı")
    axes[1].scatter([E0 / V0], [result["T_num"]], color="red", zorder=5, label="Dalga Paketi $T_{\\text{num}}$")
    axes[1].set_title("İletim Katsayısı $T(E)$ ve Bariyer Üstü Rezonanslar")
    axes[1].set_xlabel("Boyutsuz Enerji $E / V_0$")
    axes[1].set_ylabel("İletim Olasılığı $T$")
    axes[1].set_ylim(-0.03, 1.05)
    axes[1].grid(alpha=0.25)
    axes[1].legend(fontsize=8)

    plt.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="1D Quantum Tunneling Simulation")
    parser.add_argument(
        "--energy-ratio",
        type=float,
        default=0.75,
        help="Ratio E0 / V0 for the incident Gaussian wave packet.",
    )
    parser.add_argument("--no-show", action="store_true", help="Run without opening GUI window.")
    parser.add_argument("--save", type=str, default=None, help="Optional output PNG path.")
    args = parser.parse_args(argv)

    if args.no_show:
        matplotlib.use("Agg")

    res = simulate_barrier_tunneling(energy_ratio=args.energy_ratio)
    print("=== Kuantum Tünelleme Simülasyonu ===")
    print(f"E0/V0 = {args.energy_ratio:.3f} (E0={res['E0']:.3f}, V0={res['V0']:.3f}, a={res['barrier_width']:.2f})")
    print(f"R_num = {res['R_num']:.6f} | T_num = {res['T_num']:.6f} | R+T = {res['R_num'] + res['T_num']:.6f}")
    print(f"Norm_final = {res['norm_final']:.8f} | Monokromatik T_exact(E0) = {res['T_exact_mono']:.6f}")

    fig = plot_tunneling_results(res, save_path=args.save)
    if not args.no_show:
        import matplotlib.pyplot as plt

        plt.show()
    else:
        import matplotlib.pyplot as plt

        plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
