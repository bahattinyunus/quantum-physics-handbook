"""
Hydrogen Atom Orbitals, Radial Wavefunctions, and Spherical Harmonics.

Computes exact analytical hydrogen eigenstates psi_{n,l,m}(r, theta, phi) using
generalized Laguerre polynomials and SciPy spherical harmonics (supporting both
SciPy >= 1.15 `sph_harm_y` and legacy `sph_harm`), verifies radial normalization,
and visualizes 2D xz-plane probability density slices plus a 3D |Y_2^0|^2 surface.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
import numpy as np
import scipy.special as sp
from scipy.integrate import trapezoid

RYDBERG_EV = 13.605693122994


def spherical_harmonic(
    l: int, m: int, theta: np.ndarray | float, phi: np.ndarray | float
) -> np.ndarray:
    """
    Evaluate complex spherical harmonic Y_l^m(theta, phi).

    Parameters
    ----------
    l : int
        Degree (l >= 0).
    m : int
        Order (-l <= m <= l).
    theta : array_like
        Polar (colatitude) angle in [0, pi].
    phi : array_like
        Azimuthal angle in [0, 2*pi].
    """
    if abs(m) > l or l < 0:
        raise ValueError(f"Invalid quantum numbers (l={l}, m={m}); require l >= 0 and |m| <= l.")

    if hasattr(sp, "sph_harm_y"):
        return sp.sph_harm_y(l, m, theta, phi)
    return sp.sph_harm(m, l, phi, theta)


def radial_wavefunction(
    n: int, l: int, r: np.ndarray | float, a0: float = 1.0
) -> np.ndarray:
    """
    Exact normalized hydrogen radial wavefunction R_{n,l}(r).
    """
    if n < 1 or l < 0 or l >= n:
        raise ValueError(f"Invalid hydrogen quantum numbers (n={n}, l={l}).")

    r_arr = np.asarray(r, dtype=float)
    rho = 2.0 * r_arr / (n * a0)

    prefactor = np.sqrt(
        ((2.0 / (n * a0)) ** 3)
        * float(sp.factorial(n - l - 1, exact=True))
        / (2.0 * n * float(sp.factorial(n + l, exact=True)))
    )
    laguerre = sp.genlaguerre(n - l - 1, 2 * l + 1)(rho)
    return prefactor * np.exp(-rho / 2.0) * (rho**l) * laguerre


def hydrogen_wavefunction(
    n: int,
    l: int,
    m: int,
    r: np.ndarray | float,
    theta: np.ndarray | float,
    phi: np.ndarray | float,
    a0: float = 1.0,
) -> np.ndarray:
    """Full 3D hydrogen eigenstate psi_{n,l,m}(r, theta, phi)."""
    return radial_wavefunction(n, l, r, a0=a0) * spherical_harmonic(l, m, theta, phi)


def hydrogen_energy_ev(n: int) -> float:
    """Hydrogen bound-state energy level E_n = -13.6057 eV / n^2."""
    if n < 1:
        raise ValueError("Principal quantum number n must be >= 1.")
    return -RYDBERG_EV / (n**2)


def verify_radial_normalization(
    n: int, l: int, r_max: float = 80.0, num_points: int = 4000, a0: float = 1.0
) -> float:
    """Numerically verify integral_0^inf r^2 |R_{n,l}(r)|^2 dr == 1."""
    r = np.linspace(0.0, r_max * a0, num_points)
    R = radial_wavefunction(n, l, r, a0=a0)
    return float(trapezoid((r**2) * (np.abs(R) ** 2), r))


def orbital_xz_slice(
    n: int,
    l: int,
    m: int,
    extent: float = 20.0,
    grid_size: int = 200,
    a0: float = 1.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute 2D probability density |psi_{n,l,m}|^2 on the y = 0 (xz) plane.
    """
    coords = np.linspace(-extent, extent, grid_size)
    X, Z = np.meshgrid(coords, coords)
    r = np.sqrt(X**2 + Z**2)
    theta = np.where(r > 0, np.arccos(np.clip(Z / np.maximum(r, 1e-15), -1.0, 1.0)), 0.0)
    phi = np.where(X >= 0, 0.0, np.pi)
    psi = hydrogen_wavefunction(n, l, m, r, theta, phi, a0=a0)
    return X, Z, np.abs(psi) ** 2


def plot_hydrogen_orbitals(save_path: str | Path | None = None):
    """Plot 2D xz-plane orbital slices and a 3D |Y_2^0(theta, phi)|^2 harmonic surface."""
    import matplotlib.pyplot as plt

    orbitals = [(1, 0, 0, "1s"), (2, 0, 0, "2s"), (2, 1, 0, "2p_z"), (3, 2, 0, "3d_{z^2}")]
    fig = plt.figure(figsize=(14, 8))
    fig.suptitle("Hidrojen Atomu Orbitalleri ve Küresel Harmonik Yapısı", fontsize=14, fontweight="bold")

    for idx, (n, l, m, label) in enumerate(orbitals, start=1):
        ax = fig.add_subplot(2, 3, idx)
        extent = 6.0 if n == 1 else (14.0 if n == 2 else 24.0)
        X, Z, density = orbital_xz_slice(n, l, m, extent=extent, grid_size=220)
        # Power-law stretch highlights nodal rings and outer lobes clearly
        ax.imshow(
            density**0.35,
            extent=[-extent, extent, -extent, extent],
            origin="lower",
            cmap="inferno",
        )
        ax.set_title(f"${label}$ ($n={n}, l={l}, m={m}$)")
        ax.set_xlabel("$x / a_0$")
        ax.set_ylabel("$z / a_0$")

    # 5th panel: Radial probability density 4*pi*r^2*|R_{nl}|^2 (here r^2*|R|^2)
    ax_rad = fig.add_subplot(2, 3, 5)
    r = np.linspace(0.0, 22.0, 600)
    for n, l, _, label in orbitals:
        R = radial_wavefunction(n, l, r)
        ax_rad.plot(r, (r**2) * (np.abs(R) ** 2), lw=1.6, label=f"${label}$")
    ax_rad.set_title("Radyal Olasılık Yoğunluğu $r^2 |R_{nl}(r)|^2$")
    ax_rad.set_xlabel("Yarıçap $r / a_0$")
    ax_rad.set_ylabel("$P_{nl}(r)$")
    ax_rad.grid(alpha=0.25)
    ax_rad.legend(fontsize=8)

    # 6th panel: 3D surface of |Y_2^0(theta, phi)|^2
    ax3d = fig.add_subplot(2, 3, 6, projection="3d")
    theta_g = np.linspace(0.0, np.pi, 80)
    phi_g = np.linspace(0.0, 2.0 * np.pi, 100)
    TH, PH = np.meshgrid(theta_g, phi_g)
    Y20 = spherical_harmonic(2, 0, TH, PH)
    R_surf = np.abs(Y20) ** 2
    Xs = R_surf * np.sin(TH) * np.cos(PH)
    Ys = R_surf * np.sin(TH) * np.sin(PH)
    Zs = R_surf * np.cos(TH)
    ax3d.plot_surface(Xs, Ys, Zs, cmap="plasma", linewidth=0, antialiased=True, alpha=0.9)
    ax3d.set_title("3D Küresel Harmonik $|Y_2^0(\\theta, \\phi)|^2$")
    ax3d.set_box_aspect([1, 1, 1])

    plt.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Hydrogen Atom Orbitals & Spherical Harmonics")
    parser.add_argument("--no-show", action="store_true", help="Run without opening GUI window.")
    parser.add_argument("--save", type=str, default=None, help="Optional output PNG path.")
    args = parser.parse_args(argv)

    if args.no_show:
        matplotlib.use("Agg")

    print("=== Hidrojen Atomu Enerji Seviyeleri ve Radyal Normalizasyon ===")
    for n in range(1, 5):
        print(f"n={n}: E_{n} = {hydrogen_energy_ev(n):8.4f} eV")

    for n, l in [(1, 0), (2, 0), (2, 1), (3, 2)]:
        norm = verify_radial_normalization(n, l, r_max=100.0)
        print(f"R_{{{n},{l}}} norm = {norm:.8f}")

    fig = plot_hydrogen_orbitals(save_path=args.save)
    if not args.no_show:
        import matplotlib.pyplot as plt

        plt.show()
    else:
        import matplotlib.pyplot as plt

        plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
