"""
Qubit Gates, Bloch Sphere Evolution, Larmor Precession, and CHSH Bell Test.

Provides single- and two-qubit quantum logic gates, Bloch vector mapping,
unitary Larmor precession via matrix exponentiation, and entanglement
verification using the Bell |Phi+> state and CHSH inequality violation (2*sqrt(2)).
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

import matplotlib
import numpy as np
from scipy.linalg import expm

# Computational basis states
KET_0 = np.array([1.0, 0.0], dtype=np.complex128)
KET_1 = np.array([0.0, 1.0], dtype=np.complex128)

# Standard single-qubit gates
I_GATE = np.eye(2, dtype=np.complex128)
X_GATE = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
Y_GATE = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
Z_GATE = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
H_GATE = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=np.complex128) / np.sqrt(2.0)
S_GATE = np.array([[1.0, 0.0], [0.0, 1.0j]], dtype=np.complex128)
T_GATE = np.array([[1.0, 0.0], [0.0, np.exp(1j * np.pi / 4.0)]], dtype=np.complex128)

# Two-qubit CNOT gate (control = qubit 0, target = qubit 1)
CNOT_GATE = np.array(
    [
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
        [0.0, 0.0, 1.0, 0.0],
    ],
    dtype=np.complex128,
)


def rx(theta: float) -> np.ndarray:
    """Single-qubit rotation around the Bloch X-axis: exp(-i * theta/2 * X)."""
    c, s = np.cos(theta / 2.0), np.sin(theta / 2.0)
    return np.array([[c, -1j * s], [-1j * s, c]], dtype=np.complex128)


def ry(theta: float) -> np.ndarray:
    """Single-qubit rotation around the Bloch Y-axis: exp(-i * theta/2 * Y)."""
    c, s = np.cos(theta / 2.0), np.sin(theta / 2.0)
    return np.array([[c, -s], [s, c]], dtype=np.complex128)


def rz(theta: float) -> np.ndarray:
    """Single-qubit rotation around the Bloch Z-axis: exp(-i * theta/2 * Z)."""
    return np.array(
        [[np.exp(-0.5j * theta), 0.0], [0.0, np.exp(0.5j * theta)]],
        dtype=np.complex128,
    )


def state_to_bloch(psi: np.ndarray) -> np.ndarray:
    """
    Map a normalized single-qubit state vector |psi> (or 2x2 density matrix)
    to its Bloch sphere coordinates (rx, ry, rz) = (<X>, <Y>, <Z>).
    """
    arr = np.asarray(psi, dtype=np.complex128)
    if arr.ndim == 1:
        if arr.shape != (2,):
            raise ValueError("State vector must have shape (2,).")
        norm = np.linalg.norm(arr)
        if norm == 0:
            raise ValueError("Zero vector is not a valid quantum state.")
        arr = arr / norm
        rho = np.outer(arr, arr.conj())
    elif arr.shape == (2, 2):
        rho = arr
    else:
        raise ValueError("Input must be shape (2,) ket or (2, 2) density matrix.")

    bx = float(np.real(np.trace(rho @ X_GATE)))
    by = float(np.real(np.trace(rho @ Y_GATE)))
    bz = float(np.real(np.trace(rho @ Z_GATE)))
    return np.array([bx, by, bz], dtype=float)


def apply_gate_sequence(psi0: np.ndarray, gates: Sequence[np.ndarray]) -> list[np.ndarray]:
    """
    Apply a sequence of 2x2 unitary gates sequentially to `psi0`.
    Returns the list of state vectors [psi0, psi1, ..., psi_k].
    """
    state = np.asarray(psi0, dtype=np.complex128).copy()
    history = [state.copy()]
    for gate in gates:
        state = gate @ state
        history.append(state.copy())
    return history


def evolve_larmor(
    psi0: np.ndarray, omega_vec: Sequence[float], times: np.ndarray
) -> np.ndarray:
    """
    Evolve a spin-1/2 state under H = (1/2) * (omega_vec . sigma) (hbar = 1).

    Returns array of evolved state vectors of shape (len(times), 2).
    """
    ox, oy, oz = [float(v) for v in omega_vec]
    H = 0.5 * (ox * X_GATE + oy * Y_GATE + oz * Z_GATE)
    psi0_arr = np.asarray(psi0, dtype=np.complex128)
    states = np.zeros((len(times), 2), dtype=np.complex128)
    for idx, t in enumerate(times):
        U = expm(-1j * H * float(t))
        states[idx] = U @ psi0_arr
    return states


def create_bell_phi_plus() -> np.ndarray:
    """Create the maximally entangled Bell state |Phi+> = CNOT (H kron I) |00>."""
    ket_00 = np.kron(KET_0, KET_0)
    return CNOT_GATE @ np.kron(H_GATE, I_GATE) @ ket_00


def compute_chsh_value(state_or_rho: np.ndarray) -> float:
    """
    Compute the CHSH Bell correlation S = <A0 B0> + <A0 B1> + <A1 B0> - <A1 B1>
    using Tsirelson-optimal settings for |Phi+>:
      A0 = Z, A1 = X, B0 = (Z + X)/sqrt(2), B1 = (Z - X)/sqrt(2).
    """
    arr = np.asarray(state_or_rho, dtype=np.complex128)
    if arr.shape == (4,):
        rho = np.outer(arr, arr.conj())
    elif arr.shape == (4, 4):
        rho = arr
    else:
        raise ValueError("Expected 2-qubit state vector (4,) or density matrix (4, 4).")

    A0 = Z_GATE
    A1 = X_GATE
    B0 = (Z_GATE + X_GATE) / np.sqrt(2.0)
    B1 = (Z_GATE - X_GATE) / np.sqrt(2.0)

    def expval(op_a: np.ndarray, op_b: np.ndarray) -> float:
        return float(np.real(np.trace(rho @ np.kron(op_a, op_b))))

    return expval(A0, B0) + expval(A0, B1) + expval(A1, B0) - expval(A1, B1)


def plot_bloch_evolution(
    bloch_trajectory: np.ndarray,
    gate_points: np.ndarray | None = None,
    gate_labels: Sequence[str] | None = None,
    save_path: str | Path | None = None,
):
    """Visualize Larmor precession trajectory and discrete gate states on the Bloch sphere."""
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(8.5, 7.5))
    ax = fig.add_subplot(111, projection="3d")

    # Wireframe unit sphere
    u = np.linspace(0.0, 2.0 * np.pi, 36)
    v = np.linspace(0.0, np.pi, 18)
    xs = np.outer(np.cos(u), np.sin(v))
    ys = np.outer(np.sin(u), np.sin(v))
    zs = np.outer(np.ones_like(u), np.cos(v))
    ax.plot_wireframe(xs, ys, zs, color="lightgray", linewidth=0.5, alpha=0.5)

    # Coordinate axes
    ax.plot([-1.15, 1.15], [0, 0], [0, 0], "k-", lw=0.8, alpha=0.45)
    ax.plot([0, 0], [-1.15, 1.15], [0, 0], "k-", lw=0.8, alpha=0.45)
    ax.plot([0, 0], [0, 0], [-1.15, 1.15], "k-", lw=0.8, alpha=0.45)
    ax.text(0, 0, 1.22, "$|0\\rangle$", ha="center", fontsize=11, fontweight="bold")
    ax.text(0, 0, -1.28, "$|1\\rangle$", ha="center", fontsize=11, fontweight="bold")
    ax.text(1.22, 0, 0, "$|+\\rangle$", ha="center", fontsize=10)
    ax.text(0, 1.22, 0, "$|+i\\rangle$", ha="center", fontsize=10)

    # Larmor precession curve
    ax.plot(
        bloch_trajectory[:, 0],
        bloch_trajectory[:, 1],
        bloch_trajectory[:, 2],
        "b-",
        lw=2.0,
        label="Larmor Presesyon Yörüngesi",
    )

    if gate_points is not None:
        ax.scatter(
            gate_points[:, 0],
            gate_points[:, 1],
            gate_points[:, 2],
            color="crimson",
            s=55,
            zorder=5,
            label="Kuantum Kapı Adımları",
        )
        if gate_labels is not None:
            for pt, lbl in zip(gate_points, gate_labels):
                ax.text(pt[0] * 1.12, pt[1] * 1.12, pt[2] * 1.12, lbl, fontsize=9, color="darkred")

    ax.set_title("Bloch Küresinde Kübit Durumu ve Larmor Presesyonu", fontsize=13, fontweight="bold")
    ax.set_box_aspect([1, 1, 1])
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_zlim(-1.2, 1.2)
    ax.legend(loc="upper left", fontsize=9)

    plt.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bloch Sphere Qubit Evolution & CHSH Test")
    parser.add_argument("--no-show", action="store_true", help="Run without opening GUI window.")
    parser.add_argument("--save", type=str, default=None, help="Optional output PNG path.")
    args = parser.parse_args(argv)

    if args.no_show:
        matplotlib.use("Agg")

    # 1. Discrete gate sequence: |0> -> H -> T -> S
    seq_states = apply_gate_sequence(KET_0, [H_GATE, T_GATE, S_GATE])
    seq_bloch = np.array([state_to_bloch(s) for s in seq_states])
    labels = ["$|0\\rangle$", "H", "T", "S"]

    print("=== Tek Kübit Kapı Evrimi ===")
    for lbl, b in zip(labels, seq_bloch):
        print(f"{lbl:12s} -> Bloch = ({b[0]:+.4f}, {b[1]:+.4f}, {b[2]:+.4f})")

    # 2. Larmor precession around tilted magnetic field
    psi_init = ry(np.pi / 3.0) @ KET_0
    times = np.linspace(0.0, 2.0 * np.pi, 120)
    larmor_states = evolve_larmor(psi_init, omega_vec=(0.0, 0.0, 1.0), times=times)
    larmor_bloch = np.array([state_to_bloch(s) for s in larmor_states])
    print(f"Larmor 2*pi sonrası geri dönüş hatası: {np.linalg.norm(larmor_bloch[-1] - larmor_bloch[0]):.2e}")

    # 3. Bell state & CHSH test
    phi_plus = create_bell_phi_plus()
    chsh = compute_chsh_value(phi_plus)
    print(f"=== Bell |Phi+> CHSH Değeri: S = {chsh:.6f} (Klasik Sınır <= 2, Kuantum 2*sqrt(2) = {2*np.sqrt(2):.6f}) ===")

    fig = plot_bloch_evolution(larmor_bloch, gate_points=seq_bloch, gate_labels=labels, save_path=args.save)
    if not args.no_show:
        import matplotlib.pyplot as plt

        plt.show()
    else:
        import matplotlib.pyplot as plt

        plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
