# 06.2 — Kuantum Dolanıklık, EPR Paradoksu ve Bell Teoremi

> *"Korkunç uzaktan etki (spooky action at a distance) diye adlandırdığım şey tam olarak budur."*  
> — **Albert Einstein**, Max Born'a Mektup (3 Mart 1947)

---

## 1. Bileşik Sistemler ve Tensör Çarpımı Uzayı

İki ayrı kuantum alt sisteminin ($A$ ve $B$) birleşik Hilbert uzayı **tensör çarpımı** ile kurulur: $\mathcal{H}_{AB} = \mathcal{H}_A \otimes \mathcal{H}_B$.

İki kübitlik sistemde ($\mathbb{C}^2 \otimes \mathbb{C}^2 = \mathbb{C}^4$) hesaplama bazı:
$$\{\lvert 00\rangle, \lvert 01\rangle, \lvert 10\rangle, \lvert 11\rangle\}$$

* **Ayrılabilir (Separable / Product) Durumlar:** $\lvert \Psi \rangle_{AB} = \lvert \psi \rangle_A \otimes \lvert \phi \rangle_B$ şeklinde çarpanlarına ayrılabilen durumlardır; $A$ ve $B$ bağımsızdır.
* **Dolanık (Entangled) Durumlar:** Hiçbir $\lvert \psi \rangle_A, \lvert \phi \rangle_B$ seçimiyle çarpım formuna indirgenemeyen durumlardır. En ünlü dört maksimum dolanık durum **Bell Bazı**'dır:

$$\lvert \Phi^\pm \rangle = \frac{\lvert 00\rangle \pm \lvert 11\rangle}{\sqrt{2}}, \qquad \lvert \Psi^\pm \rangle = \frac{\lvert 01\rangle \pm \lvert 10\rangle}{\sqrt{2}}$$

$\lvert \Phi^+\rangle$ durumunda $A$ kübitini ölçüp $0$ bulduğunuz anda, aradaki mesafe ışık yılları olsa bile $B$ kübitinin de kesinlikle $0$ olacağı belirlenir.

---

## 2. Yoğunluk Matrisi ve Kısmi İz (Partial Trace)

Saf bir $\lvert \psi \rangle$ durumunun yanı sıra istatistiksel karışımları (mixed states) tanımlamak için **yoğunluk operatörü** kullanılır:

$$\rho = \sum_i p_i \lvert \psi_i \rangle \langle \psi_i \rvert, \qquad \operatorname{Tr}(\rho) = 1, \quad \rho^\dagger = \rho, \quad \rho \geq 0$$

* Saf durum için $\operatorname{Tr}(\rho^2) = 1$; karışık durum için $\operatorname{Tr}(\rho^2) < 1$.

Bileşik $\rho_{AB}$ sisteminin yalnızca $A$ alt sistemine erişimi olan bir gözlemcinin göreceği durum **kısmi iz (partial trace)** ile elde edilir:

$$\rho_A = \operatorname{Tr}_B(\rho_{AB})$$

Bell durumu $\rho_{AB} = \lvert \Phi^+\rangle\langle \Phi^+\rvert$ için kısmi iz alındığında:

$$\rho_A = \frac{1}{2}\lvert 0\rangle\langle 0\rvert + \frac{1}{2}\lvert 1\rangle\langle 1\rvert = \frac{I_2}{2}$$

**Olağanüstü Sonuç:** İki kübitlik sistem bir bütün olarak tam bilgiye sahip saf bir durumdadır ($\operatorname{Tr}(\rho_{AB}^2) = 1$); ancak tek bir alt sistem tek başına incelendiğinde **maksimum karışık (maksimum belirsiz)** durumdadır ($\operatorname{Tr}(\rho_A^2) = 1/2$)! Tüm bilgi alt sistemlerin tekil hallerinde değil, **aralarındaki korelasyonlarda** saklıdır.

---

## 3. EPR Paradoksu ve Bell / CHSH Eşitsizliği

1935'te Einstein, Podolsky ve Rosen (EPR), uzaktan anlık etkinin özel göreliliği ihlal ettiği gerekçesiyle kuantum mekaniğinin "eksik" olduğunu ve parçacıkların önceden belirlenmiş **yerel gizli değişkenler (local hidden variables — LHV)** taşıdığını savundu.

1964'te John Stewart Bell bu felsefi tartışmayı laboratuvarda test edilebilir matematiksel bir eşitsizliğe dönüştürdü. Clauser-Horne-Shimony-Holt (CHSH, 1969) formunda Alice ($A_0, A_1 \in \{\pm 1\}$) ve Bob ($B_0, B_1 \in \{\pm 1\}$) ikişer ölçüm ayarı seçer:

$$S = \langle A_0 B_0 \rangle + \langle A_0 B_1 \rangle + \langle A_1 B_0 \rangle - \langle A_1 B_1 \rangle$$

* **Yerel Gerçekçilik (Klasik LHV) Sınırı:** Herhangi bir $\lambda$ gizli değişkeni altında $A_0(B_0 + B_1) + A_1(B_0 - B_1) = \pm 2$ olduğundan ortalama mutlaka şu eşitsizliğe uymalıdır:
  $$\lvert S \rvert \leq 2$$
* **Kuantum Mekaniği Öngörüsü (Tsirelson Sınırı):** $\lvert \Phi^+\rangle$ durumunda $A_0 = Z$, $A_1 = X$, $B_0 = \frac{Z+X}{\sqrt{2}}$, $B_1 = \frac{Z-X}{\sqrt{2}}$ seçildiğinde:
  $$\langle A_0 B_0 \rangle = \langle A_0 B_1 \rangle = \langle A_1 B_0 \rangle = \frac{1}{\sqrt{2}}, \qquad \langle A_1 B_1 \rangle = -\frac{1}{\sqrt{2}}$$
  $$S_{\text{kuantum}} = \frac{4}{\sqrt{2}} = 2\sqrt{2} \approx 2.8284 > 2$$

---

## 4. Deneysel Doğrulama ve Kuantum Kriptografi

Alain Aspect (1982), John Clauser (1972) ve Anton Zeilinger (boşluksuz Bell testleri) deneyleriyle doğanın $\lvert S \rvert \leq 2$ sınırını ihlal edip $2\sqrt{2}$ kuantum değerine uyduğunu kanıtladılar (2022 Nobel Fizik Ödülü).

**Not:** Dolanıklık ışıktan hızlı **iletişim kuramaz (No-Signaling Theorem)**; çünkü Alice ne ölçüm yaparsa yapsın Bob'un yerel yoğunluk matrisi $\rho_B = I_2/2$ değişmez. Korelasyon ancak klasik bir iletişim kanalıyla sonuçlar karşılaştırıldığında ortaya çıkar.

* **Kuantum Anahtar Dağıtımı (QKD — E91 Protokolü):** Artur Ekert'in 1991 protokolünde gizli dinleme yapan bir saldırgan (Eve) dolanıklığı bozarak $S$ değerini $2\sqrt{2}$'nin altına düşürür; böylece dinleme fizik yasalarınca anında yakalanır.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [06.1 — Pertürbasyon Teorisi ve Fermi'nin Altın Kuralı](01-perturbation-theory.md)
* Sonraki Bölüm: [06.3 — Kübitler, Bloch Küresi ve Kuantum Kapıları](03-qubits-and-quantum-gates.md)
* İlgili Simülasyon: [`simulations/05_bloch_sphere_qubit_evolution.py`](../simulations/05_bloch_sphere_qubit_evolution.py) (CHSH Bell testi dahil)
