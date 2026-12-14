# 02.3 — Olasılık Akısı, Süreklilik Denklemi ve Ehrenfest Teoremi

> *"Kuantum mekaniği klasik mekaniği yok etmez; onu istatistiksel ortalamalar düzeyinde kendi içine gömer."*  
> — **Paul Ehrenfest**, *Zeitschrift für Physik* (1927)

---

## 1. Normalizasyonun Zamanla Korunumu

Bir dalga fonksiyonunu $t = 0$ anında $\int \lvert \Psi \rvert^2 d^3\mathbf{r} = 1$ olacak şekilde normalize ettiğimizde, Schrödinger denkleminin zaman evrimi boyunca bu integralin $1$ kalacağını garanti etmesi gerekir; aksi halde parçacık "yok olur" veya "çoğalır".

1 boyutta zamana göre türev alalım (gerçel potansiyel $V \in \mathbb{R}$ varsayımıyla):

$$\frac{d}{dt}\int_{-\infty}^{\infty} \lvert \Psi(x,t) \rvert^2 \, dx = \int_{-\infty}^{\infty} \left( \Psi^* \frac{\partial \Psi}{\partial t} + \frac{\partial \Psi^*}{\partial t}\Psi \right) dx$$

TDSE ve kompleks eşleniği $\frac{\partial \Psi}{\partial t} = \frac{i\hbar}{2m}\frac{\partial^2\Psi}{\partial x^2} - \frac{i}{\hbar}V\Psi$ yerine konulduğunda potansiyel terimleri ($-iV + iV = 0$) birbirini götürür:

$$\frac{\partial}{\partial t}\lvert \Psi \rvert^2 = \frac{i\hbar}{2m} \left( \Psi^* \frac{\partial^2\Psi}{\partial x^2} - \frac{\partial^2\Psi^*}{\partial x^2}\Psi \right) = -\frac{\partial}{\partial x}\left[ \frac{\hbar}{2mi}\left( \Psi^*\frac{\partial\Psi}{\partial x} - \Psi\frac{\partial\Psi^*}{\partial x} \right) \right]$$

$L^2$ fonksiyonları sınırda sıfıra gittiği için $\frac{d}{dt}\int_{-\infty}^\infty \lvert \Psi \rvert^2 dx = 0$ bulunur.

---

## 2. Olasılık Akısı ve Süreklilik Denklemi

Yukarıdaki türetimi 3 boyuta genellediğimizde yerel olasılık korunumu yasası olan **Süreklilik Denklemi (Continuity Equation)** elde edilir:

$$\frac{\partial \rho}{\partial t} + \nabla \cdot \mathbf{J} = 0$$

Burada $\rho(\mathbf{r}, t) = \lvert \Psi(\mathbf{r}, t) \rvert^2$ olasılık yoğunluğu ve **olasılık akı yoğunluğu (probability current density)**:

$$\mathbf{J}(\mathbf{r}, t) = \frac{\hbar}{2mi}\left( \Psi^* \nabla\Psi - \Psi \nabla\Psi^* \right) = \frac{\hbar}{m}\operatorname{Im}\left( \Psi^* \nabla\Psi \right)$$

### Fiziksel Yorum ve Özel Durumlar
* **Gerçel Dalga Fonksiyonları (Durağan Bağlı Durumlar):** $\Psi(x) \in \mathbb{R}$ ise $\operatorname{Im}(\Psi^* \nabla\Psi) = 0 \implies \mathbf{J} = 0$. Kutu içindeki elektron ileri-geri eşit genlikle yansır; net akış sıfırdır.
* **Düzlem Dalga $\Psi(x,t) = A e^{i(kx - \omega t)}$:**
  $$J = \frac{\hbar}{m}\operatorname{Im}\left( \lvert A \rvert^2 i k \right) = \lvert A \rvert^2 \frac{\hbar k}{m} = \rho v$$
  Bu ifade klasik akışkanlar mekaniği ve elektromanyetizmadaki $\mathbf{J} = \rho \mathbf{v}$ akı tanımıyla birebir aynıdır. Kuantum saçılma ve tünelleme problemlerinde iletim katsayısı $T = \lvert J_{\text{iletilen}} / J_{\text{gelen}} \rvert$ olarak tanımlanır.

---

## 3. Ehrenfest Teoremi

Kuantum beklenen değerlerinin zaman türevi alındığında klasik hareket denklemlerine şaşırtıcı biçimde benzeyen bağıntılar ortaya çıkar. Zamandan bağımsız bir $\hat{Q}$ operatörü için:

$$\frac{d\langle Q \rangle}{dt} = \frac{i}{\hbar}\langle [\hat{H}, \hat{Q}] \rangle + \left\langle \frac{\partial \hat{Q}}{\partial t} \right\rangle$$

### 3.1. Konumun Zaman Türevi
1 boyutta $\hat{Q} = \hat{x}$ ve $\hat{H} = \frac{\hat{p}^2}{2m} + V(\hat{x})$ için $[\hat{H}, \hat{x}] = \frac{1}{2m}[\hat{p}^2, \hat{x}] = -\frac{i\hbar}{m}\hat{p}$ olduğundan:

$$\frac{d\langle x \rangle}{dt} = \frac{\langle p \rangle}{m}$$

### 3.2. Momentumun Zaman Türevi
$\hat{Q} = \hat{p}$ için $[\hat{H}, \hat{p}] = [V(x), -i\hbar \frac{d}{dx}] = i\hbar \frac{dV}{dx}$ olduğundan 3 boyuta genellenmiş **Ehrenfest Teoremi** elde edilir:

$$\frac{d\langle \mathbf{r} \rangle}{dt} = \frac{\langle \mathbf{p} \rangle}{m}, \qquad \frac{d\langle \mathbf{p} \rangle}{dt} = \left\langle -\nabla V(\mathbf{r}) \right\rangle$$

---

## 4. Klasik Limit ve İnce Bir Uyarı

Dikkat edilirse ikinci denklem $m \frac{d^2\langle \mathbf{r}\rangle}{dt^2} = \langle F(\mathbf{r}) \rangle$'dir, ancak $F(\langle \mathbf{r} \rangle)$ ile her zaman aynı değildir! Taylor açılımı yaparsak:

$$\langle F(x) \rangle = F(\langle x \rangle) + \frac{1}{2} F''(\langle x \rangle)\sigma_x^2 + \dots$$

* **Tam Eşitlik Durumları:** Serbest parçacık ($V=0$), sabit kuvvet ($V = -Fx$) ve **kuantum harmonik osilatör** ($V = \frac{1}{2}m\omega^2 x^2$) için $F''(x) = 0$ olduğundan Ehrenfest denklemi **tüm dalga paketleri için** tam olarak klasik Newton yörüngesini izler.
* **Kaos ve Yayılım:** Non-lineer potansiyellerde dalga paketi genişledikçe ($\sigma_x$ büyüdükçe) $\langle F(x) \rangle \neq F(\langle x \rangle)$ olur ve kuantum mekaniği klasik yörüngeden ayrılır (**Ehrenfest süresi**).

---

## 5. Çözümlü Örnek: Süperpozisyon Akısı

$\psi(x) = A e^{ikx} + B e^{-ikx}$ durumunda olasılık akısı:
$$\psi^* \psi' = (A^* e^{-ikx} + B^* e^{ikx})(ikA e^{ikx} - ikB e^{-ikx}) = ik(\lvert A \rvert^2 - \lvert B \rvert^2) + ik(B^* A e^{2ikx} - A^* B e^{-2ikx})$$
İkinci parantez tamamen gerçel (çapraz terimlerin $\text{Im}$ kısmı sıfır — çünkü $z - z^*$ pür sanal, $i(z-z^*)$ gerçeldir!) olduğu için sanal kısım:

$$J = \frac{\hbar k}{m}\left(\lvert A \rvert^2 - \lvert B \rvert^2\right) = J_{\text{sağ}} - J_{\text{sol}}$$

Gelen ve yansıyan dalgalar arasındaki girişim terimi yoğunluğu modüle etse de net akıda birbirini sıfırlar!

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [02.2 — Schrödinger Denkleminin Türetimi (TDSE & TISE)](02-schrodinger-equation-derivation.md)
* Sonraki Bölüm: [03.1 — Sonsuz ve Sonlu Potansiyel Kuyuları](../03-potential-systems/01-infinite-and-finite-wells.md)
* İlgili Simülasyon: [`simulations/02_tdse_split_step_fourier.py`](../simulations/02_tdse_split_step_fourier.py) (`--mode harmonic` ile Ehrenfest teoremi doğrulaması)
