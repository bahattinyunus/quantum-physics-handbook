# 05.2 — Hidrojen Atomu Tam Çözümü

> *"Hidrojen atomunun spektrumunu Schrödinger denkleminden tek bir keyfi parametre eklemeden türetmek, teorik fiziğin en büyük zaferlerinden biridir."*

---

## 1. İki Cisim Probleminden Radyal Denkleme

Kütleleri $m_e$ (elektron) ve $m_p$ (proton) olan iki parçacıklı sistem, kütle merkezi hareketinden ayrılıp **indirgenmiş kütle** $\mu = \frac{m_e m_p}{m_e + m_p} \approx 0.999455\, m_e$ cinsinden tek parçacık problemine indirgenir. Çekici Coulomb potansiyeli:

$$V(r) = -\frac{e^2}{4\pi\varepsilon_0 r}$$

$\psi(r, \theta, \phi) = R_{nl}(r) Y_l^m(\theta, \phi)$ ayrıştırması ve $u(r) = r R(r)$ dönüşümü yapıldığında **Radyal Schrödinger Denklemi** 1 boyutlu etkin potansiyel problemine dönüşür:

$$-\frac{\hbar^2}{2\mu} \frac{d^2 u}{dr^2} + \left[ -\frac{e^2}{4\pi\varepsilon_0 r} + \frac{\hbar^2 l(l+1)}{2\mu r^2} \right] u(r) = E u(r)$$

Parantez içindeki ikinci terim $\frac{\hbar^2 l(l+1)}{2\mu r^2}$ **merkezkaç (centrifugal) bariyeridir**; $l > 0$ durumlarında elektronun çekirdeğe ($r \to 0$) çökmesini engelleyen itici bir etkin potansiyel üretir.

---

## 2. Asimptotik Analiz ve Laguerre Polinomları

Bağlı durumlar ($E < 0$) için $\kappa = \frac{\sqrt{-2\mu E}}{\hbar}$ ve boyutsuz yarıçap $\rho = \kappa r$ tanımlayalım. Ayrıca **Bohr yarıçapı**:

$$a_0 = \frac{4\pi\varepsilon_0 \hbar^2}{\mu e^2} \approx 0.529177 \times 10^{-10}\text{ m} = 0.529\text{ Å}$$

(Sabit çekirdek $m_p \to \infty$ limitinde $\mu \to m_e$ alınır.)

Denklem $\rho \to \infty$ ve $\rho \to 0$ limitlerinde incelendiğinde çözüm şu yapıda olmalıdır:

$$u(\rho) = \rho^{l+1} e^{-\rho} v(\rho)$$

$v(\rho)$ kuvvet serisi olarak açıldığında, dalga fonksiyonunun $\rho \to \infty$'da patlamaması ($L^2$ normalizasyon şartı) için seri sonlu bir $j_{\max} = n_r \geq 0$ (**radyal kuantum sayısı**) teriminde kesilmek zorundadır. **Baş kuantum sayısı** $n \equiv n_r + l + 1$ tanımlandığında kesilme şartı $\kappa a_0 = \frac{1}{n}$ verir!

Buradan **Hidrojen Enerji Spektrumu** elde edilir:

$$E_n = -\frac{\mu e^4}{32\pi^2 \varepsilon_0^2 \hbar^2} \frac{1}{n^2} = -\frac{E_R}{n^2} \approx -\frac{13.6057\text{ eV}}{n^2}, \qquad n = 1, 2, 3, \dots$$

Polinom çözümü **birleşik Laguerre polinomları** $L_{n-l-1}^{2l+1}(2r / n a_0)$ cinsindendir. Tam normalize dalga fonksiyonu:

$$\psi_{nlm}(r, \theta, \phi) = \sqrt{\left(\frac{2}{n a_0}\right)^3 \frac{(n - l - 1)!}{2n [(n + l)!]}} \, e^{-r / (n a_0)} \left(\frac{2r}{n a_0}\right)^l L_{n-l-1}^{2l+1}\left(\frac{2r}{n a_0}\right) Y_l^m(\theta, \phi)$$

---

## 3. Kuantum Sayıları, Dejenerelik ve Orbitaller

Hidrojen atomunun her bağlı durumu üç kuantum sayısıyla $(n, l, m_l)$ belirlenir (spin hariç):
* **Baş Kuantum Sayısı ($n$):** $n = 1, 2, 3, \dots$ — Enerjiyi ve orbital büyüklüğünü belirler.
* **Azimutal / Yörüngesel Kuantum Sayısı ($l$):** $l = 0, 1, \dots, n - 1$ ($s, p, d, f$ alt kabukları) — Açısal momentumu ve orbital şeklini belirler.
* **Manyetik Kuantum Sayısı ($m_l$):** $m_l = -l, \dots, 0, \dots, +l$ — Açısal momentumun $z$-izdüşümünü ve uzaysal yönelimini belirler.

### $n^2$ Dejenereliği (Kaza Dejenereliği)
$E_n$ enerjisi $l$ ve $m_l$'ye bağlı değildir! Belirli bir $n$ seviyesi için toplam yörüngesel durum sayısı:

$$\sum_{l=0}^{n-1} (2l + 1) = n^2$$

(Elektron spini $m_s = \pm 1/2$ eklendiğinde bu dejenerelik $2n^2$ olur; bu da periyodik tablodaki kabuk kapasitelerini $2, 8, 18, 32$ olarak açıklar!) $1/r$ Coulomb potansiyelindeki bu ek $l$-dejenereliği $\text{SO}(4)$ dinamik simetrisinden (Runge-Lenz vektörünün korunumu) kaynaklanır.

### Radyal Olasılık Yoğunluğu
Elektronun çekirdekten $r$ ile $r+dr$ arasındaki ince küresel kabukta bulunma olasılığı:

$$P_{nl}(r) \, dr = 4\pi r^2 \lvert R_{nl}(r) \rvert^2 \, dr$$

Örneğin $1s$ ($n=1, l=0$) taban durumunda $R_{10}(r) = 2 a_0^{-3/2} e^{-r/a_0}$ olup $dP_{10}/dr = 0$ denklemi en olası yarıçapı tam olarak $r_{\text{en olası}} = a_0$ verir; ortalama yarıçap ise $\langle r \rangle_{10} = \frac{3}{2}a_0$'dır.

---

## 4. Hidrojen Spektrum Serileri ve Sayısal Örnek

Elektron $n_i$ seviyesinden $n_f < n_i$ seviyesine indiğinde salınan fotonun enerjisi ve dalga boyu (**Rydberg Formülü**):

$$\frac{1}{\lambda} = R_\infty \left( \frac{1}{n_f^2} - \frac{1}{n_i^2} \right), \qquad R_\infty = \frac{13.6057\text{ eV}}{hc} \approx 1.09737 \times 10^7\text{ m}^{-1}$$

* **Lyman Serisi ($n_f = 1$):** Morötesi (UV) — $n_i = 2 \to 1$ (**Lyman-$\alpha$**): $\Delta E = 13.6(1 - 1/4) = 10.2\text{ eV}$, $\lambda \approx 121.6\text{ nm}$.
* **Balmer Serisi ($n_f = 2$):** Görünür ışık — $n_i = 3 \to 2$ (**$\text{H}_\alpha$ kırmızı çizgisi**): $\Delta E = 13.6(1/4 - 1/9) = 1.889\text{ eV}$, $\lambda \approx 656.3\text{ nm}$.
* **Paschen Serisi ($n_f = 3$):** Kızılötesi (IR).

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [05.1 — Açısal Momentum Cebiri ve Küresel Harmonikler](01-angular-momentum-and-spherical-harmonics.md)
* Sonraki Bölüm: [05.3 — Elektron Spini, Pauli Matrisleri ve Özdeş Parçacıklar](03-spin-pauli-matrices-and-fermions.md)
* İlgili Simülasyon: [`simulations/04_hydrogen_orbitals_3d.py`](../simulations/04_hydrogen_orbitals_3d.py)
