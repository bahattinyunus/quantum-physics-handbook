"""
1D Time-Dependent Schrödinger Equation (TDSE) via Split-Step Fourier Method.

Implements second-order Strang splitting:
    psi(t + dt) = exp(-i V dt / 2hbar) F^-1[ exp(-i hbar k^2 dt / 2m) F[ exp(-i V dt / 2hbar) psi(t) ] ]
which is unitary (conserves total probability norm to machine precision) and
captures wave-packet dispersion and Ehrenfest classical trajectories.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
import numpy as np
from scipy.integrate import trapezoid


def gaussian_wave_packet(
    x: np.ndarray, x0: float = 0.0, sigma: float = 1.0, k0: float = 0.0
) -> np.ndarray:
    """
    Construct a normalized 1D Gaussian wave packet with initial center `x0`,
    standard deviation `sigma` of |psi|^2, and mean wavenumber `k0`.
    """
    x = np.asarray(x, dtype=float)
    prefactor = (1.0 / (2.0 * np.pi * sigma**2)) ** 0.25
    psi = prefactor * np.exp(-((x - x0) ** 2) / (4.0 * sigma**2) + 1j * k0 * (x - x0))
    norm = np.sqrt(trapezoid(np.abs(psi) ** 2, x))
    return psi / norm


def compute_observables(
    x: np.ndarray, psi: np.ndarray, hbar: float = 1.0
) -> dict[str, float]:
    """
    Compute norm, position expectation <x>, position std sigma_x,
    momentum expectation <p>, momentum std sigma_p, and uncertainty product.
    """
    dx = float(x[1] - x[0])
    N = len(x)
    prob = np.abs(psi) ** 2
    norm = float(trapezoid(prob, x))

    mean_x = float(trapezoid(x * prob, x))
    mean_x2 = float(trapezoid((x**2) * prob, x))
    sigma_x = float(np.sqrt(max(mean_x2 - mean_x**2, 0.0)))

    # Momentum observables via discrete Fourier transform on periodic grid
    k = 2.0 * np.pi * np.fft.fftfreq(N, d=dx)
    psi_k = np.fft.fft(psi)
    weight_k = np.abs(psi_k) ** 2
    total_k = float(np.sum(weight_k))
    if total_k > 0:
        p_vals = hbar * k
        mean_p = float(np.sum(p_vals * weight_k) / total_k)
        mean_p2 = float(np.sum((p_vals**2) * weight_k) / total_k)
        sigma_p = float(np.sqrt(max(mean_p2 - mean_p**2, 0.0)))
    else:
        mean_p = 0.0
        sigma_p = 0.0

    return {
        "norm": norm,
        "mean_x": mean_x,
        "sigma_x": sigma_x,
        "mean_p": mean_p,
        "sigma_p": sigma_p,
        "uncertainty": sigma_x * sigma_p,
    }


def split_step_fourier_1d(
    x: np.ndarray,
    psi0: np.ndarray,
    V: np.ndarray,
    dt: float,
    steps: int,
    hbar: float = 1.0,
    m: float = 1.0,
    save_every: int = 1,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Evolve 1D wavefunction `psi0` under potential `V(x)` using Split-Step Fourier.

    Parameters
    ----------
    x : np.ndarray
        Uniform spatial grid of length N.
    psi0 : np.ndarray
        Initial complex wavefunction of length N.
    V : np.ndarray
        Potential energy array V(x) of length N.
    dt : float
        Time step size.
    steps : int
        Total number of time steps.
    hbar : float, optional
        Reduced Planck constant (default 1.0).
    m : float, optional
        Particle mass (default 1.0).
    save_every : int, optional
        Stride for storing snapshots.

    Returns
    -------
    times : np.ndarray
        Recorded simulation times including t = 0.
    snapshots : np.ndarray
        Complex wavefunctions at recorded times, shape (len(times), N).
    """
    x = np.asarray(x, dtype=float)
    psi = np.asarray(psi0, dtype=np.complex128).copy()
    V = np.asarray(V, dtype=float)
    dx = float(x[1] - x[0])
    N = len(x)

    k = 2.0 * np.pi * np.fft.fftfreq(N, d=dx)
    half_V_phase = np.exp(-0.5j * V * dt / hbar)
    kinetic_phase = np.exp(-0.5j * hbar * (k**2) * dt / m)

    times_list = [0.0]
    snaps_list = [psi.copy()]

    for step in range(1, steps + 1):
        psi *= half_V_phase
        psi_k = np.fft.fft(psi)
        psi_k *= kinetic_phase
        psi = np.fft.ifft(psi_k)
        psi *= half_V_phase

        if step % save_every == 0 or step == steps:
            times_list.append(step * dt)
            snaps_list.append(psi.copy())

    return np.array(times_list), np.array(snaps_list)


def analytical_free_packet_width(
    sigma0: float, t: np.ndarray | float, hbar: float = 1.0, m: float = 1.0
) -> np.ndarray | float:
    """Analytical width sigma_x(t) = sigma0 * sqrt(1 + (hbar*t / (2*m*sigma0^2))^2)."""
    return sigma0 * np.sqrt(1.0 + (hbar * t / (2.0 * m * sigma0**2)) ** 2)


def plot_wavepacket_evolution(
    x: np.ndarray,
    times: np.ndarray,
    snapshots: np.ndarray,
    V: np.ndarray,
    title: str,
    save_path: str | Path | None = None,
):
    """Plot spacetime probability density heatmap and final snapshot observables."""
    import matplotlib.pyplot as plt

    prob_map = np.abs(snapshots) ** 2
    mean_x_traj = np.array([trapezoid(x * p, x) for p in prob_map])

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle(title, fontsize=13, fontweight="bold")

    extent = [float(x[0]), float(x[-1]), float(times[0]), float(times[-1])]
    im = axes[0].imshow(
        prob_map,
        aspect="auto",
        origin="lower",
        extent=extent,
        cmap="viridis",
    )
    axes[0].plot(mean_x_traj, times, "w--", lw=1.5, label="$\\langle x(t) \\rangle$")
    axes[0].set_title("Uzay-Zaman Olasılık Yoğunluğu $|\\Psi(x, t)|^2$")
    axes[0].set_xlabel("Konum $x$")
    axes[0].set_ylabel("Zaman $t$")
    axes[0].legend(loc="upper right")
    fig.colorbar(im, ax=axes[0], label="$|\\Psi|^2$")

    sample_indices = np.linspace(0, len(times) - 1, 4, dtype=int)
    for idx in sample_indices:
        axes[1].plot(x, prob_map[idx], lw=1.6, label=f"$t = {times[idx]:.2f}$")
    if np.max(np.abs(V)) > 0:
        v_scaled = V / np.max(np.abs(V)) * 0.5 * np.max(prob_map)
        axes[1].plot(x, v_scaled, "k:", lw=1.2, label="$V(x)$ (ölçekli)")
    axes[1].set_title("Seçili Zamanlarda Dalga Paketi Profili")
    axes[1].set_xlabel("Konum $x$")
    axes[1].set_ylabel("$|\\Psi(x, t)|^2$")
    axes[1].grid(alpha=0.25)
    axes[1].legend(fontsize=8)

    plt.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="1D TDSE Split-Step Fourier Simulation")
    parser.add_argument(
        "--mode",
        choices=["free", "harmonic"],
        default="free",
        help="Simulate free wave-packet dispersion or harmonic oscillator Ehrenfest motion.",
    )
    parser.add_argument("--no-show", action="store_true", help="Run without opening GUI window.")
    parser.add_argument("--save", type=str, default=None, help="Optional output PNG path.")
    args = parser.parse_args(argv)

    if args.no_show:
        matplotlib.use("Agg")

    x = np.linspace(-25.0, 25.0, 1024)
    hbar, m = 1.0, 1.0

    if args.mode == "free":
        sigma0, x0, k0 = 1.0, -5.0, 2.5
        psi0 = gaussian_wave_packet(x, x0=x0, sigma=sigma0, k0=k0)
        V = np.zeros_like(x)
        dt, steps, save_every = 0.01, 400, 10
        times, snaps = split_step_fourier_1d(x, psi0, V, dt, steps, hbar=hbar, m=m, save_every=save_every)

        obs0 = compute_observables(x, snaps[0], hbar=hbar)
        obsf = compute_observables(x, snaps[-1], hbar=hbar)
        t_final = float(times[-1])
        sigma_exact = float(analytical_free_packet_width(sigma0, t_final, hbar=hbar, m=m))
        x_exact = x0 + (hbar * k0 / m) * t_final

        print("=== Serbest Dalga Paketi Dispersiyonu ===")
        print(f"Norm t=0: {obs0['norm']:.8f} | Norm t={t_final:.2f}: {obsf['norm']:.8f}")
        print(f"<x(t)> num={obsf['mean_x']:.5f} | exact={x_exact:.5f}")
        print(f"sigma_x(t) num={obsf['sigma_x']:.5f} | exact={sigma_exact:.5f}")
        print(f"Heisenberg sigma_x*sigma_p(t): {obsf['uncertainty']:.5f} (>= 0.50000)")
        title = "Serbest Gauss Dalga Paketi Dispersiyonu (Split-Step Fourier)"
    else:
        omega, x0, sigma0 = 1.0, 3.0, 1.0 / np.sqrt(2.0)
        psi0 = gaussian_wave_packet(x, x0=x0, sigma=sigma0, k0=0.0)
        V = 0.5 * m * (omega**2) * (x**2)
        dt, steps, save_every = 0.005, 1000, 20
        times, snaps = split_step_fourier_1d(x, psi0, V, dt, steps, hbar=hbar, m=m, save_every=save_every)

        obs0 = compute_observables(x, snaps[0], hbar=hbar)
        obsf = compute_observables(x, snaps[-1], hbar=hbar)
        t_final = float(times[-1])
        x_ehrenfest = x0 * np.cos(omega * t_final)
        p_ehrenfest = -m * omega * x0 * np.sin(omega * t_final)

        print("=== Harmonik Osilatörde Ehrenfest Teoremi ===")
        print(f"Norm t=0: {obs0['norm']:.8f} | Norm t={t_final:.2f}: {obsf['norm']:.8f}")
        print(f"<x(t)> num={obsf['mean_x']:.5f} | classical={x_ehrenfest:.5f}")
        print(f"<p(t)> num={obsf['mean_p']:.5f} | classical={p_ehrenfest:.5f}")
        print(f"Heisenberg sigma_x*sigma_p(t): {obsf['uncertainty']:.5f} (>= 0.50000)")
        title = "Harmonik Osilatörde Koherent Paket ve Ehrenfest Teoremi"

    fig = plot_wavepacket_evolution(x, times, snaps, V, title=title, save_path=args.save)
    if not args.no_show:
        import matplotlib.pyplot as plt

        plt.show()
    else:
        import matplotlib.pyplot as plt

        plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
