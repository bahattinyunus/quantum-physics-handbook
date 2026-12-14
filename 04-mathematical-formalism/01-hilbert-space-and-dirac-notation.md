# 04.1 — Hilbert Uzayı ve Dirac Bra-Ket Notasyonu

> *"Matematik, fiziksel olayların mantığını takip etmemizi sağlayan yalnızca bir araç değil, doğanın bizzat konuştuğu dildir."*  
> — **Paul A. M. Dirac**, *The Principles of Quantum Mechanics*

---

## 1. Soyut Vektör Uzayından Hilbert Uzayına

Kuantum mekaniğinin 1. Postülatı: *Bir fiziksel sistemin durumu, kompleks bir **Hilbert uzayındaki** ($\mathcal{H}$) birim normlu bir vektörle (veya ışınla) temsil edilir.*

Hilbert uzayı, üzerinde bir **iç çarpım (inner product)** tanımlı ve Cauchy dizilerine göre **tam (complete)** olan kompleks vektör uzayıdır. Sonlu boyutlu ($\mathbb{C}^N$) sistemlerde (ör. spin, kübit) vektörler sütun matrislerdir; sonsuz boyutlu konum uzayında ise $L^2(\mathbb{R}^3)$ fonksiyonlarıdır.

### İç Çarpım Aksiyomları
$\langle \phi \vert \psi \rangle \in \mathbb{C}$ iç çarpımı şu üç kuralı sağlar:
1. **Eşlenik Simetri:** $\langle \phi \vert \psi \rangle = \langle \psi \vert \phi \rangle^*$
2. **İkinci Argümanda Lineerlik (İlkinde Antilineerlik):** $\langle \phi \vert a\psi_1 + b\psi_2 \rangle = a\langle \phi \vert \psi_1 \rangle + b\langle \phi \vert \psi_2 \rangle$
3. **Pozitif Tanımlılık:** $\langle \psi \vert \psi \rangle \geq 0$ ve $\langle \psi \vert \psi \rangle = 0 \iff \vert\psi\rangle = 0$.

Norm $\lVert \psi \rVert = \sqrt{\langle \psi \vert \psi \rangle}$ olarak tanımlanır ve tüm iç çarpım uzaylarında **Cauchy-Schwarz Eşitsizliği** geçerlidir:

$$\lvert \langle \phi \vert \psi \rangle \rvert^2 \leq \langle \phi \vert \phi \rangle \langle \psi \vert \psi \rangle$$

---

## 2. Dirac Bra-Ket Notasyonu

Paul Dirac, iç çarpım (bra-c-ket) yapısını sembolik olarak ikiye ayırarak soyut cebiri temsilden bağımsız kıldı:

* **Ket Vektörü $\vert\psi\rangle \in \mathcal{H}$:** Kuantum durumunu temsil eden soyut vektör (sonlu boyutta sütun vektör).
* **Bra Vektörü $\langle\phi\vert \in \mathcal{H}^*$:** Dual uzayda tanımlı lineer fonksiyonel (sonlu boyutta eşlenik devrik — *Hermitian conjugate* — satır vektör: $\langle\phi\vert = (\vert\phi\rangle)^\dagger$).
* **İç Çarpım (Skaler) $\langle\phi\vert\psi\rangle$:** Sistemin $\vert\psi\rangle$ durumundayken $\vert\phi\rangle$ durumunda ölçülme **olasılık genliği**.
* **Dış Çarpım (Operatör) $\vert\phi\rangle\langle\psi\vert$:** Bir vektörü alıp $\vert\phi\rangle$ yönüne yansıtan doğrusal operatör: $(\vert\phi\rangle\langle\psi\vert)\vert\chi\rangle = \vert\phi\rangle \langle\psi\vert\chi\rangle$.

---

## 3. Ortonormal Bazlar ve Tamlık Bağıntısı

Bir $\{ \vert e_n \rangle \}$ kümesi $\langle e_m \vert e_n \rangle = \delta_{mn}$ şartını sağlıyorsa **ortonormaldir**. Her $\vert\psi\rangle \in \mathcal{H}$ bu bazda açılabilir:

$$\vert\psi\rangle = \sum_n c_n \vert e_n \rangle, \qquad c_n = \langle e_n \vert \psi \rangle$$

$c_n$ yerine konulduğunda:
$$\vert\psi\rangle = \sum_n \vert e_n \rangle \langle e_n \vert \psi \rangle = \left( \sum_n \vert e_n \rangle \langle e_n \vert \right) \vert\psi\rangle$$

Bu tüm $\vert\psi\rangle$ vektörleri için geçerli olduğundan **Tamlık (Completeness / Resolution of Identity) Bağıntısı** elde edilir:

$$\sum_n \vert e_n \rangle \langle e_n \vert = \hat{I}$$

Bu bağıntı Dirac notasyonunun en güçlü hesaplama aracıdır; herhangi bir ifadeye $\hat{I}$ yerleştirerek matris elemanlarına geçiş yapılabilir:

$$\langle \phi \vert \hat{A} \vert \psi \rangle = \sum_{m, n} \langle \phi \vert e_m \rangle \langle e_m \vert \hat{A} \vert e_n \rangle \langle e_n \vert \psi \rangle$$

---

## 4. Sürekli Bazlar: Konum ve Momentum Uzayı

Sürekli spektrumda Kronecker deltası yerine **Dirac delta fonksiyonu** $\delta(x - x')$ gelir:

$$\langle x \vert x' \rangle = \delta(x - x'), \qquad \int_{-\infty}^{\infty} \vert x \rangle \langle x \vert \, dx = \hat{I}$$

* **Konum Uzayı Dalga Fonksiyonu:** Soyut $\vert\psi\rangle$ ketinin konum bazındaki koordinat bileşenidir:
  $$\psi(x) \equiv \langle x \vert \psi \rangle$$
* **Momentum Uzayı Dalga Fonksiyonu:**
  $$\tilde{\psi}(p) \equiv \langle p \vert \psi \rangle$$
* **Baz Dönüşüm Matrisi (Fourier Dönüşümü):** Momentum özdurumunun konum bazındaki temsili $\langle x \vert p \rangle = \frac{1}{\sqrt{2\pi\hbar}} e^{i p x / \hbar}$ olduğundan tamlık bağıntısı doğrudan Fourier dönüşümünü üretir:
  $$\tilde{\psi}(p) = \langle p \vert \psi \rangle = \int_{-\infty}^{\infty} \langle p \vert x \rangle \langle x \vert \psi \rangle \, dx = \frac{1}{\sqrt{2\pi\hbar}} \int_{-\infty}^{\infty} e^{-i p x / \hbar} \psi(x) \, dx$$

---

## 5. Çözümlü Örnek: Baz Değişimi ve Olasılık Hesabı

2 boyutlu bir sistemde $\vert\psi\rangle = \frac{1}{\sqrt{5}}(2\vert 0\rangle + i\vert 1\rangle)$ durumu verilsin. Hadamard bazı $\vert +\rangle = \frac{1}{\sqrt{2}}(\vert 0\rangle + \vert 1\rangle)$ üzerindeki ölçüm olasılığı:

$$\langle + \vert \psi \rangle = \frac{1}{\sqrt{2}}(\langle 0\vert + \langle 1\vert) \cdot \frac{1}{\sqrt{5}}(2\vert 0\rangle + i\vert 1\rangle) = \frac{2 + i}{\sqrt{10}}$$
$$P(+) = \lvert \langle + \vert \psi \rangle \rvert^2 = \frac{2^2 + 1^2}{10} = \frac{5}{10} = 0.5$$

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [03.3 — Kuantum Harmonik Osilatör ve Merdiven Operatörleri](../03-potential-systems/03-harmonic-oscillator-operators.md)
* Sonraki Bölüm: [04.2 — Hermityen Operatörler, Ölçüm ve Üniter Evrim](02-hermitian-operators-and-observables.md)
