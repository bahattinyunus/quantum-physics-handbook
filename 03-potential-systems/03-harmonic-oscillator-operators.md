# 03.3 — Kuantum Harmonik Osilatör ve Merdiven Operatörleri

> *"Kuantum mekaniğinde hiçbir şey gerçekten sıfır enerjide hareketsiz kalamaz; vakum bile sıfır noktası enerjisiyle titreşir."*

---

## 1. Fizikte Evrensel Model: Neden Harmonik Osilatör?

Herhangi bir pürüzsüz $V(x)$ potansiyelinin kararlı bir $x_0$ denge noktası çevresinde Taylor açılımı yapıldığında ($V'(x_0) = 0$):

$$V(x) = V(x_0) + \frac{1}{2} V''(x_0)(x - x_0)^2 + \mathcal{O}((x - x_0)^3)$$

Bu nedenle küçük salınımlar için neredeyse tüm fiziksel sistemler — molekül bağ titreşimleri, kristal örgü fononları, elektromanyetik alan modları (kuantum optik) ve süperiletken transmon kübitlerin baz modelleri — **Kuantum Harmonik Osilatör (QHO)** olarak modellenir:

$$\hat{H} = \frac{\hat{p}^2}{2m} + \frac{1}{2} m \omega^2 \hat{x}^2$$

---

## 2. Cebirsel Yöntem: Yaratma ve Yok Etme (Merdiven) Operatörleri

Diferansiyel denklem çözmek yerine Paul Dirac'ın zarif cebirsel çarpanlara ayırma yöntemini kullanalım. Boyutsuz **yok etme ($\hat{a}$)** ve **yaratma ($\hat{a}^\dagger$)** operatörlerini tanımlayalım:

$$\hat{a} = \sqrt{\frac{m\omega}{2\hbar}}\left( \hat{x} + \frac{i}{m\omega}\hat{p} \right), \qquad \hat{a}^\dagger = \sqrt{\frac{m\omega}{2\hbar}}\left( \hat{x} - \frac{i}{m\omega}\hat{p} \right)$$

Kanonik komütatör $[\hat{x}, \hat{p}] = i\hbar$ kullanılarak bu iki operatörün komütatörü hesaplanır:

$$[\hat{a}, \hat{a}^\dagger] = \frac{m\omega}{2\hbar} \left( -\frac{i}{m\omega}[\hat{x}, \hat{p}] + \frac{i}{m\omega}[\hat{p}, \hat{x}] \right) = 1$$

Şimdi $\hat{a}^\dagger \hat{a}$ çarpımını açalım ve **sayı operatörü (number operator)** $\hat{N} \equiv \hat{a}^\dagger \hat{a}$ tanımlayalım:

$$\hat{a}^\dagger \hat{a} = \frac{m\omega}{2\hbar}\left( \hat{x}^2 + \frac{\hat{p}^2}{m^2\omega^2} + \frac{i}{m\omega}[\hat{x}, \hat{p}] \right) = \frac{\hat{H}}{\hbar\omega} - \frac{1}{2}$$

Dolayısıyla Hamiltonyen son derece yalın bir forma kavuşur:

$$\hat{H} = \hbar\omega\left( \hat{a}^\dagger \hat{a} + \frac{1}{2} \right) = \hbar\omega\left( \hat{N} + \frac{1}{2} \right)$$

---

## 3. Enerji Spektrumu ve Sıfır Noktası Enerjisi

$\hat{N}|n\rangle = n|n\rangle$ özdurumu için $[\hat{N}, \hat{a}] = -\hat{a}$ ve $[\hat{N}, \hat{a}^\dagger] = +\hat{a}^\dagger$ komütatörleri sayesinde:

$$\hat{H}(\hat{a}|n\rangle) = (E_n - \hbar\omega)(\hat{a}|n\rangle), \qquad \hat{H}(\hat{a}^\dagger|n\rangle) = (E_n + \hbar\omega)(\hat{a}^\dagger|n\rangle)$$

Yani $\hat{a}$ enerjiyi bir $\hbar\omega$ basamağı **indirir**, $\hat{a}^\dagger$ ise bir $\hbar\omega$ basamağı **yükseltir**.

Ancak $\langle \psi | \hat{H} | \psi \rangle = \frac{1}{2m}\lVert \hat{p}|\psi\rangle \rVert^2 + \frac{1}{2}m\omega^2 \lVert \hat{x}|\psi\rangle \rVert^2 \geq 0$ olduğundan enerji aşağıdan sınırlıdır. Bu nedenle merdivenin dibinde öyle bir $|0\rangle$ **taban durumu (ground state)** bulunmalıdır ki:

$$\hat{a}|0\rangle = 0 \implies \hat{H}|0\rangle = \frac{1}{2}\hbar\omega|0\rangle$$

Taban durumundan yukarıya $\hat{a}^\dagger$ ile çıkıldığında tüm enerji spektrumu eşit aralıklı olarak elde edilir:

$$E_n = \hbar\omega\left( n + \frac{1}{2} \right), \qquad n = 0, 1, 2, \dots$$

Merdiven operatörlerinin normalize durumlar üzerindeki etkisi:

$$\hat{a}|n\rangle = \sqrt{n}|n-1\rangle, \qquad \hat{a}^\dagger|n\rangle = \sqrt{n+1}|n+1\rangle, \qquad |n\rangle = \frac{(\hat{a}^\dagger)^n}{\sqrt{n!}}|0\rangle$$

**Sıfır Noktası Enerjisi ($E_0 = \frac{1}{2}\hbar\omega$):** Parçacık potansiyel kuyusunun dibinde hareketsiz ($x=0, p=0$) kalamaz; bu doğrudan Heisenberg belirsizlik ilkesinin bir sonucudur ($\sigma_x \sigma_p = \hbar/2$ tam olarak $|0\rangle$ durumunda sağlanır).

---

## 4. Analitik Dalga Fonksiyonları ve Hermite Polinomları

$\hat{a}\psi_0(x) = 0$ birinci mertebeden diferansiyel denklemi çözüldüğünde:

$$\left( x + \frac{\hbar}{m\omega}\frac{d}{dx} \right)\psi_0(x) = 0 \implies \psi_0(x) = \left(\frac{m\omega}{\pi\hbar}\right)^{1/4} \exp\left( -\frac{m\omega}{2\hbar}x^2 \right)$$

Genel $n$. özdurum ($\xi = \sqrt{\frac{m\omega}{\hbar}}x$ boyutsuz koordinatıyla) **Hermite polinomları** $H_n(\xi)$ cinsinden yazılır:

$$\psi_n(x) = \frac{1}{\sqrt{2^n n!}} \left(\frac{m\omega}{\pi\hbar}\right)^{1/4} H_n(\xi) e^{-\xi^2 / 2}$$

İlk üç Hermite polinomu: $H_0(\xi) = 1$, $H_1(\xi) = 2\xi$, $H_2(\xi) = 4\xi^2 - 2$. Dikkat edilirse $n$ büyüdükçe olasılık yoğunluğu klasik dönüş noktalarında ($x = \pm\sqrt{2E_n/m\omega}$) pik yapar ve klasik sarkaç istatistiğine yaklaşır (**Yazışım İlkesi**).

---

## 5. Koherent Durumlar ve Mühendislik Uygulamaları

Yok etme operatörünün özvektörleri olan **koherent durumlar** ($\hat{a}|\alpha\rangle = \alpha|\alpha\rangle$, $\alpha \in \mathbb{C}$):

$$|\alpha\rangle = e^{-|\alpha|^2/2} \sum_{n=0}^{\infty} \frac{\alpha^n}{\sqrt{n!}} |n\rangle$$

Lazer ışığının klasik elektromanyetik dalgaya en yakın kuantum durumudur ve zaman evriminde şeklini bozmadan harmonik salınım yapar.

* **Kuantum Alan Teorisi (QFT):** Her kuantum alanı, uzayın her noktasında harmonik osilatörlerin süperpozisyonudur; $\hat{a}^\dagger$ bir parçacık (foton/fonon) yaratır, $\hat{a}$ yok eder.
* **Kızılötesi Molekül Spektroskopisi:** İki atomlu moleküllerin titreşim seviyeleri ($\Delta E = \hbar\omega$) malzemelerin kimyasal parmak izini verir.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [03.2 — Kuantum Tünelleme ve WKB Yaklaşımı](02-quantum-tunneling-wkb.md)
* Sonraki Bölüm: [04.1 — Hilbert Uzayı ve Dirac Bra-Ket Notasyonu](../04-mathematical-formalism/01-hilbert-space-and-dirac-notation.md)
* İlgili Simülasyon: [`simulations/01_tise_finite_difference_1d.py`](../simulations/01_tise_finite_difference_1d.py) (`--potential harmonic`)
