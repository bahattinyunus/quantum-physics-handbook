# 03.1 — Sonsuz ve Sonlu Potansiyel Kuyuları (Ve Serbest Dalga Paketleri)

> *"Bir parçacığı daha küçük bir kutuya hapsetmeye çalıştığınızda, belirsizlik ilkesi uyarınca momentumu artar ve sıfır noktası enerjisi yukarı fırlar."*  
> — **Richard P. Feynman**

---

## 1. Serbest Parçacık ve Gauss Dalga Paketinin Yayılması

Potansiyelin her yerde $V(x) = 0$ olduğu serbest parçacık için TISE $-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} = E\psi$ denkleminin çözümü $\psi_k(x) = e^{ikx}$ ($E = \frac{\hbar^2 k^2}{2m}$) şeklindedir. Ancak bu düzlem dalga normalize edilemez; fiziksel bir serbest parçacık Fourier integraliyle bir **Gauss dalga paketi** olarak kurulur:

$$\Psi(x, 0) = \left(\frac{1}{2\pi \sigma_0^2}\right)^{1/4} \exp\left(-\frac{x^2}{4\sigma_0^2} + i k_0 x\right)$$

$t$ anındaki zaman evrimi hesaplandığında olasılık yoğunluğunun merkezi klasik hızla $x_c(t) = \frac{\hbar k_0}{m} t$ hareket ederken genişliği şu yasayla büyür:

$$\sigma_x(t) = \sigma_0 \sqrt{1 + \left(\frac{\hbar t}{2 m \sigma_0^2}\right)^2}$$

Bu yayılma (**kuantum dispersiyonu**), paketteki hızlı bileşenlerin yavaş bileşenlerden daha uzağa ilerlemesinden kaynaklanır.

---

## 2. Sonsuz Potansiyel Kuyusu (Particle in a Box)

### 2.1. 1 Boyutlu Kuyu
$0 < x < L$ aralığında $V(x) = 0$, dışarıda $V(x) = \infty$ olsun. Duvarların dışında $\psi(x) = 0$ olmak zorundadır. Süreklilik gereği sınır koşulları $\psi(0) = \psi(L) = 0$ olur.

Kuyu içi genel çözüm $\psi(x) = A\sin(kx) + B\cos(kx)$ ($k = \sqrt{2mE}/\hbar$):
* $\psi(0) = 0 \implies B = 0$.
* $\psi(L) = 0 \implies \sin(kL) = 0 \implies k_n = \frac{n\pi}{L}, \quad n = 1, 2, 3, \dots$

Normalize edilmiş özdurumlar ve kuantize özenerjiler:

$$\psi_n(x) = \sqrt{\frac{2}{L}} \sin\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{n^2 \pi^2 \hbar^2}{2 m L^2} = n^2 E_1$$

**Temel Özellikler:**
* $n = 0$ durumu $\psi \equiv 0$ vereceğinden yasaktır; dolayısıyla parçacığın en düşük enerjisi $E_1 > 0$ (**sıfır noktası enerjisi**) olur.
* Özdurumlar ortonormaldir: $\int_0^L \psi_m(x)\psi_n(x) \, dx = \delta_{mn}$.
* Art arda gelen $n$ ve $n+1$ seviyeleri arasındaki enerji farkı $\Delta E \propto (2n+1)/L^2$ şeklinde büyür.

### 2.2. 2D ve 3D Kutu Modelleri ve Dejenerelik (Yozlaşma)
Kenar uzunlukları $L_x, L_y, L_z$ olan 3 boyutlu kutuda değişkenlere ayırma ile:

$$\psi_{n_x n_y n_z}(x,y,z) = \sqrt{\frac{8}{L_x L_y L_z}} \sin\left(\frac{n_x \pi x}{L_x}\right)\sin\left(\frac{n_y \pi y}{L_y}\right)\sin\left(\frac{n_z \pi z}{L_z}\right)$$
$$E_{n_x n_y n_z} = \frac{\pi^2 \hbar^2}{2m}\left( \frac{n_x^2}{L_x^2} + \frac{n_y^2}{L_y^2} + \frac{n_z^2}{L_z^2} \right)$$

Küp kutuda ($L_x = L_y = L_z = L$) simetri nedeniyle farklı kuantum sayıları aynı enerjiyi üretebilir (**dejenerelik / yozlaşma**). Örneğin $(1,1,2), (1,2,1), (2,1,1)$ durumlarının tümü $6 E_1$ enerjisine sahiptir (3 katlı dejenere).

---

## 3. Sonlu Potansiyel Kuyusu ve Sızma Dalgaları

Gerçek dünyada sonsuz duvar yoktur. $-a < x < a$ aralığında $V(x) = -V_0$ (veya dışarıda $+V_0$, içeride $0$) şeklinde simetrik sonlu kuyu ele alalım ($E < V_0$ bağlı durumları için).

Potansiyel $V(-x) = V(x)$ çift simetrik olduğundan çözümler **kesin pariteye (even / odd)** sahiptir:
* Kuyu içi ($|x| < a$): $k = \frac{\sqrt{2mE}}{\hbar}$ ile $\cos(kx)$ (çift) veya $\sin(kx)$ (tek).
* Klasik olarak yasak bölge ($|x| > a$): $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$ ile üstel sönümlü (**evanescent**) dalgalar:
  $$\psi(|x| > a) = C e^{-\kappa |x|}$$

$x = a$ noktasında $\psi$ ve $\psi'$ sürekliliği uygulandığında enerji seviyelerini veren **aşkın (transcendental) denklemler** elde edilir. $z = k a$ ve $z_0 = \frac{a}{\hbar}\sqrt{2mV_0}$ boyutsuz parametreleriyle:

$$\tan z = \sqrt{\left(\frac{z_0}{z}\right)^2 - 1} \quad (\text{Çift parite}), \qquad -\cot z = \sqrt{\left(\frac{z_0}{z}\right)^2 - 1} \quad (\text{Tek parite})$$

**Önemli Sonuç:** 1D simetrik sonlu kuyu ne kadar sığ olursa olsun ($V_0 \to 0^+$), çift pariteli **en az bir bağlı durum** her zaman mevcuttur!

---

## 4. Sayısal Örnek: Nanometre Ölçekli Kuantum Kuyusu

Bir GaAs yarı iletken kuantum kuyusunda etkin elektron kütlesi $m^* = 0.067 m_e$ ve kuyu genişliği $L = 10\text{ nm}$ olsun. Sonsuz kuyu yaklaşımıyla temel durum enerjisi:

$$E_1 = \frac{\pi^2 \hbar^2}{2 (0.067 m_e) (10 \times 10^{-9}\text{ m})^2} \approx 0.056\text{ eV} = 56\text{ meV}$$

$E_2 = 4 E_1 \approx 224\text{ meV}$, geçiş enerjisi $\Delta E = E_2 - E_1 \approx 168\text{ meV}$ olup kızılötesi ($\lambda \approx 7.4\,\mu\text{m}$) foton salınımına karşılık gelir (**Kuantum Kaskat Lazerler**).

---

## 5. Mühendislik ve Sistem Bağlantısı

* **Kuantum Noktaları (QLED Ekranlar):** Parçacığın 3 boyutta hapsedildiği nano-kristallerde $E_n \propto 1/L^2$ yasası sayesinde yalnızca kristal çapını değiştirerek kırmızıdan maviye istenen renkte ışık üretilir.
* **Kuantum Kuyusu Lazerleri:** Fiber optik haberleşmedeki lazer diyotların aktif katmanları elektronları ince potansiyel kuyularına hapsederek eşik akımını düşürür.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [02.3 — Olasılık Akısı, Süreklilik Denklemi ve Ehrenfest Teoremi](../02-wave-mechanics/03-probability-current-and-ehrenfest.md)
* Sonraki Bölüm: [03.2 — Kuantum Tünelleme ve WKB Yaklaşımı](02-quantum-tunneling-wkb.md)
* İlgili Simülasyon: [`simulations/01_tise_finite_difference_1d.py`](../simulations/01_tise_finite_difference_1d.py)
