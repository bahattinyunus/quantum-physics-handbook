# 02.1 — Dalga Fonksiyonunun Postülatları ve Born Yorumu

> *"Parçacığın kendisinin hareketi bir dalga alanının kılavuzluğunda belirlenir; ancak bu dalga fiziksel bir enerji dalgası değil, bir olasılık dalgasıdır."*  
> — **Max Born**, *Zeitschrift für Physik* (1926)

---

## 1. Kuantum Durumunun Temsili ve $L^2$ Uzayı

Klasik mekanikte bir parçacığın $t$ anındaki durumu konum $\mathbf{r}(t)$ ve momentum $\mathbf{p}(t)$ vektörleriyle tamamen belirlenir. Kuantum mekaniğinde ise sistemin tüm erişilebilir bilgisi kompleks değerli bir **dalga fonksiyonu (wavefunction)** $\Psi(\mathbf{r}, t) \in \mathbb{C}$ içinde kodlanır.

Matematiksel olarak fiziksel bir dalga fonksiyonu, karesi integrallenebilir fonksiyonlar uzayı olan $L^2(\mathbb{R}^3)$ Hilbert uzayının bir elemanıdır:

$$\Psi(\cdot, t) \in L^2(\mathbb{R}^3) \iff \int_{\mathbb{R}^3} \lvert \Psi(\mathbf{r}, t) \rvert^2 \, d^3\mathbf{r} < \infty$$

---

## 2. Born Olasılık Yorumu ve Normalizasyon

1926'da Max Born, dalga fonksiyonunun bizzat kendisinin ölçülebilir bir fiziksel büyüklük olmadığını, modül karesinin **olasılık yoğunluğu** verdiğini ortaya koydu:

$$\rho(\mathbf{r}, t) = \lvert \Psi(\mathbf{r}, t) \rvert^2 = \Psi^*(\mathbf{r}, t)\Psi(\mathbf{r}, t)$$

Parçacığın $t$ anında sonsuz küçük $d^3\mathbf{r}$ hacim elemanında bulunma olasılığı $\rho(\mathbf{r}, t)\, d^3\mathbf{r}$'dir. Parçacığın uzayın herhangi bir yerinde bulunma olasılığı kesin ($1$) olmak zorunda olduğundan **normalizasyon koşulu** sağlanmalıdır:

$$\int_{-\infty}^{\infty} \lvert \Psi(\mathbf{r}, t) \rvert^2 \, d^3\mathbf{r} = 1$$

Normalizasyon sabiti $A$ belirlendikten sonra bile $\Psi$ üzerinde global bir kompleks faz faktörü $e^{i\alpha}$ ($\alpha \in \mathbb{R}$) fiziksel olasılıkları değiştirmez; ancak iki durumun toplamındaki **göreli faz** ($\psi_1 + e^{i\alpha}\psi_2$) girişim desenini doğrudan belirler.

---

## 3. Fiziksel Kabul Edilebilirlik (Admissibility) Şartları

Her matematiksel fonksiyon geçerli bir kuantum durumunu temsil edemez. Bir $\psi(x)$ dalga fonksiyonunun fiziksel olabilmesi için şu koşulları sağlaması gerekir:

1. **Tek Değerlilik (Single-valued):** Uzayın her noktasında olasılık yoğunluğu tek ve belirsizsiz tanımlanmalıdır.
2. **Süreklilik:** $\psi(x)$ her yerde sürekli olmalıdır. Sonlu potansiyel sıçramalarında $\frac{d\psi}{dx}$ de süreklidir (yalnızca sonsuz potansiyel duvarı veya Dirac delta potansiyeli gibi idealleştirmelerde birinci türevde sıçrama görülür).
3. **Karesi İntegrallenebilirlik ($L^2$):** Sınırda $\lim_{\lvert x \rvert \to \infty} \psi(x) = 0$ olmalıdır (bağlı durumlar için). Saçılma durumları (düzlem dalgalar $e^{ikx}$) $L^2$ uzayında değildir; Dirac delta normalizasyonu veya dalga paketleri ile işlenirler.

---

## 4. Beklenen Değerler ve İstatistiksel Dağılım

Tek bir ölçümde parçacık belirli bir yerde yakalanır (ölçüm çöküşü); aynı durumda hazırlanmış çok sayıda özdeş sistem (ensemble) üzerinde ölçüm yapıldığında elde edilen ortalama sonuca **beklenen değer (expectation value)** denir.

1 boyutlu konum beklenen değeri:

$$\langle x \rangle = \int_{-\infty}^{\infty} x \lvert \Psi(x, t) \rvert^2 \, dx = \int_{-\infty}^{\infty} \Psi^*(x, t) \, \hat{x} \, \Psi(x, t) \, dx$$

Konum uzayında momentum operatörü $\hat{p} = -i\hbar \frac{\partial}{\partial x}$ olduğundan momentumun beklenen değeri:

$$\langle p \rangle = \int_{-\infty}^{\infty} \Psi^*(x, t) \left( -i\hbar \frac{\partial}{\partial x} \right) \Psi(x, t) \, dx$$

Herhangi bir $\hat{Q}(x, p)$ gözlenebilirinin beklenen değeri ve standart sapması (belirsizliği):

$$\langle Q \rangle = \int_{-\infty}^{\infty} \Psi^* \hat{Q} \Psi \, dx, \qquad \sigma_Q = \sqrt{\langle Q^2 \rangle - \langle Q \rangle^2}$$

---

## 5. Çözümlü Örnek: Gauss Dalga Fonksiyonu Normalizasyonu

$t = 0$ anında $\Psi(x, 0) = A e^{-a x^2}$ ($a > 0$) şeklinde bir Gauss paketi verilsin.

1. **Normalizasyon Sabiti $A$:**
   $$1 = \lvert A \rvert^2 \int_{-\infty}^{\infty} e^{-2a x^2} \, dx = \lvert A \rvert^2 \sqrt{\frac{\pi}{2a}} \implies A = \left(\frac{2a}{\pi}\right)^{1/4}$$
2. **Konum Ortalaması ve Varyansı:**
   Simetri nedeniyle $x \lvert \Psi \rvert^2$ tek fonksiyondur, dolayısıyla $\langle x \rangle = 0$.
   $$\langle x^2 \rangle = \sqrt{\frac{2a}{\pi}} \int_{-\infty}^{\infty} x^2 e^{-2a x^2} \, dx = \sqrt{\frac{2a}{\pi}} \cdot \frac{1}{4a}\sqrt{\frac{\pi}{2a}} = \frac{1}{4a}$$
   Buradan $\sigma_x = \frac{1}{2\sqrt{a}}$.
3. **Momentum Belirsizliği:**
   $\langle p \rangle = 0$ (gerçel fonksiyonun türevi $\int \psi \psi' dx = 0$). $\hat{p}^2 = -\hbar^2 \frac{d^2}{dx^2}$ uygulanırsa $\langle p^2 \rangle = \hbar^2 a$, yani $\sigma_p = \hbar\sqrt{a}$.
4. **Belirsizlik Çarpımı:**
   $$\sigma_x \sigma_p = \left(\frac{1}{2\sqrt{a}}\right)(\hbar\sqrt{a}) = \frac{\hbar}{2}$$
   Gauss dalga paketi Heisenberg belirsizlik sınırını **minimum değerde** ($\hbar/2$) doyuran özel durumdur.

---

## 6. Mühendislik ve Sistem Bağlantısı

* **Sayısal Grid Normalizasyonu:** Hesaplamalı fizik çözücülerinde (ör. sonlu farklar veya Split-Step Fourier) olasılık toplamının $\sum_j \lvert \psi_j \rvert^2 \Delta x = 1$ olarak korunması çözücünün kararlılık (unitarity) ölçütüdür.
* **Kuantum Mekaniğinde Süperpozisyon:** Lineerlik sayesinde $\Psi = c_1\psi_1 + c_2\psi_2$ ($\lvert c_1 \rvert^2 + \lvert c_2 \rvert^2 = 1$) yeni ve geçerli bir kuantum durumudur.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [01.3 — De Broglie Hipotezi ve Dalga-Parçacık İkiliği](../01-foundations/03-wave-particle-duality.md)
* Sonraki Bölüm: [02.2 — Schrödinger Denkleminin Türetimi (TDSE & TISE)](02-schrodinger-equation-derivation.md)
* İlgili Kod: [`simulations/01_tise_finite_difference_1d.py`](../simulations/01_tise_finite_difference_1d.py)
