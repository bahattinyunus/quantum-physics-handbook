# 04.3 — Komütatör Cebiri, Belirsizlik İlkesi ve Kuantum Resimleri

> *"İki gözlenebilirin birbirini değiştirmemesi (non-commutativity), klasik fiziğin faz uzayı kavramının kuantum dünyasındaki sonudur."*  
> — **Werner Heisenberg**

---

## 1. Komütatör Cebiri ve Uyumlu Gözlenebilirler

İki operatörün **komütatörü** $[\hat{A}, \hat{B}] \equiv \hat{A}\hat{B} - \hat{B}\hat{A}$ ve **antikomütatörü** $\{\hat{A}, \hat{B}\} \equiv \hat{A}\hat{B} + \hat{B}\hat{A}$ olarak tanımlanır.

Temel özdeşlikler:
* Antisimetri: $[\hat{A}, \hat{B}] = -[\hat{B}, \hat{A}]$
* Çarpım kuralı: $[\hat{A}, \hat{B}\hat{C}] = [\hat{A}, \hat{B}]\hat{C} + \hat{B}[\hat{A}, \hat{C}]$
* Kanonik komütasyon bağıntısı: $[\hat{x}_i, \hat{p}_j] = i\hbar \delta_{ij}$

### Uyumlu Gözlenebilirler Teoremi (CSCO)
$[\hat{A}, \hat{B}] = 0$ ise $\hat{A}$ ve $\hat{B}$ **ortak bir ortonormal özvektör bazına** sahiptir. Yani aynı anda kesin değerlere sahip olabilirler ve birbirlerinin ölçümünü bozmazlar. Bir sistemin tüm dejenereliklerini tamamen kaldıran birbirleriyle değişmeli operatörler kümesine **Tam Değişmeli Gözlenebilirler Kümesi (CSCO)** denir (ör. Hidrojen atomunda $\{\hat{H}, \hat{L}^2, \hat{L}_z\}$).

---

## 2. Genelleştirilmiş Belirsizlik İlkesi (Robertson-Schrödinger İspatı)

Herhangi iki Hermityen $\hat{A}, \hat{B}$ operatörü ve $\vert\psi\rangle$ durumu için sapma operatörlerini tanımlayalım:

$$\Delta\hat{A} = \hat{A} - \langle A \rangle \hat{I}, \qquad \Delta\hat{B} = \hat{B} - \langle B \rangle \hat{I}$$

Bu operatörler de Hermityendir ve $\sigma_A^2 = \langle \psi \vert (\Delta\hat{A})^2 \vert \psi \rangle = \lVert \Delta\hat{A}\vert\psi\rangle \rVert^2$ olur.
$\vert f\rangle = \Delta\hat{A}\vert\psi\rangle$ ve $\vert g\rangle = \Delta\hat{B}\vert\psi\rangle$ vektörlerine **Cauchy-Schwarz Eşitsizliği** uygulayalım:

$$\sigma_A^2 \sigma_B^2 = \langle f \vert f \rangle \langle g \vert g \rangle \geq \lvert \langle f \vert g \rangle \rvert^2$$

Kompleks $\langle f \vert g \rangle$ sayısını gerçel ve sanal kısımlarına ayıralım:

$$\langle f \vert g \rangle = \langle \psi \vert \Delta\hat{A}\Delta\hat{B} \vert \psi \rangle = \frac{1}{2}\langle \{\Delta\hat{A}, \Delta\hat{B}\} \rangle + \frac{1}{2}\langle [\Delta\hat{A}, \Delta\hat{B}] \rangle$$

İlk terim ($\{\Delta\hat{A}, \Delta\hat{B}\}$ Hermityen) **gerçel**, ikinci terim ($[\hat{A}, \hat{B}]$ anti-Hermityen) **pür sanaldır**. Dolayısıyla modül karesi iki dik bileşenin kareleri toplamıdır (**Robertson-Schrödinger Eşitsizliği**):

$$\sigma_A^2 \sigma_B^2 \geq \left( \frac{1}{2}\langle \{\Delta\hat{A}, \Delta\hat{B}\} \rangle \right)^2 + \left( \frac{1}{2i}\langle [\hat{A}, \hat{B}] \rangle \right)^2$$

İlk negatif olmayan terim atıldığında **Robertson Belirsizlik İlkesi** elde edilir:

$$\sigma_A \sigma_B \geq \frac{1}{2} \left\lvert \langle [\hat{A}, \hat{B}] \rangle \right\rvert$$

* **Konum-Momentum:** $[\hat{x}, \hat{p}] = i\hbar \implies \sigma_x \sigma_p \geq \frac{\hbar}{2}$.
* **Enerji-Zaman (Mandelstam-Tamm):** Zaman bir operatör olmadığı için $\Delta t$ bir $\hat{Q}$ gözlenebilirinin $\sigma_Q$ kadar değişmesi için geçen karakteristik süre $\tau_Q = \frac{\sigma_Q}{\lvert d\langle Q\rangle/dt \rvert}$ olarak tanımlanır; Robertson eşitsizliği $\hat{H}$ ve $\hat{Q}$'ya uygulandığında $\Delta E \cdot \tau_Q \geq \frac{\hbar}{2}$ elde edilir.

---

## 3. Kuantum Mekaniğinin Üç Resmi

Fiziksel öngörüler (beklenen değerler $\langle \psi(t) \vert \hat{A}(t) \vert \psi(t) \rangle$) değişmeden zaman bağımlılığını durumlar ve operatörler arasında farklı şekillerde paylaştırabiliriz:

| Özellik | Schrödinger Resmi (SP) | Heisenberg Resmi (HP) | Etkileşim (Dirac) Resmi (IP) |
| :--- | :--- | :--- | :--- |
| **Durum Vektörü** | Zamana bağlı: $\vert\psi_S(t)\rangle = \hat{U}(t)\vert\psi(0)\rangle$ | Sabit: $\vert\psi_H\rangle = \vert\psi(0)\rangle$ | $\hat{V}_I(t)$ ile evrilir: $\vert\psi_I(t)\rangle = e^{i\hat{H}_0 t/\hbar}\vert\psi_S(t)\rangle$ |
| **Operatör** | Genelde sabit: $\hat{A}_S$ | Zamana bağlı: $\hat{A}_H(t) = \hat{U}^\dagger(t)\hat{A}_S\hat{U}(t)$ | $\hat{H}_0$ ile evrilir: $\hat{A}_I(t) = e^{i\hat{H}_0 t/\hbar}\hat{A}_S e^{-i\hat{H}_0 t/\hbar}$ |
| **Hareket Denklemi** | $i\hbar\frac{d}{dt}\vert\psi_S\rangle = \hat{H}\vert\psi_S\rangle$ | $\frac{d\hat{A}_H}{dt} = \frac{i}{\hbar}[\hat{H}, \hat{A}_H] + \frac{\partial \hat{A}_H}{\partial t}$ | $i\hbar\frac{d}{dt}\vert\psi_I(t)\rangle = \hat{V}_I(t)\vert\psi_I(t)\rangle$ |
| **Kullanım Alanı** | Dalga mekaniği, sayısal TDSE | QFT, açık kuantum sistemleri, klasik benzeşim | Zamana bağlı pertürbasyon, Feynman diyagramları |

---

## 4. Baker-Campbell-Hausdorff (BCH) Özdeşliği

Operatörler değişmediğinde $e^{\hat{A}} e^{\hat{B}} \neq e^{\hat{A}+\hat{B}}$ olur. Eğer $[\hat{A}, [\hat{A}, \hat{B}]] = [\hat{B}, [\hat{A}, \hat{B}]] = 0$ ise:

$$e^{\hat{A}} e^{\hat{B}} = e^{\hat{A} + \hat{B} + \frac{1}{2}[\hat{A}, \hat{B}]}$$

Bu formül Split-Step Fourier sayısal yönteminin $\mathcal{O}(\Delta t^3)$ yerel hata sınırını (Strang splitting) analiz etmede doğrudan kullanılır.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [04.2 — Hermityen Operatörler, Ölçüm ve Üniter Evrim](02-hermitian-operators-and-observables.md)
* Sonraki Bölüm: [05.1 — Açısal Momentum Cebiri ve Küresel Harmonikler](../05-atomic-structure/01-angular-momentum-and-spherical-harmonics.md)
