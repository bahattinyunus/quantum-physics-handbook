# 06.3 — Kübitler, Bloch Küresi ve Kuantum Kapıları

> *"Doğa klasik değildir; eğer onu simüle etmek istiyorsanız, kuantum bitleri ve üniter kapılarla çalışan bir makine inşa etmelisiniz."*  
> — **Richard P. Feynman**

---

## 1. Kübit (Qubit) ve Bloch Küresi Geometrisi

Klasik bir bit yalnızca $0$ veya $1$ durumunda olabilir. Bir **kübit**, $\mathbb{C}^2$ Hilbert uzayında hesaplama bazı $\{\lvert 0\rangle, \lvert 1\rangle\}$'nin karmaşık süperpozisyonudur:

$$\lvert \psi \rangle = \alpha \lvert 0 \rangle + \beta \lvert 1 \rangle, \qquad \lvert \alpha \rvert^2 + \lvert \beta \rvert^2 = 1$$

Global faz $e^{i\gamma}$ fiziksel olarak gözlenemediği için herhangi bir saf tek-kübit durumu iki gerçek açı ($\theta \in [0, \pi]$, $\phi \in [0, 2\pi)$) ile benzersiz biçimde **Bloch Küresi** yüzeyinde temsil edilir:

$$\lvert \psi \rangle = \cos\left(\frac{\theta}{2}\right)\lvert 0 \rangle + e^{i\phi}\sin\left(\frac{\theta}{2}\right)\lvert 1 \rangle$$

Bloch vektörü $\mathbf{r} = (r_x, r_y, r_z) = (\langle\sigma_x\rangle, \langle\sigma_y\rangle, \langle\sigma_z\rangle)$:

$$r_x = \sin\theta\cos\phi, \qquad r_y = \sin\theta\sin\phi, \qquad r_z = \cos\theta$$

* Kuzey kutbu ($z = +1$): $\lvert 0\rangle$, Güney kutbu ($z = -1$): $\lvert 1\rangle$.
* Ekvator: $\lvert +\rangle = \frac{\lvert 0\rangle+\lvert 1\rangle}{\sqrt{2}}$ ($+x$), $\lvert -\rangle$ ($-x$), $\lvert +i\rangle = \frac{\lvert 0\rangle+i\lvert 1\rangle}{\sqrt{2}}$ ($+y$).
* Karışık (dekoheransa uğramış) durumlar kürenin iç bölgesinde ($\lVert \mathbf{r} \rVert < 1$) yer alır.

---

## 2. Temel Kuantum Mantık Kapıları

Gürültüsüz kuantum kapıları normu koruyan **üniter matrislerdir** ($U^\dagger U = I$).

### 2.1. Tek Kübit Kapıları
* **Pauli Kapıları ($X, Y, Z$):** Bloch küresinde ilgili eksen etrafında $\pi$ ($180^\circ$) döndürme ($X$ = kuantum NOT kapısı: $X\lvert 0\rangle = \lvert 1\rangle$).
* **Hadamard Kapısı ($H$):** Hesaplama bazından süperpozisyon bazına geçiş yapar ($H^2 = I$):
  $$H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad H\lvert 0\rangle = \lvert +\rangle, \quad H\lvert 1\rangle = \lvert -\rangle$$
* **Faz Kapıları ($S, T$):** $S = \operatorname{diag}(1, i)$ ($\pi/2$ $z$-dönmesi) ve $T = \operatorname{diag}(1, e^{i\pi/4})$ ($\pi/4$ $z$-dönmesi — evrensel hesaplama için kritik).
* **Parametrik Dönme Kapıları ($R_x(\theta), R_y(\theta), R_z(\theta)$):**
  $$R_{\hat{n}}(\theta) = \exp\left(-i\frac{\theta}{2}\hat{\mathbf{n}}\cdot\boldsymbol{\sigma}\right) = \cos\left(\frac{\theta}{2}\right)I - i\sin\left(\frac{\theta}{2}\right)(\hat{\mathbf{n}}\cdot\boldsymbol{\sigma})$$

### 2.2. Çok Kübitli Kapılar ve Evrensellik
Tek kübit kapıları dolanıklık yaratamaz. Bunun için iki kübitli bir kapı gerekir:

$$\text{CNOT} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}$$

Kontrol kübiti $\lvert 1\rangle$ ise hedef kübite $X$ uygular: $\text{CNOT}(H \otimes I)\lvert 00\rangle = \frac{\lvert 00\rangle + \lvert 11\rangle}{\sqrt{2}} = \lvert \Phi^+\rangle$.
**Evrensellik Teoremi:** $\{H, T, \text{CNOT}\}$ kümesi herhangi bir $n$-kübitli üniter işlemi istenen hassasiyette yaklaşık olarak gerçekleştirebilir (**Solovay-Kitaev teoremi**).

---

## 3. Klonlanamazlık Teoremi (No-Cloning Theorem)

Bilinmeyen bir $\lvert\psi\rangle$ kuantum durumunu kopyalayan evrensel bir $\hat{U}$ üniter makinesi ($\hat{U}\lvert\psi\rangle\lvert s\rangle = \lvert\psi\rangle\lvert\psi\rangle$) var olabilir mi? (Wootters ve Zurek, 1982)

**İspat (2 satır):** İki farklı $\lvert\psi\rangle$ ve $\lvert\phi\rangle$ durumu kopyalanabilseydi:
$$\hat{U}\lvert\psi\rangle\lvert s\rangle = \lvert\psi\rangle\lvert\psi\rangle, \qquad \hat{U}\lvert\phi\rangle\lvert s\rangle = \lvert\phi\rangle\lvert\phi\rangle$$
İç çarpım alındığında üniterlik $\langle U a \vert U b \rangle = \langle a \vert b \rangle$ gereği:
$$\langle \psi \vert \phi \rangle = \langle \psi \vert \phi \rangle^2 \implies \langle \psi \vert \phi \rangle \in \{0, 1\}$$
Yani yalnızca **ortogonal** (klasik!) durumlar kopyalanabilir; keyfi bir kuantum durumu kopyalanamaz! Kuantum ışınlama (teleportation) bile orijinal durumu bozarak durum bilgisini iki klasik bit + bir Bell çifti yardımıyla aktarır.

---

## 4. Dekoherans ve Kuantum Hata Düzeltme (QEC)

Gerçek donanımlarda (süperiletken transmon, tuzaklanmış iyon) çevreyle istenmeyen dolanıklık kübitin faz ve enerji bilgisini bozar:
* **$T_1$ (Enerji Durulma Süresi):** $\lvert 1\rangle \to \lvert 0\rangle$ bozunumu.
* **$T_2$ (Faz Bozulum Süresi / Dephasing):** $\alpha\lvert 0\rangle + \beta\lvert 1\rangle$ göreli fazının kaybı ($T_2 \leq 2T_1$).

Klonlama yasak olduğu için basit "3 kopya al, çoğunluk oyuyla düzelt" yapılamaz; bunun yerine bilgi dolanık kod uzayına yayılır. Örneğin **3-kübit bit-çevirme kodu**:

$$\lvert 0_L \rangle = \lvert 000 \rangle, \qquad \lvert 1_L \rangle = \lvert 111 \rangle$$

$\alpha\lvert 000\rangle + \beta\lvert 111\rangle$ durumu ölçülmeksizin yalnızca $Z_1 Z_2$ ve $Z_2 Z_3$ **sendrom parite ölçümleri** ile tek bir kübitteki $X$ hatası tespit edilip düzeltilir (Shor 9-kübit ve Yüzey Kodları — *Surface Codes* — hem $X$ hem $Z$ hatalarını korur).

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [06.2 — Kuantum Dolanıklık, EPR Paradoksu ve Bell Teoremi](02-entanglement-and-bell-theorem.md)
* Sonraki Bölüm: [06.4 — Katı Hal Fiziği ve Yarı İletken Bant Teorisi](04-band-theory-semiconductors.md)
* İlgili Simülasyon: [`simulations/05_bloch_sphere_qubit_evolution.py`](../simulations/05_bloch_sphere_qubit_evolution.py)
