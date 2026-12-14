# 02.2 — Schrödinger Denkleminin Türetimi (TDSE & TISE)

> *"Bu denklemin muazzam başarısı, tüm kimyanın ve fiziğin büyük bir bölümünün altında yatan temel matematiksel yasaların tamamen bilindiğini göstermesidir."*  
> — **Paul A. M. Dirac**, *Proceedings of the Royal Society A* (1929)

---

## 1. Sezgisel Türetim (Düzlem Dalga Yaklaşımı)

Schrödinger denklemi klasik mekanikten katı bir teorem gibi "ispatlanmaz", tıpkı Newton'ın $\mathbf{F} = m\mathbf{a}$ yasası gibi doğanın temel bir **postülatı** olarak kabul edilir; ancak de Broglie bağıntıları ve enerji korunumundan doğrudan motive edilebilir.

$E = \hbar\omega$ ve $p = \hbar k$ bağıntılarına uyan tek boyutlu bir serbest düzlem dalga düşünelim:

$$\Psi(x, t) = A e^{i(kx - \omega t)} = A e^{\frac{i}{\hbar}(px - Et)}$$

Zamana göre birinci türev ve konuma göre ikinci türev alındığında:

$$i\hbar \frac{\partial \Psi}{\partial t} = E \Psi, \qquad -\frac{\hbar^2}{2m} \frac{\partial^2 \Psi}{\partial x^2} = \frac{p^2}{2m} \Psi$$

Klasik Hamiltonyen $H = T + V = \frac{p^2}{2m} + V$ üzerinden **kanonik kuantizasyon** kuralları uygulandığında:

$$E \longrightarrow i\hbar \frac{\partial}{\partial t}, \qquad \mathbf{p} \longrightarrow -i\hbar \nabla$$

Dış bir $V(\mathbf{r}, t)$ potansiyeli eklendiğinde **Zamana Bağlı Schrödinger Denklemi (TDSE)** elde edilir:

$$i\hbar \frac{\partial \Psi(\mathbf{r}, t)}{\partial t} = \left[ -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r}, t) \right] \Psi(\mathbf{r}, t) = \hat{H}\Psi(\mathbf{r}, t)$$

**Kritik Özellikler:**
* Zamana göre **birinci mertebeden** olduğu için başlangıç koşulu $\Psi(\mathbf{r}, 0)$ tüm geleceği deterministik olarak belirler (olasılık korunumunu garanti eder).
* **Lineerdir:** $\Psi_1$ ve $\Psi_2$ çözümse $c_1\Psi_1 + c_2\Psi_2$ de çözümdür (süperpozisyon ilkesinin kaynağı).
* **$i$ katsayısı zorunludur:** Denklemin salınımlı dalga çözümleri vermesini ve normun sabit kalmasını sağlar.

---

## 2. Zamandan Bağımsız Schrödinger Denklemi (TISE)

Potansiyelin zamana bağlı olmadığı durumlarda ($V = V(\mathbf{r})$) **değişkenlere ayırma (separation of variables)** yöntemi uygulanır:

$$\Psi(\mathbf{r}, t) = \psi(\mathbf{r}) \varphi(t)$$

TDSE içine yerleştirip her iki tarafı $\psi(\mathbf{r})\varphi(t)$ ile böldüğümüzde sol taraf yalnızca $t$'ye, sağ taraf yalnızca $\mathbf{r}$'ye bağlı olur. Bu nedenle ikisi de bir $E$ ayırma sabitine eşit olmalıdır:

$$\frac{i\hbar}{\varphi(t)} \frac{d\varphi(t)}{dt} = E = \frac{1}{\psi(\mathbf{r})}\left[ -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r}) \right]\psi(\mathbf{r})$$

1. **Zamansal Çözüm:**
   $$\varphi(t) = e^{-iEt/\hbar}$$
2. **Uzaysal Çözüm — Zamandan Bağımsız Schrödinger Denklemi (TISE):**
   $$\hat{H}\psi(\mathbf{r}) = E\psi(\mathbf{r})$$

Bu denklem, $\hat{H}$ Hamiltonyen operatörünün **özdeğer problemidir**: $E$ enerji özdeğeri, $\psi(\mathbf{r})$ ise enerji özdurumudur.

---

## 3. Durağan Durumlar ve Genel Zaman Evrimi

$\Psi_n(\mathbf{r}, t) = \psi_n(\mathbf{r}) e^{-i E_n t / \hbar}$ çözümlerine **durağan durumlar (stationary states)** denir, çünkü:
* Olasılık yoğunluğu zamandan bağımsızdır: $\lvert \Psi_n(\mathbf{r}, t) \rvert^2 = \lvert \psi_n(\mathbf{r}) \rvert^2$.
* Zamandan bağımsız her $\hat{Q}$ gözlenebilirinin beklenen değeri sabittir: $\langle Q \rangle = \int \psi_n^* \hat{Q} \psi_n \, d^3\mathbf{r}$.

Ancak gerçek bir kuantum sistemi genellikle tek bir özdurumda değil, özdurumların lineer birleşimindedir:

$$\Psi(\mathbf{r}, t) = \sum_{n=1}^{\infty} c_n \psi_n(\mathbf{r}) e^{-i E_n t / \hbar}, \qquad c_n = \int \psi_n^*(\mathbf{r}) \Psi(\mathbf{r}, 0) \, d^3\mathbf{r}$$

Burada $\sum_n \lvert c_n \rvert^2 = 1$ olup $\lvert c_n \rvert^2$, bir enerji ölçümünde $E_n$ değerinin bulunma olasılığıdır.

---

## 4. Çözümlü Örnek: İki Durumlu Süperpozisyonda Kuantum Vuruşu

Bir sistem $t=0$'da $\Psi(x, 0) = \frac{1}{\sqrt{2}}\left[\psi_1(x) + \psi_2(x)\right]$ eşit süperpozisyonunda hazırlansın ($E_1 \neq E_2$).

$t$ anındaki durum:
$$\Psi(x, t) = \frac{1}{\sqrt{2}}\left[\psi_1(x)e^{-iE_1 t/\hbar} + \psi_2(x)e^{-iE_2 t/\hbar}\right]$$

Olasılık yoğunluğu hesaplandığında faz farkı girişim terimi üretir:
$$\lvert \Psi(x, t) \rvert^2 = \frac{1}{2}\left[ \psi_1^2(x) + \psi_2^2(x) + 2\psi_1(x)\psi_2(x) \cos\left(\frac{E_2 - E_1}{\hbar} t\right) \right]$$

Görüldüğü gibi farklı enerji seviyelerinin süperpozisyonu, parçacığın olasılık bulutunun Bohr frekansı $\omega_{21} = \frac{E_2 - E_1}{\hbar}$ ile uzayda **salınım yapmasına** yol açar. Kuantum saatleri (atomik saatler) ve kübit Rabi salınımları doğrudan bu girişim mekanizmasıyla çalışır.

---

## 5. Mühendislik ve Sayısal Uygulama

* **Matris Özdeğer Ayrıklaştırması (TISE):** 1D sonlu farklar ağında $-\frac{\hbar^2}{2m}\frac{d^2}{dx^2} + V(x)$ operatörü simetrik üç-köşegen (tridiagonal) bir matrise dönüşür ve `scipy.linalg.eigh_tridiagonal` ile $\mathcal{O}(N^2)$ veya daha hızlı şekilde çözülür.
* **Split-Step Fourier Yöntemi (TDSE):** Zaman evrim operatörü $\exp(-i\hat{H}\Delta t/\hbar)$, kinetik kısım momentum uzayında (FFT ile) ve potansiyel kısım konum uzayında uygulanarak ikinci mertebeden doğrulukla entegre edilir.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [02.1 — Dalga Fonksiyonunun Postülatları](01-wavefunction-postulates.md)
* Sonraki Bölüm: [02.3 — Olasılık Akısı, Süreklilik Denklemi ve Ehrenfest Teoremi](03-probability-current-and-ehrenfest.md)
* İlgili Simülasyonlar: [`01_tise_finite_difference_1d.py`](../simulations/01_tise_finite_difference_1d.py) | [`02_tdse_split_step_fourier.py`](../simulations/02_tdse_split_step_fourier.py)
