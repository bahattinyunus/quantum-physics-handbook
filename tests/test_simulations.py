"""
Automated verification tests for Quantum Physics Handbook simulations,
interactive notebook, and Markdown link integrity.
"""

from __future__ import annotations

import importlib
import os
import re
import subprocess
import sys
from pathlib import Path

import nbformat
import numpy as np
import pytest
from scipy.integrate import trapezoid

REPO_ROOT = Path(__file__).resolve().parent.parent

tise = importlib.import_module("simulations.01_tise_finite_difference_1d")
tdse = importlib.import_module("simulations.02_tdse_split_step_fourier")
tunnel = importlib.import_module("simulations.03_quantum_tunneling_barrier")
hydrogen = importlib.import_module("simulations.04_hydrogen_orbitals_3d")
bloch = importlib.import_module("simulations.05_bloch_sphere_qubit_evolution")


def test_tise_infinite_well_accuracy_and_orthonormality():
    L = 1.0
    N = 800
    dx = L / (N + 1)
    x = np.linspace(dx, L - dx, N)
    V = tise.infinite_well_potential(x)

    energies, states = tise.solve_tise_1d(x, V, num_states=5)
    exact = tise.analytical_infinite_well_energies(5, length=L)

    rel_errors = np.abs(energies - exact) / exact
    assert np.all(rel_errors < 5e-3)

    # Check orthonormality <psi_i | psi_j> = delta_ij
    for i in range(5):
        for j in range(5):
            overlap = trapezoid(np.conj(states[:, i]) * states[:, j], x)
            expected = 1.0 if i == j else 0.0
            assert np.isclose(overlap, expected, atol=1e-4)


def test_tise_harmonic_oscillator_accuracy():
    x = np.linspace(-8.0, 8.0, 1000)
    V = tise.harmonic_oscillator_potential(x, m=1.0, omega=1.0)
    energies, _ = tise.solve_tise_1d(x, V, num_states=5)
    exact = tise.analytical_harmonic_energies(5, hbar=1.0, omega=1.0)

    rel_errors = np.abs(energies - exact) / exact
    assert np.all(rel_errors < 1e-3)


def test_tdse_free_packet_dispersion_and_norm():
    x = np.linspace(-30.0, 30.0, 1024)
    sigma0, x0, k0 = 1.2, -4.0, 2.0
    psi0 = tdse.gaussian_wave_packet(x, x0=x0, sigma=sigma0, k0=k0)
    V = np.zeros_like(x)

    dt, steps = 0.01, 300
    times, snaps = tdse.split_step_fourier_1d(x, psi0, V, dt=dt, steps=steps, save_every=50)

    for snap in snaps:
        obs = tdse.compute_observables(x, snap)
        assert abs(obs["norm"] - 1.0) < 1e-6
        assert obs["uncertainty"] >= 0.5 - 1e-5

    t_final = float(times[-1])
    obs_final = tdse.compute_observables(x, snaps[-1])
    sigma_exact = float(tdse.analytical_free_packet_width(sigma0, t_final))
    assert abs(obs_final["sigma_x"] - sigma_exact) / sigma_exact < 0.01


def test_tdse_harmonic_ehrenfest_theorem():
    x = np.linspace(-15.0, 15.0, 768)
    omega, x0 = 1.0, 2.5
    psi0 = tdse.gaussian_wave_packet(x, x0=x0, sigma=1.0 / np.sqrt(2.0), k0=0.0)
    V = 0.5 * (omega**2) * (x**2)

    dt, steps = 0.005, 600
    times, snaps = tdse.split_step_fourier_1d(x, psi0, V, dt=dt, steps=steps, save_every=100)

    for t, snap in zip(times, snaps):
        obs = tdse.compute_observables(x, snap)
        x_classical = x0 * np.cos(omega * t)
        assert abs(obs["mean_x"] - x_classical) < 0.02


def test_tunneling_analytical_regimes_and_overflow_safety():
    V0, a = 5.0, 1.5
    # Tunneling regime E < V0 -> 0 < T < 1
    T_sub = tunnel.analytical_barrier_transmission(2.5, V0=V0, a=a)
    assert 0.0 < T_sub < 1.0

    # Critical E == V0 limit
    T_crit = tunnel.analytical_barrier_transmission(V0, V0=V0, a=a)
    expected_crit = 1.0 / (1.0 + 0.5 * V0 * a**2)
    assert np.isclose(T_crit, expected_crit, rtol=1e-10)

    # Above-barrier resonance condition: q * a = n * pi -> T == 1
    E_res = V0 + (np.pi / a) ** 2 / 2.0
    T_res = tunnel.analytical_barrier_transmission(E_res, V0=V0, a=a)
    assert np.isclose(T_res, 1.0, atol=1e-10)

    # Overflow safety when kappa * a >> 300 (e.g., kappa * a ~ 500)
    T_thick = tunnel.analytical_barrier_transmission(1.0, V0=2.0, a=360.0)
    assert np.isfinite(T_thick)
    assert 0.0 <= T_thick < 1e-100


def test_tunneling_wave_packet_scattering():
    res = tunnel.simulate_barrier_tunneling(energy_ratio=0.75, V0=6.0, barrier_width=1.0)
    assert abs(res["norm_final"] - 1.0) < 1e-5
    assert abs((res["R_num"] + res["T_num"]) - 1.0) < 1e-2
    assert 0.01 < res["T_num"] < 0.9


def test_hydrogen_energies_and_normalization():
    assert np.isclose(hydrogen.hydrogen_energy_ev(1), -13.60569, atol=1e-3)
    assert np.isclose(hydrogen.hydrogen_energy_ev(2), -13.60569 / 4.0, atol=1e-3)

    for n, l in [(1, 0), (2, 0), (2, 1), (3, 1), (3, 2)]:
        norm = hydrogen.verify_radial_normalization(n, l, r_max=100.0, num_points=4000)
        assert abs(norm - 1.0) < 1e-3

    # Spherical harmonics orthonormality check for l=0,1
    theta = np.linspace(0.0, np.pi, 180)
    phi = np.linspace(0.0, 2.0 * np.pi, 360)
    TH, PH = np.meshgrid(theta, phi, indexing="ij")
    Y10 = hydrogen.spherical_harmonic(1, 0, TH, PH)
    Y11 = hydrogen.spherical_harmonic(1, 1, TH, PH)
    sin_th = np.sin(TH)

    norm_10 = trapezoid(trapezoid((np.abs(Y10) ** 2) * sin_th, phi, axis=1), theta)
    cross = trapezoid(trapezoid(np.conj(Y10) * Y11 * sin_th, phi, axis=1), theta)
    assert abs(norm_10 - 1.0) < 1e-2
    assert abs(cross) < 1e-2


def test_bloch_gates_larmor_and_chsh():
    # Pauli identities
    assert np.allclose(bloch.X_GATE @ bloch.X_GATE, bloch.I_GATE)
    assert np.allclose(bloch.H_GATE @ bloch.H_GATE, bloch.I_GATE)
    assert np.allclose(bloch.X_GATE @ bloch.Y_GATE, 1j * bloch.Z_GATE)

    # Bloch coordinates for |0>, |1>, |+>
    assert np.allclose(bloch.state_to_bloch(bloch.KET_0), [0.0, 0.0, 1.0])
    assert np.allclose(bloch.state_to_bloch(bloch.KET_1), [0.0, 0.0, -1.0])
    ket_plus = bloch.H_GATE @ bloch.KET_0
    assert np.allclose(bloch.state_to_bloch(ket_plus), [1.0, 0.0, 0.0])

    # Larmor precession preserves norm and returns after 2*pi
    psi_init = bloch.ry(np.pi / 3.0) @ bloch.KET_0
    times = np.array([0.0, np.pi, 2.0 * np.pi])
    states = bloch.evolve_larmor(psi_init, omega_vec=(0.0, 0.0, 1.0), times=times)
    for st in states:
        assert np.isclose(np.linalg.norm(st), 1.0, atol=1e-12)
    b0 = bloch.state_to_bloch(states[0])
    b_pi = bloch.state_to_bloch(states[1])
    b_2pi = bloch.state_to_bloch(states[2])
    assert np.allclose(b_pi, [-b0[0], -b0[1], b0[2]], atol=1e-10)
    assert np.allclose(b_2pi, b0, atol=1e-10)

    # Bell state CHSH violation == 2 * sqrt(2)
    phi_plus = bloch.create_bell_phi_plus()
    chsh = bloch.compute_chsh_value(phi_plus)
    assert np.isclose(chsh, 2.0 * np.sqrt(2.0), atol=1e-10)


def test_notebook_valid_and_executable():
    nb_path = REPO_ROOT / "notebooks" / "interactive_quantum_lab.ipynb"
    assert nb_path.exists()
    nb = nbformat.read(nb_path, as_version=4)
    assert len(nb.cells) >= 10

    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"

    code_cells = [c.source for c in nb.cells if c.cell_type == "code"]
    combined = "\n\n".join(code_cells)
    proc = subprocess.run(
        [sys.executable, "-c", combined],
        cwd=str(REPO_ROOT),
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert proc.returncode == 0, f"Notebook execution failed:\n{proc.stderr}"


def test_markdown_links_integrity():
    md_files = [REPO_ROOT / "README.md", REPO_ROOT / "references" / "bibliography.md"]
    for folder in [
        "01-foundations",
        "02-wave-mechanics",
        "03-potential-systems",
        "04-mathematical-formalism",
        "05-atomic-structure",
        "06-applied-quantum",
    ]:
        md_files.extend(sorted((REPO_ROOT / folder).glob("*.md")))

    assert len(md_files) == 21
    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

    missing = []
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        for target in link_pattern.findall(text):
            if target.startswith(("http://", "https://", "#")):
                continue
            target_path = (md_file.parent / target.split("#")[0]).resolve()
            if not target_path.exists():
                missing.append(f"{md_file.relative_to(REPO_ROOT)} -> {target}")

    assert not missing, f"Broken relative Markdown links:\n" + "\n".join(missing)
