# 04.2 — Hermityen Operatörler, Ölçüm ve Üniter Zaman Evrimi

> *"Her fiziksel gözlenebilir, özdeğerleri ölçümün mümkün sonuçlarını veren kendine eşlenik (Hermityen) bir lineer operatöre karşılık gelir."*  
> — **John von Neumann**, *Mathematische Grundlagen der Quantenmechanik* (1932)

---

## 1. Lineer Operatörler ve Eşlenik (Adjoint)

Bir $\hat{A} : \mathcal{H} \to \mathcal{H}$ operatörü $\hat{A}(c_1\vert\psi_1\rangle + c_2\vert\psi_2\rangle) = c_1\hat{A}\vert\psi_1\rangle + c_2\hat{A}\vert\psi_2\rangle$ kuralını sağlıyorsa lineerdir.

$\hat{A}$'nın **Hermityen eşleniği (adjoint)** $\hat{A}^\dagger$, tüm $\vert\phi\rangle, \vert\psi\rangle \in \mathcal{H}$ için şu tanımla belirlenir:

$$\langle \phi \vert \hat{A}^\dagger \psi \rangle = \langle \hat{A}\phi \vert \psi \rangle = \langle \psi \vert \hat{A}\phi \rangle^*$$

Matris temsilinde $(\hat{A}^\dagger)_{ij} = A_{ji}^*$. Temel özellik: $(\hat{A}\hat{B})^\dagger = \hat{B}^\dagger \hat{A}^\dagger$.

---

## 2. Hermityen Operatörlerin Spektral Teoremi

Bir operatör $\hat{A}^\dagger = \hat{A}$ şartını sağlıyorsa **Hermityen (self-adjoint)** olarak adlandırılır. Fiziksel gözlenebilirlerin (enerji, konum, momentum, açısal momentum, spin) tamamı Hermityendir; bunun iki temel teoremi vardır:

### Teorem 1: Özdeğerler Gerçeldir
$\hat{A}\vert a_n\rangle = a_n \vert a_n\rangle$ ($\vert a_n\rangle \neq 0$) olsun:
$$a_n \langle a_n \vert a_n \rangle = \langle a_n \vert \hat{A} \vert a_n \rangle = \langle \hat{A}^\dagger a_n \vert a_n \rangle = \langle \hat{A} a_n \vert a_n \rangle = a_n^* \langle a_n \vert a_n \rangle$$
$\langle a_n \vert a_n \rangle > 0$ olduğundan $a_n = a_n^* \implies a_n \in \mathbb{R}$. Laboratuvar ölçümleri daima gerçel sayı üretir.

### Teorem 2: Farklı Özdeğerlere Ait Özvektörler Ortogonaldir
$\hat{A}\vert a_m\rangle = a_m\vert a_m\rangle$ ve $\hat{A}\vert a_n\rangle = a_n\vert a_n\rangle$ ($a_m \neq a_n$) için:
$$\langle a_m \vert \hat{A} \vert a_n \rangle = a_n \langle a_m \vert a_n \rangle = a_m \langle a_m \vert a_n \rangle \implies (a_n - a_m)\langle a_m \vert a_n \rangle = 0 \implies \langle a_m \vert a_n \rangle = 0$$

### Spektral Ayrışım (Spectral Decomposition)
Sonlu boyutlu veya kompakt spektrumlu her Hermityen operatör, kendi ortonormal özbazında köşegenleştirilebilir:

$$\hat{A} = \sum_n a_n \vert a_n \rangle \langle a_n \vert = \sum_n a_n \hat{P}_n$$

Burada $\hat{P}_n = \vert a_n \rangle \langle a_n \vert$ bir **izdüşüm (projection) operatörüdür** ($\hat{P}_n^2 = \hat{P}_n$, $\hat{P}_n^\dagger = \hat{P}_n$).

---

## 3. Kuantum Ölçüm Postülatları (Kopenhag Yorumu)

$\vert\psi\rangle = \sum_n c_n \vert a_n\rangle$ durumunda $\hat{A}$ gözlenebiliri ölçüldüğünde:
1. **Mümkün Sonuçlar:** Ölçüm yalnızca $\hat{A}$'nın spektrumundaki özdeğerlerden birini ($a_n$) verebilir.
2. **Olasılık (Born Kuralı):** $a_n$ sonucunu elde etme olasılığı:
   $$P(a_n) = \lvert \langle a_n \vert \psi \rangle \rvert^2 = \langle \psi \vert \hat{P}_n \vert \psi \rangle$$
   (Dejenere alt uzayda $\hat{P}_a = \sum_{i \in g_a} \vert a, i\rangle\langle a, i\vert$ kullanılır.)
3. **Dalga Fonksiyonunun Çöküşü (State Collapse):** Ölçüm $a_n$ verdiyse, ölçümden hemen sonra sistemin durumu izdüşüm alt uzayına çöker:
   $$\vert\psi\rangle \xrightarrow{\text{ölçüm } a_n} \frac{\hat{P}_n \vert\psi\rangle}{\sqrt{\langle\psi\vert \hat{P}_n \vert\psi\rangle}}$$

Bu süreç **deterministik değildir** ve zamanla tersinmezdir (non-unitary).

---

## 4. Üniter Operatörler ve Zaman Evrimi (Stone Teoremi)

Bir $\hat{U}$ operatörü $\hat{U}^\dagger \hat{U} = \hat{U} \hat{U}^\dagger = \hat{I}$ şartını sağlıyorsa **üniterdir (unitary)**. Üniter dönüşümler Hilbert uzayında iç çarpımları ve dolayısıyla normları korur:

$$\langle \hat{U}\phi \vert \hat{U}\psi \rangle = \langle \phi \vert \hat{U}^\dagger \hat{U} \vert \psi \rangle = \langle \phi \vert \psi \rangle$$

Kapalı bir kuantum sisteminin $t_0$'dan $t$'ye zaman evrimi Schrödinger denklemi uyarınca bir $\hat{U}(t, t_0)$ üniter operatörü ile yönetilir: $\vert\psi(t)\rangle = \hat{U}(t, t_0)\vert\psi(t_0)\rangle$.

Zamandan bağımsız $\hat{H}$ Hamiltonyeni için ($t_0 = 0$):

$$\hat{U}(t) = \exp\left( -\frac{i}{\hbar}\hat{H}t \right) = \sum_n e^{-i E_n t / \hbar} \vert E_n \rangle \langle E_n \vert$$

* $\hat{H}$ Hermityen olduğu için $\hat{U}(t)$ her $t \in \mathbb{R}$ için üniterdir (**Stone Teoremi**).
* Kuantum bilgisayarlarındaki tüm mantık kapıları ($X, H, \text{CNOT}, R_z(\theta)$) $\hat{U} = e^{-i\hat{G}\theta}$ formunda **üniter ve tersinir** operatörlerdir!

---

## 5. Çözümlü Örnek: $\sigma_x$ Matrisinin Spektral Ayrışımı

Pauli-X matrisi $\sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ Hermityendir ($\sigma_x^\dagger = \sigma_x$). Özdeğerleri $\pm 1$, özvektörleri $\vert\pm\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ \pm 1 \end{pmatrix}$.

İzdüşüm operatörleri:
$$\hat{P}_+ = \vert +\rangle\langle + \vert = \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}, \qquad \hat{P}_- = \vert -\rangle\langle - \vert = \frac{1}{2}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$$
Doğrulama: $(+1)\hat{P}_+ + (-1)\hat{P}_- = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = \sigma_x$.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [04.1 — Hilbert Uzayı ve Dirac Bra-Ket Notasyonu](01-hilbert-space-and-dirac-notation.md)
* Sonraki Bölüm: [04.3 — Belirsizlik İlkeleri ve Kuantum Mekaniğinin Resimleri](03-uncertainty-and-pictures.md)
* İlgili Simülasyon: [`simulations/05_bloch_sphere_qubit_evolution.py`](../simulations/05_bloch_sphere_qubit_evolution.py)
