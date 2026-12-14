# 05.1 — Açısal Momentum Cebiri ve Küresel Harmonikler

> *"Fiziksel yasaların uzaysal dönme simetrisi, kuantum mekaniğinde açısal momentumun korunumunu ve küresel harmoniklerin zarif yapısını doğurur."*

---

## 1. Küresel Koordinatlarda Schrödinger Denklemi

Merkezi bir potansiyelde ($V(\mathbf{r}) = V(r)$) hareket eden bir parçacık için küresel koordinatlara $(r, \theta, \phi)$ geçmek doğaldır. Laplasyen operatörü radyal ve açısal kısımlara ayrılır:

$$\nabla^2 = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2 \frac{\partial}{\partial r}\right) - \frac{\hat{L}^2}{\hbar^2 r^2}$$

Burada $\hat{L}^2$ toplam yörüngesel açısal momentumun karesi olup yalnızca $(\theta, \phi)$ açılarına bağlıdır:

$$\hat{L}^2 = -\hbar^2 \left[ \frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta \frac{\partial}{\partial\theta}\right) + \frac{1}{\sin^2\theta}\frac{\partial^2}{\partial\phi^2} \right]$$

Değişkenlere ayırma $\psi(r, \theta, \phi) = R(r) Y(\theta, \phi)$ uygulandığında TISE iki ayrı denkleme bölünür; açısal denklem:

$$\hat{L}^2 Y(\theta, \phi) = \lambda \hbar^2 Y(\theta, \phi)$$

---

## 2. Yörüngesel Açısal Momentum Cebiri ve Merdiven Operatörleri

Klasik tanım $\mathbf{L} = \mathbf{r} \times \mathbf{p}$ kuantize edildiğinde ($\hat{L}_i = \epsilon_{ijk}\hat{x}_j\hat{p}_k$) temel **$\mathfrak{so}(3)$ Lie cebiri** komütasyon bağıntıları elde edilir:

$$[\hat{L}_x, \hat{L}_y] = i\hbar \hat{L}_z, \qquad [\hat{L}_y, \hat{L}_z] = i\hbar \hat{L}_x, \qquad [\hat{L}_z, \hat{L}_x] = i\hbar \hat{L}_y$$

Toplam kare operatörü $\hat{L}^2 = \hat{L}_x^2 + \hat{L}_y^2 + \hat{L}_z^2$ her bileşenle değişmelidir:

$$[\hat{L}^2, \hat{L}_i] = 0 \quad (i = x, y, z)$$

Ancak $\hat{L}_x, \hat{L}_y, \hat{L}_z$ kendi aralarında değişmediği için aynı anda yalnızca $\hat{L}^2$ ve **bir** eksen bileşeni (geleneksel olarak $\hat{L}_z = -i\hbar\frac{\partial}{\partial\phi}$) kesin olarak ölçülebilir!

### Merdiven Operatörleri ($\hat{L}_+, \hat{L}_-$)
Yükseltme ve alçaltma operatörlerini tanımlayalım:

$$\hat{L}_\pm = \hat{L}_x \pm i\hat{L}_y$$

Komütatörler: $[\hat{L}_z, \hat{L}_\pm] = \pm\hbar \hat{L}_\pm$ ve $[\hat{L}^2, \hat{L}_\pm] = 0$.
Ortak özdurumları $\lvert l, m \rangle$ ile gösterirsek ($\hat{L}^2\lvert l, m\rangle = \hbar^2 l(l+1)\lvert l, m\rangle$ ve $\hat{L}_z\lvert l, m\rangle = \hbar m\lvert l, m\rangle$):

* $\hat{L}_z(\hat{L}_\pm \lvert l, m \rangle) = \hbar(m \pm 1)(\hat{L}_\pm \lvert l, m \rangle)$, yani $m$'yi $\pm 1$ kaydırır.
* $\hat{L}_\mp \hat{L}_\pm = \hat{L}^2 - \hat{L}_z^2 \mp \hbar\hat{L}_z$ özdeşliğinden $\langle \hat{L}_x^2 + \hat{L}_y^2 \rangle \geq 0 \implies m^2 \leq l(l+1)$ çıkar.
* Merdivenin üst ($m_{\max} = l$) ve alt ($m_{\min} = -l$) basamakları sonlu adımda sonlanmalıdır; buradan $2l$ tam sayı olmak zorundadır:
  * **Yörüngesel açısal momentumda** $\phi \to \phi + 2\pi$ tek değerlilik şartı $m \in \mathbb{Z}$ zorunlu kılar, dolayısıyla $l \in \{0, 1, 2, \dots\}$ ve $m \in \{-l, -l+1, \dots, +l\}$ ($2l+1$ adet durum).
  * **Genel cebirde** (spin dahil) yarım tam sayı değerler $s = \frac{1}{2}, \frac{3}{2}, \dots$ de mümkündür!

Normalizasyon katsayıları:
$$\hat{L}_\pm \lvert l, m \rangle = \hbar\sqrt{l(l+1) - m(m\pm 1)}\, \lvert l, m\pm 1 \rangle$$

---

## 3. Küresel Harmonikler ($Y_l^m(\theta, \phi)$)

Açısal özdurumların konum uzayındaki temsili $Y_l^m(\theta, \phi) = \langle \theta, \phi \vert l, m \rangle$ **Küresel Harmonikler** olarak adlandırılır ve **birleşik Legendre polinomları** $P_l^m(\cos\theta)$ ile ifade edilir:

$$Y_l^m(\theta, \phi) = (-1)^m \sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}} \, P_l^m(\cos\theta) e^{im\phi} \quad (m \geq 0)$$

(Negatif $m$ için $Y_l^{-m} = (-1)^m (Y_l^m)^*$; burada Condon-Shortley fazı dahil edilmiştir.)

Küresel harmonikler birim küre üzerinde ortonormaldir:

$$\int_0^{2\pi} \int_0^\pi \left(Y_{l'}^{m'}(\theta, \phi)\right)^* Y_l^m(\theta, \phi) \sin\theta \, d\theta \, d\phi = \delta_{ll'} \delta_{mm'}$$

### İlk Küresel Harmoniklerin Açık Formları
| $(l, m)$ | Sembol | $Y_l^m(\theta, \phi)$ | Kimyasal Orbital |
| :--- | :---: | :--- | :---: |
| $(0, 0)$ | $Y_0^0$ | $\frac{1}{\sqrt{4\pi}}$ | $s$ |
| $(1, 0)$ | $Y_1^0$ | $\sqrt{\frac{3}{4\pi}}\cos\theta$ | $p_z$ |
| $(1, \pm 1)$ | $Y_1^{\pm 1}$ | $\mp \sqrt{\frac{3}{8\pi}}\sin\theta \, e^{\pm i\phi}$ | $p_x \pm i p_y$ |
| $(2, 0)$ | $Y_2^0$ | $\sqrt{\frac{5}{16\pi}}(3\cos^2\theta - 1)$ | $d_{z^2}$ |

### Parite Özelliği
Uzaysal tersinme $\mathbf{r} \to -\mathbf{r}$ altında $\theta \to \pi - \theta$ ve $\phi \to \phi + \pi$ olur; bu dönüşüm altında:
$$Y_l^m(\pi - \theta, \phi + \pi) = (-1)^l Y_l^m(\theta, \phi)$$
Bu parite kuralı atomik elektrik dipol geçişlerinde **seçim kurallarının ($\Delta l = \pm 1$)** temelidir!

---

## 4. Sayısal Örnek: Açısal Momentum Belirsizlik Konisi

$l = 2, m = 1$ durumunda bulunan bir elektron için:
* Toplam açısal momentum büyüklüğü: $\lvert \mathbf{L} \rvert = \hbar\sqrt{2(3)} = \sqrt{6}\hbar \approx 2.449\hbar$.
* $z$-bileşeni: $L_z = 1\hbar$.
* $L_x$ ve $L_y$ bileşenlerinin belirsizliği: $\langle L_x^2 + L_y^2 \rangle = \langle L^2 - L_z^2 \rangle = (6 - 1)\hbar^2 = 5\hbar^2$.
Açısal momentum vektörü hiçbir zaman $z$-eksenine tam paralel ($L_z = \lvert\mathbf{L}\rvert$) olamaz; bir koni üzerinde presesyon yapar (**uzaysal kuantizasyon**).

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [04.3 — Komütatör Cebiri, Belirsizlik İlkesi ve Kuantum Resimleri](../04-mathematical-formalism/03-uncertainty-and-pictures.md)
* Sonraki Bölüm: [05.2 — Hidrojen Atomu Tam Çözümü](02-hydrogen-atom-exact-solution.md)
* İlgili Simülasyon: [`simulations/04_hydrogen_orbitals_3d.py`](../simulations/04_hydrogen_orbitals_3d.py)
