# 05.3 — Elektron Spini, Pauli Matrisleri ve Özdeş Parçacıklar

> *"Doğada iki tamamen özdeş fermiyon aynı kuantum durumunu asla işgal edemez; maddenin kararlılığı ve kimyasal çeşitlilik bu ilkenin doğrudan eseridir."*  
> — **Wolfgang Pauli**

---

## 1. Stern-Gerlach Deneyi ve İçsel Spin

1922'de Otto Stern ve Walther Gerlach, en dış kabuğunda tek $5s$ ($l = 0$) elektronu bulunan nötr gümüş (Ag) atomlarını homojen olmayan bir manyetik alandan ($\partial B_z / \partial z \neq 0$) geçirdiler. Klasik fizik sürekli bir dikey çizgi, yörüngesel açısal momentum ($l = 0$) ise tek bir orta nokta öngörüyordu. Ancak ekranda **iki keskin nokta** oluştu!

1925'te Uhlenbeck ve Goudsmit elektronun uzaysal dönmeden bağımsız, tamamen kuantum mekaniksel bir içsel açısal momentuma (**spin**, $s = 1/2$) sahip olduğunu gösterdi. Spin bileşenleri $\pm\frac{\hbar}{2}$ olmak üzere yalnızca iki değer alır:

$$\hat{S}^2 \lvert s, m_s \rangle = \hbar^2 s(s+1) \lvert s, m_s \rangle = \frac{3}{4}\hbar^2 \lvert \tfrac{1}{2}, m_s \rangle, \qquad \hat{S}_z \lvert \tfrac{1}{2}, \pm \tfrac{1}{2} \rangle = \pm\frac{\hbar}{2} \lvert \tfrac{1}{2}, \pm \tfrac{1}{2} \rangle$$

---

## 2. Spin-$1/2$ Spinor Uzayı ($\mathbb{C}^2$) ve Pauli Matrisleri

Spin-$1/2$ parçacığının durumu 2 boyutlu $\mathbb{C}^2$ uzayında bir **spinor** $\chi = \alpha \chi_+ + \beta \chi_-$ ($\chi_+ = \binom{1}{0}$, $\chi_- = \binom{0}{1}$) ile temsil edilir. Spin operatörleri $\hat{\mathbf{S}} = \frac{\hbar}{2}\boldsymbol{\sigma}$ formunda **Pauli Matrisleri** cinsinden yazılır:

$$\sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \sigma_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \qquad \sigma_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$$

### Temel Cebirsel Özellikler ($\text{SU}(2)$ Grubu)
1. **Hermityen ve Üniterlik:** $\sigma_i^\dagger = \sigma_i$ ve $\sigma_i^2 = I_2$ (özdeğerler $\pm 1$, iz $\operatorname{Tr}(\sigma_i) = 0$, determinant $\det(\sigma_i) = -1$).
2. **Komütasyon ve Antikomütasyon:**
   $$[\sigma_i, \sigma_j] = 2i \epsilon_{ijk} \sigma_k, \qquad \{\sigma_i, \sigma_j\} = 2 \delta_{ij} I_2$$
3. **$\hat{\mathbf{n}}$ Yönünde Spin Projeksiyonu:** Herhangi bir $\hat{\mathbf{n}} = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$ birim vektörü boyunca spin matrisi $\sigma_n = \hat{\mathbf{n}}\cdot\boldsymbol{\sigma}$ olup, $+1$ özvektörü:
   $$\lvert \hat{\mathbf{n}}_+ \rangle = \begin{pmatrix} \cos(\theta/2) \\ e^{i\phi}\sin(\theta/2) \end{pmatrix}$$
   **Not:** $\theta = 2\pi$ dönmesi spinoru $\chi \to -\chi$ işaret değişimine uğratır; spinorlar ancak $4\pi$ dönmesinde özdeş hale gelir!
4. **Larmor Presesyonu:** Sabit $\mathbf{B} = B_0 \hat{\mathbf{z}}$ manyetik alanı altında etkileşim Hamiltonyeni $\hat{H} = -\boldsymbol{\mu}\cdot\mathbf{B} = \omega_0 \hat{S}_z$ ($\omega_0 = \frac{g e B_0}{2 m_e}$, elektron için $g \approx 2.0023$) olduğundan spin beklenen değeri $\omega_0$ Larmor frekansıyla manyetik alan çevresinde presesyon yapar (**NMR ve Tıbbi MRI görüntülemenin temeli**).

---

## 3. Açısal Momentumların Toplanması ($\mathbf{J} = \mathbf{L} + \mathbf{S}$)

Bir atomda yörüngesel ve spin açısal momentumlar birleşerek **toplam açısal momentumu** oluşturur: $\hat{\mathbf{J}} = \hat{\mathbf{L}} + \hat{\mathbf{S}}$.
Toplam kuantum sayısı $j$ şu aralığı tarar (**Üçgen Kuralı**):

$$\lvert l - s \rvert \leq j \leq l + s \quad (\text{1'er adımla})$$

Tek elektron ($s = 1/2$) için $l > 0$ iken $j = l \pm \frac{1}{2}$ mümkündür. Bu durum **spin-yörünge etkileşimi** ($\hat{H}_{\text{SO}} \propto \hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$) ile ince yapı (fine structure) yarılmasına yol açar (ör. Sodyum $D_1$ ve $D_2$ sarı çizgi ikilisi).

---

## 4. Özdeş Parçacıklar ve Pauli Dışlama İlkesi

Klasik mekanikte özdeş iki elektronu bile başlangıç konumlarını izleyerek ayırt edebiliriz. Kuantum mekaniğinde dalga paketleri örtüştüğünde parçacıklar temel düzeyde **ayırt edilemezdir (indistinguishable)**.

İki parçacıklı sistemin değişim (permütasyon) operatörü $\hat{P}_{12}\Psi(\mathbf{r}_1, s_1; \mathbf{r}_2, s_2) = \Psi(\mathbf{r}_2, s_2; \mathbf{r}_1, s_1)$ için $\hat{P}_{12}^2 = \hat{I}$ olduğundan özdeğerleri yalnızca $\pm 1$ olabilir:

1. **Bozonlar (Tam sayı spin: $s = 0, 1, 2, \dots$; foton, gluon, $\text{He}^4$):**
   Toplam dalga fonksiyonu değişim altında **simetriktir**: $\hat{P}_{12}\Psi_S = +\Psi_S$. Birden fazla bozon aynı kuantum durumunda yoğunlaşabilir (**Bose-Einstein Yoğuşması, Lazerler**).
2. **Fermiyonlar (Yarım tam sayı spin: $s = 1/2, 3/2, \dots$; elektron, proton, kuark):**
   Toplam dalga fonksiyonu değişim altında **antisimetriktir**: $\hat{P}_{12}\Psi_A = -\Psi_A$.

### Slater Determinantı ve Pauli Dışlama İlkesi
$N$ adet etkileşimsiz fermiyon için tek parçacık spin-orbitalleri $\{\phi_1, \dots, \phi_N\}$ kullanılarak antisimetrik dalga fonksiyonu **Slater Determinantı** ile kurulur:

$$\Psi(1, 2, \dots, N) = \frac{1}{\sqrt{N!}} \begin{vmatrix} \phi_1(1) & \phi_2(1) & \cdots & \phi_N(1) \\ \phi_1(2) & \phi_2(2) & \cdots & \phi_N(2) \\ \vdots & \vdots & \ddots & \vdots \\ \phi_1(N) & \phi_2(N) & \cdots & \phi_N(N) \end{vmatrix}$$

Eğer iki fermiyon aynı tek-parçacık durumunu ($\phi_i = \phi_j$) işgal ederse determinantın iki sütunu özdeş olur ve $\Psi \equiv 0$ çıkar! İşte bu **Pauli Dışlama İlkesi**dir:
* Elektronları en düşük enerji kabuğuna yığılmaktan alıkoyarak periyodik tablonun kimyasal kabuklarını oluşturur.
* Beyaz cüce ve nötron yıldızlarının kütle çekimine karşı çökmesini engelleyen **dejenere basınç** kaynağını üretir.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [05.2 — Hidrojen Atomu Tam Çözümü](02-hydrogen-atom-exact-solution.md)
* Sonraki Bölüm: [06.1 — Pertürbasyon Teorisi ve Fermi'nin Altın Kuralı](../06-applied-quantum/01-perturbation-theory.md)
* İlgili Simülasyon: [`simulations/05_bloch_sphere_qubit_evolution.py`](../simulations/05_bloch_sphere_qubit_evolution.py)
