# 01.1 — Kara Cisim Işıması ve Planck Kuanta Hipotezi

> *"O dönemde yaptığım şey umutsuz bir çabaydı; ne pahasına olursa olsun teorik bir yorum bulmak zorundaydım."*  
> — **Max Planck**, Robert Williams Wood'a Mektup (7 Ekim 1931)

---

## 1. Tarihsel Problem: Ultraviyole Felaketi

19. yüzyılın sonunda klasik termodinamik ve Maxwell elektrodinamiki, bir boşluk (cavity) içindeki termal dengede bulunan elektromanyetik radyasyon spektrumunu — yani **kara cisim ışımasını (blackbody radiation)** — açıklamakta başarısız oldu.

Klasik **Rayleigh-Jeans yasası**, bir oyuk içindeki elektromanyetik modların yoğunluğunu hesaplayıp **eşbölüşüm teoremini (equipartition theorem)** uygulayarak her serbestlik derecesine ortalama $k_B T$ enerji atar. Frekans cinsinden spektral ışıma şiddeti şu şekilde elde edilir:

$$B_\nu^{\text{RJ}}(\nu, T) = \frac{2\nu^2}{c^2} k_B T$$

Bu formül düşük frekanslarda ($\nu \to 0$) deneylerle uyuşsa da yüksek frekanslarda ($\nu \to \infty$) $\nu^2$ ile büyüyerek toplam enerji yoğunluğunun sonsuza ıraksamasına yol açar:

$$u(T) = \int_0^\infty \frac{8\pi \nu^2}{c^3} k_B T \, d\nu \to \infty$$

Klasik fiziğin bu öngörüsüne Paul Ehrenfest tarafından **Ultraviyole Felaketi (Ultraviolet Catastrophe)** adı verilmiştir. Diğer taraftan Wilhelm Wien'in ampirik yasası ($B_\nu \propto \nu^3 e^{-\beta\nu/T}$) yüksek frekanslarda başarılıyken düşük frekanslarda deneysel verilerden sapıyordu.

---

## 2. Planck'ın Radikal Varsayımı ve Radyasyon Yasası

14 Aralık 1900'de Max Planck, oyuk duvarlarındaki osilatörlerin enerjisinin sürekli değerler alamayacağını, yalnızca temel bir enerji kuantumunun tam katları olabileceğini öne sürdü:

$$E_n = n h \nu, \qquad n = 0, 1, 2, \dots$$

Burada $h = 6.62607015 \times 10^{-34}\text{ J}\cdot\text{s}$ **Planck sabiti**dir (indirgenmiş hali $\hbar = h / 2\pi$). Boltzmann dağılımı kullanılarak tek bir modun ortalama enerjisi ayrık toplam üzerinden hesaplanır:

$$\langle E \rangle = \frac{\sum_{n=0}^{\infty} (nh\nu) e^{-nh\nu / k_B T}}{\sum_{n=0}^{\infty} e^{-nh\nu / k_B T}}$$

$x = h\nu / (k_B T)$ tanımıyla geometrik seri toplamları $\sum_{n=0}^\infty e^{-nx} = \frac{1}{1 - e^{-x}}$ ve türevi $\sum_{n=0}^\infty n e^{-nx} = \frac{e^{-x}}{(1 - e^{-x})^2}$ yerine konulduğunda:

$$\langle E \rangle = \frac{h\nu}{e^{\frac{h\nu}{k_B T}} - 1}$$

Birim hacimdeki mod sayısı yoğunluğu $g(\nu) d\nu = \frac{8\pi\nu^2}{c^3} d\nu$ ile çarpıldığında **Planck Radyasyon Yasası** (spektral enerji yoğunluğu ve spektral parlaklık) elde edilir:

$$u(\nu, T) = \frac{8\pi h \nu^3}{c^3} \frac{1}{e^{\frac{h\nu}{k_B T}} - 1}, \qquad B_\nu(\nu, T) = \frac{2h\nu^3}{c^2} \frac{1}{e^{\frac{h\nu}{k_B T}} - 1}$$

Dalga boyu $\lambda = c/\nu$ cinsinden ($B_\lambda d\lambda = -B_\nu d\nu$ dönüşümüyle):

$$B_\lambda(\lambda, T) = \frac{2hc^2}{\lambda^5} \frac{1}{e^{\frac{hc}{\lambda k_B T}} - 1}$$

---

## 3. Limit Davranışları ve Termodinamik Yasalar

### 3.1. Düşük ve Yüksek Frekans Limitleri
* **Klasik Limit ($h\nu \ll k_B T$):** $e^x \approx 1 + x$ açılımıyla $\langle E \rangle \approx \frac{h\nu}{h\nu / k_B T} = k_B T$ elde edilir ve Rayleigh-Jeans yasası geri kazanılır.
* **Kuantum Limiti ($h\nu \gg k_B T$):** Paydadaki $-1$ ihmal edilir; $B_\nu \approx \frac{2h\nu^3}{c^2} e^{-h\nu / k_B T}$ ile Wien yasası türetilir ve $u(T)$ integrali yakınsar.

### 3.2. Stefan-Boltzmann Yasası
Tüm frekanslar üzerinden toplam enerji yoğunluğu integrali:

$$u_{\text{toplam}}(T) = \int_0^\infty u(\nu, T) \, d\nu = \frac{8\pi (k_B T)^4}{(hc)^3} \int_0^\infty \frac{x^3}{e^x - 1} \, dx$$

Boyutsuz integral $\int_0^\infty \frac{x^3}{e^x - 1} dx = \frac{\pi^4}{15}$ değerine eşittir. Buradan yayılan toplam ışıma akısı $M(T) = \frac{c}{4} u_{\text{toplam}}(T)$:

$$M(T) = \sigma T^4, \qquad \sigma = \frac{2\pi^5 k_B^4}{15 c^2 h^3} \approx 5.6704 \times 10^{-8}\text{ W}\cdot\text{m}^{-2}\cdot\text{K}^{-4}$$

### 3.3. Wien Yer Değiştirme Yasası
$dB_\lambda / d\lambda = 0$ koşulu $x e^x / (e^x - 1) = 5$ aşkın denklemini verir ($x \approx 4.965114$). Buradan tepe dalga boyu:

$$\lambda_{\max} T = b \approx 2.8978 \times 10^{-3}\text{ m}\cdot\text{K}$$

---

## 4. Sayısal Örnek: Güneş Yüzeyi ve Termal Sensör Tasarımı

Güneş fotosferinin etkin yüzey sıcaklığını $T = 5778\text{ K}$ alalım:

1. **Tepe Dalga Boyu:**
   $$\lambda_{\max} = \frac{2.8978 \times 10^{-3}\text{ m}\cdot\text{K}}{5778\text{ K}} \approx 501.5\text{ nm}$$
   Bu değer görünür spektrumun yeşil-mavi bölgesindedir; insan gözünün duyarlılık aralığı doğrudan Güneş'in Planck spektrumuyla evrimleşmiştir.
2. **Toplam Yüzey Akısı:**
   $$M = (5.6704 \times 10^{-8}) \times (5778)^4 \approx 6.32 \times 10^7\text{ W/m}^2$$
3. **Oda Sıcaklığı ($T = 300\text{ K}$) İçin Kıyas:**
   $$\lambda_{\max}(300\text{ K}) \approx 9.66\,\mu\text{m}$$
   Bu nedenle pasif kızılötesi (LWIR) termal kameralar ve bolometre dizileri $8\text{–}14\,\mu\text{m}$ atmosferik penceresine göre tasarlanır.

---

## 5. Mühendislik ve Sistem Bağlantısı

* **Kızılötesi Görüntüleme ve Savunma Sensörleri:** Hedef tespiti ve termal imza analizi doğrudan Planck eğrisinin bant içi integraline dayanır.
* **Kozmik Mikrodalga Arka Plan (CMB):** $T = 2.725\text{ K}$ sıcaklığına sahip evrenin en kusursuz doğal kara cisim spektrumudur.
* **Termal Fotovoltaik ve LED Verimliliği:** Foton istatistiğinin Bose-Einstein dağılımına (sıfır kimyasal potansiyelli Planck limiti) uyması yüksek verimli yarı iletken ışık kaynaklarının temelini oluşturur.

---

## 📚 İleri Okuma ve Geçiş
* Kaynakça: [Referanslar](../references/bibliography.md)
* Önceki Bölüm: [Ana Sayfa](../README.md)
* Sonraki Bölüm: [01.2 — Fotoelektrik Olay ve Compton Saçılması](02-photoelectric-and-compton.md)
