# 01.3 — De Broglie Hipotezi, Çift Yarık Deneyi ve Dalga-Parçacık İkiliği

> *"Kendi başlarına elektronların ya da fotonların ne dalga ne de parçacık olduğunu söyleyebiliriz; onlar yalnızca doğanın sunduğu belirli bir kuantum gerçeğinin farklı deney düzeneklerindeki yansımalarıdır."*  
> — **Niels Bohr**, *Tamamlayıcılık (Complementarity) İlkesi*

---

## 1. De Broglie Madde Dalgaları

Fotonun $E = h\nu$ ve $p = h/\lambda$ bağıntılarından esinlenen Louis de Broglie, 1924 doktora tezinde doğadaki simetri gereği yalnızca ışığın değil **tüm maddelerin** (elektron, proton, nötron, hatta makroskopik cisimler) dalga özelliklerine sahip olması gerektiğini öne sürdü:

$$\lambda = \frac{h}{p}, \qquad k = \frac{2\pi}{\lambda} = \frac{p}{\hbar}, \qquad \omega = 2\pi\nu = \frac{E}{\hbar}$$

### 1.1. Bohr Yörünge Koşulunun Doğal Açıklaması
Bohr atom modelindeki keyfi görünen açısal momentum kuantizasyonu ($L = n\hbar$), dairesel bir yörüngede duran dalganın yıkıcı girişime uğramadan kapanabilmesi için çevre uzunluğunun tam dalga boyu katı olması şartıyla ($2\pi r = n\lambda$) özdeştir:

$$2\pi r = n \frac{h}{p} \implies L = r p = n \frac{h}{2\pi} = n\hbar$$

### 1.2. Davisson-Germer Deneyi (1927)
Clinton Davisson ve Lester Germer, $54\text{ V}$ potansiyel farkıyla hızlandırılan elektron demetini nikel (Ni) kristaline çarptırdıklarında $50^\circ$ açısında keskin bir Bragg kırınım piki gözlemlediler.

$K = 54\text{ eV}$ için göreli olmayan elektronun de Broglie dalga boyu:

$$\lambda = \frac{h}{\sqrt{2 m_e K}} \approx \frac{1.226\text{ nm}}{\sqrt{54}} \approx 0.167\text{ nm}$$

Nikel kristalinin düzlem aralığı $d = 0.215\text{ nm}$ ile Bragg yasası ($n\lambda = D\sin\theta$) doğrudan deneyle uyuşmuştur. Aynı yıl George Paget Thomson ince altın folyo içinden elektron kırınım halkaları elde etti.

---

## 2. Faz Hızı ve Grup Hızı

Tek bir monokromatik düzlem dalga $\psi(x,t) = A e^{i(kx - \omega t)}$ uzayda sonsuza kadar yayıldığı için yerelleşmiş bir parçacığı temsil edemez. Yerelleşmiş bir parçacık, farklı $k$ dalga sayılarına sahip dalgaların süperpozisyonu olan bir **dalga paketi (wave packet)** ile modellenir:

$$\Psi(x,t) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} \phi(k) e^{i(kx - \omega(k)t)} \, dk$$

Burada iki farklı hız tanımlanır:

1. **Faz Hızı ($v_p$):** Tek bir faz cephesinin hızı:
   $$v_p = \frac{\omega}{k} = \frac{E}{p}$$
   Göreli olmayan serbest parçacık için $E = \frac{p^2}{2m} = \frac{\hbar^2 k^2}{2m}$ olduğundan $v_p = \frac{\hbar k}{2m} = \frac{v_{\text{klasik}}}{2}$ çıkar! (Göreli formda $v_p = c^2/v > c$ olur, ancak bilgi taşımaz.)
2. **Grup Hızı ($v_g$):** Dalga paketinin zarfının (parçacığın bulunma olasılığı merkezinin) hızı:
   $$v_g = \frac{d\omega}{dk} = \frac{dE}{dp} = \frac{p}{m} = v_{\text{klasik}}$$

Grup hızı, parçacığın fiziksel hızıyla birebir eşleşir. Ayrıca $\omega(k) = \frac{\hbar k^2}{2m}$ bağıntısı $k$'ya doğrusal olmadığı için ($d^2\omega/dk^2 \neq 0$) boşluktaki madde dalga paketi zamanla yayılır (**dispersiyon**).

---

## 3. Çift Yarık Deneyi ve Tamamlayıcılık İlkesi

Richard Feynman'ın *"kuantum mekaniğinin tek gizemini barındıran deney"* olarak nitelediği çift yarık deneyinde tek tek gönderilen elektronlar:
* Her iki yarık da açıkken ekranda tek tek nokta (parçacık) izi bırakır; ancak binlerce elektron toplandığında klasik olasılıkların toplamı $P_1 + P_2$ değil, **girişim deseni** oluşur:
  $$P_{12}(x) = \lvert \psi_1(x) + \psi_2(x) \rvert^2 = \lvert \psi_1 \rvert^2 + \lvert \psi_2 \rvert^2 + 2\operatorname{Re}(\psi_1^* \psi_2)$$
* Hangi yarıktan geçtiğini tespit etmek için yarıklara bir dedektör yerleştirildiğinde **girişim terimi yok olur** ve desen $P_1 + P_2$ toplamına çöker.

Bohr'un **Tamamlayıcılık İlkesi**'ne göre bir kuantum nesnesinin dalga doğası (girişim deseni) ile parçacık doğası (hangi yol bilgisi — *which-path*) aynı deneyde eşzamanlı olarak kesin biçimde gözlenemez.

---

## 4. Sezgisel Heisenberg Belirsizlik İlkesi

Bir dalga paketini uzayda $\Delta x$ aralığına sıkıştırmak için Fourier teoremi gereği $\Delta k$ genişliğinde bir dalga sayısı spektrumuna ihtiyaç vardır:

$$\Delta x \, \Delta k \gtrsim \frac{1}{2}$$

De Broglie bağıntısı $p = \hbar k \implies \Delta p = \hbar \Delta k$ kullanıldığında:

$$\Delta x \, \Delta p \geq \frac{\hbar}{2}$$

Bu eşitsizlik ölçüm cihazlarının kusuru değil, maddenin dalga doğasından kaynaklanan temel bir **ontolojik sınırdır** (kesin operatör ispatı [Bölüm 04.3](../04-mathematical-formalism/03-uncertainty-and-pictures.md)'te verilecektir).

---

## 5. Sayısal Örnek: Elektron Mikroskobu vs. Makroskopik Cisim

* **$100\text{ keV}$ TEM Elektronu:** Göreli düzeltme olmadan yaklaşık $p \approx \sqrt{2 m_e E}$ ve göreli formda $p = \frac{\sqrt{E^2 + 2 E m_e c^2}}{c} \approx 1.79 \times 10^{-22}\text{ kg}\cdot\text{m/s}$ elde edilir. Buradan $\lambda = h/p \approx 3.7\text{ pm}$ bulunur; atomik çözünürlüklü görüntüleme (TEM) mümkün hale gelir.
* **$150\text{ g}$ Beyzbol Topu ($40\text{ m/s}$):** $\lambda = \frac{6.626\times 10^{-34}}{0.15 \times 40} \approx 1.1 \times 10^{-34}\text{ m}$. Atom çekirdeğinden bile $10^{19}$ kat küçük olduğundan makroskopik ölçekte kırınım gözlenemez.

---

## 6. Mühendislik ve Sistem Bağlantısı

* **Geçirimli Elektron Mikroskobu (TEM) & SEM:** Optik mikroskopların $\sim 200\text{ nm}$ kırınım sınırını pikometre mertebesindeki elektron dalga boylarıyla aşarak yarı iletken transistör kapılarını ve kristal kusurlarını görüntüler.
* **EUV Litografi ve Nötron İnterferometrisi:** Çip üretiminde dalga boyu küçültme yarışı doğrudan $p = h/\lambda$ ilişkisinin endüstriyel karşılığıdır.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [01.2 — Fotoelektrik Olay ve Compton Saçılması](02-photoelectric-and-compton.md)
* Sonraki Bölüm: [02.1 — Dalga Fonksiyonunun Postülatları](../02-wave-mechanics/01-wavefunction-postulates.md)
* İlgili Simülasyon: [Dalga Paketi Dispersiyonu (Split-Step Fourier)](../simulations/02_tdse_split_step_fourier.py)
