# 03.2 — Kuantum Tünelleme ve WKB Yaklaşımı

> *"Klasik fizikte bir top tepeyi aşacak kinetik enerjiye sahip değilse geri yuvarlanır; kuantum dünyasında ise dalga fonksiyonu tepenin içinden sızarak öbür tarafta belirir."*

---

## 1. Dikdörtgen Potansiyel Bariyerinden Geçiş (Tam Çözüm)

$0 \leq x \leq a$ aralığında yüksekliği $V_0$ olan dikdörtgen bir potansiyel bariyerine soldan $E$ enerjisiyle gelen bir parçacık düşünelim:
* **Bölge I ($x < 0$):** $\psi_I(x) = e^{ikx} + r e^{-ikx}$, burada $k = \frac{\sqrt{2mE}}{\hbar}$.
* **Bölge III ($x > a$):** $\psi_{III}(x) = t e^{ikx}$.

### 1.1. Tünelleme Rejimi ($0 < E < V_0$)
Klasik olarak parçacığın bariyer içine girmesi yasaktır; ancak Bölge II'de ($0 \leq x \leq a$) Schrödinger denklemi $\frac{d^2\psi}{dx^2} = \kappa^2 \psi$ ($\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$) şeklini alır ve çözümü:

$$\psi_{II}(x) = C e^{\kappa x} + D e^{-\kappa x}$$

$x = 0$ ve $x = a$ sınırlarında $\psi$ ve $\psi'$ sürekliliği çözülerek iletim genliği $t$ ve **iletim (geçiş) katsayısı** $T = \lvert t \rvert^2$ elde edilir:

$$T(E) = \left[ 1 + \frac{V_0^2}{4 E (V_0 - E)} \sinh^2(\kappa a) \right]^{-1}$$

Yansıma katsayısı ise olasılık akısı korunumu gereği $R = 1 - T$'dir.

**Kalın/Yüksek Bariyer Limiti ($\kappa a \gg 1$):**
$\sinh(\kappa a) \approx \frac{1}{2}e^{\kappa a}$ olduğundan geçiş olasılığı bariyer genişliği ve $\sqrt{V_0 - E}$ ile **üstel olarak azalır**:

$$T(E) \approx \frac{16 E (V_0 - E)}{V_0^2} e^{-2 \kappa a}$$

### 1.2. Kritik Enerji ($E = V_0$) ve Bariyer Üstü Rezonans ($E > V_0$)
* **$E = V_0$ limiti ($\kappa \to 0$):**
  $$T(V_0) = \left[ 1 + \frac{m V_0 a^2}{2 \hbar^2} \right]^{-1}$$
* **$E > V_0$ durumu:** Bölge II'de dalga sayısı $q = \frac{\sqrt{2m(E - V_0)}}{\hbar}$ gerçeldir ve $\sinh(iqa) = i\sin(qa)$ dönüşümüyle:
  $$T(E) = \left[ 1 + \frac{V_0^2}{4 E (E - V_0)} \sin^2(qa) \right]^{-1}$$
  Klasik fizikte $E > V_0$ iken $T = 1$ beklenir; ancak kuantum mekaniğinde bariyerin ön ve arka kenarlarından yansıyan dalgalar nedeniyle $T < 1$ olabilir. Yalnızca $qa = n\pi$ ($n = 1, 2, \dots$) şartında $\sin(qa) = 0$ olur ve **tam iletim ($T = 1$) rezonansları** (Ramsauer-Townsend etkisi) gözlenir.

---

## 2. WKB (Wentzel-Kramers-Brillouin) Yaklaşımı

Keyfi ve yavaş değişen bir $V(x)$ potansiyel bariyeri ($x_1$ ve $x_2$ klasik dönüş noktaları arasında $V(x) > E$) için WKB yarı-klasik yaklaşımı yerel dalga sayısı $\kappa(x) = \frac{1}{\hbar}\sqrt{2m[V(x) - E]}$ üzerinden geçiş katsayısını verir:

$$T_{\text{WKB}} \approx \exp\left( -2 \int_{x_1}^{x_2} \kappa(x) \, dx \right) = \exp\left( -\frac{2}{\hbar} \int_{x_1}^{x_2} \sqrt{2m[V(x) - E]} \, dx \right)$$

Buradaki $G = 2 \int_{x_1}^{x_2} \kappa(x) \, dx$ niceliğine **Gamow faktörü** denir.

---

## 3. Fiziksel ve Teknolojik Uygulamalar

### 3.1. Radyoaktif Alfa Bozunumu (George Gamow, 1928)
Atom çekirdeğindeki alfa parçacığı ($\text{He}^{2+}$), güçlü nükleer çekim kuyusu ile $V(r) = \frac{2 Z e^2}{4\pi\varepsilon_0 r}$ Coulomb bariyeri arasında hapistir. $E_\alpha \sim 4\text{–}9\text{ MeV}$ enerjisi $\sim 25\text{ MeV}$'lik Coulomb bariyerini aşamaz; ancak WKB tünelleme olasılığı $T \sim e^{-G}$ sayesinde çekirdekten kaçar. Enerjideki küçük bir değişim, yarı ömürde $10^{-7}\text{ s}$'den $10^{10}\text{ yıl}$'a uzanan 24 mertebelik fark yaratır (**Geiger-Nuttall yasası**).

### 3.2. Taramalı Tünelleme Mikroskobu (STM)
İletken bir iğne ucu (tip) ile örnek yüzey arasındaki $d \sim 0.5\text{–}1\text{ nm}$ vakum boşluğundan geçen tünelleme akımı $I \propto V e^{-2\kappa d}$ şeklindedir. $1\text{ Å}$ ($0.1\text{ nm}$) mesafe değişimi akımı yaklaşık $10$ kat değiştirdiği için tekil atomları pikometre hassasiyetle haritalar (Binnig ve Rohrer, 1986 Nobel).

### 3.3. Flash Bellekler (NAND) ve MOSFET Sızıntı Akımı
* **NAND Flash / EEPROM:** Yalıtkan oksit bariyeri üzerinden Fowler-Nordheim tünellemesi ile yüzer kapıya (floating gate) elektron enjekte edilerek bitler kalıcı olarak saklanır.
* **Modern Çip Tasarımı ($< 3\text{ nm}$):** Transistör kapı oksit kalınlığı birkaç atom katmanına indiğinde istenmeyen kuantum tünelleme sızıntı akımı statik güç tüketimini artırır; bu yüzden yüksek-$\kappa$ dielektrikler ve GAAFET mimarileri geliştirilmiştir.

---

## 4. Sayısal Örnek: Elektron Tünellemesi

$V_0 = 5.0\text{ eV}$ yüksekliğinde, $a = 0.5\text{ nm}$ genişliğinde bir bariyere $E = 2.0\text{ eV}$ enerjili bir elektron gönderilsin:

$$\kappa = \frac{\sqrt{2 m_e (V_0 - E)}}{\hbar} = \frac{\sqrt{2(9.109\times 10^{-31})(3.0 \times 1.602\times 10^{-19})}}{1.0546 \times 10^{-34}} \approx 8.87 \times 10^9\text{ m}^{-1}$$
$$\kappa a = 8.87 \times 10^9 \times 0.5 \times 10^{-9} = 4.435$$
$$T \approx \frac{16 (2)(3)}{25} e^{-2(4.435)} = 3.84 \times e^{-8.87} \approx 5.4 \times 10^{-4}$$

Bariyer kalınlığı iki katına ($1.0\text{ nm}$) çıkarılırsa $T \sim 10^{-8}$ seviyesine düşer!

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [03.1 — Sonsuz ve Sonlu Potansiyel Kuyuları](01-infinite-and-finite-wells.md)
* Sonraki Bölüm: [03.3 — Kuantum Harmonik Osilatör ve Merdiven Operatörleri](03-harmonic-oscillator-operators.md)
* İlgili Simülasyon: [`simulations/03_quantum_tunneling_barrier.py`](../simulations/03_quantum_tunneling_barrier.py)
