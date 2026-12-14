# 01.2 — Fotoelektrik Olay ve Compton Saçılması

> *"Işık enerjisi uzayda sürekli olarak dağılmaz; uzayın belirli noktalarında yerelleşmiş, bölünemez ve yalnızca bütün olarak soğurulup yayılabilen enerji kuantumlarından oluşur."*  
> — **Albert Einstein**, *Annalen der Physik* (1905)

---

## 1. Fotoelektrik Olay ve Klasik Dalga Modelinin Çöküşü

Bir metal yüzeye belirli bir frekansın üzerinde elektromanyetik radyasyon düşürüldüğünde yüzeyden elektron kopar (**fotoelektronlar**). Klasik dalga teorisi, ışığın enerjisinin genliğin karesiyle ($I \propto E_0^2$) orantılı olduğunu öngörür ve şu üç hatalı tahmini yapar:

1. Yeterince şiddetli herhangi bir frekanstaki ışık elektron koparabilmelidir.
2. Maksimum kinetik enerji ışık şiddetiyle artmalıdır.
3. Düşük şiddetli ışıkta elektronun yeterli enerjiyi toplaması için ölçülebilir bir zaman gecikmesi olmalıdır.

Deneysel gerçekler ise tam tersidir:
* Her metal için keskin bir **eşik frekansı ($\nu_0$)** vardır; $\nu < \nu_0$ ise şiddet ne kadar artırılırsa artırılsın akım oluşmaz.
* Maksimum kinetik enerji yalnızca frekansa doğrusal olarak bağlıdır, şiddetten bağımsızdır.
* Elektron salınımı anlıktır ($\sim 10^{-9}\text{ s}$ mertebesinde gecikme yoktur).

---

## 2. Einstein'ın Foton Hipotezi

1905'te Albert Einstein, Planck'ın yalnızca duvar osilatörlerine uyguladığı kuantizasyonu elektromanyetik alanın bizzat kendisine genelledi. Frekansı $\nu$ olan ışık, her biri $E = h\nu$ enerjisi taşıyan **foton** paketlerinden oluşur.

Bir elektronu metalden koparmak için gereken minimum enerjiye **iş fonksiyonu ($\phi$)** denir. Enerji korunumu uyarınca kopan elektronun maksimum kinetik enerjisi:

$$K_{\max} = h\nu - \phi = e V_s$$

Burada $V_s$ elektronları durdurmak için uygulanan **durdurma potansiyeli (stopping potential)**, $e = 1.602176634 \times 10^{-19}\text{ C}$ ise temel yüktür. Eşik frekansı $\nu_0 = \phi / h$ ve eşik dalga boyu $\lambda_0 = hc / \phi$ olarak tanımlanır.

Robert Millikan 1916'da $V_s$ ile $\nu$ arasındaki doğrusal grafiğin eğimini ($h/e$) yüksek hassasiyetle ölçerek Einstein'ın denklemini doğrulamıştır.

---

## 3. Compton Saçılması: Fotonun Momentumu

Fotoelektrik olay ışığın enerji paketleri taşıdığını kanıtlamıştı; ancak fotonun gerçek bir parçacık gibi **momentum** taşıdığının kesin kanıtı 1923'te Arthur Holly Compton'ın X-ışını saçılma deneyiyle geldi.

Özel görelilikte kütlesiz ($m_0 = 0$) bir parçacık için enerji-momentum bağıntısı $E^2 = (pc)^2 + (m_0 c^2)^2$ olduğundan fotonun momentumu:

$$p = \frac{E}{c} = \frac{h\nu}{c} = \frac{h}{\lambda}$$

### 3.1. Göreli Saçılma Denkleminin Türetimi

Durgun bir serbest elektronla ($E_e = m_e c^2$, $\mathbf{p}_e = 0$) çarpışan, ilk dalga boyu $\lambda$ ve frekansı $\nu$ olan fotonun $\theta$ açısıyla $\lambda'$ dalga boyuna saçıldığını düşünelim.

**Enerji Korunumu:**
$$h\nu + m_e c^2 = h\nu' + E_e' \implies E_e' = m_e c^2 + h(\nu - \nu')$$

**Momentum Korunumu ($\mathbf{p}_{\text{foton}} = \mathbf{p}_{\text{foton}}' + \mathbf{p}_e'$):**
$$\mathbf{p}_e' = \mathbf{p} - \mathbf{p}' \implies (p_e' c)^2 = (pc)^2 + (p'c)^2 - 2pp'c^2\cos\theta = (h\nu)^2 + (h\nu')^2 - 2h^2\nu\nu'\cos\theta$$

Göreli elektron özdeşliği $(E_e')^2 - (p_e' c)^2 = (m_e c^2)^2$ içine her iki ifade yerleştirilip sadeleştirildiğinde:

$$2 m_e c^2 h(\nu - \nu') = 2 h^2 \nu \nu' (1 - \cos\theta)$$

Her iki tarafı $2 h c \nu \nu'$ ile böldüğümüzde ve $\lambda = c/\nu$ yerleştirdiğimizde **Compton Kayma Formülü** elde edilir:

$$\Delta\lambda = \lambda' - \lambda = \frac{h}{m_e c}(1 - \cos\theta) = \lambda_C (1 - \cos\theta)$$

Buradaki $\lambda_C = \frac{h}{m_e c} \approx 2.4263 \times 10^{-12}\text{ m} = 2.4263\text{ pm}$ sabiti **elektronun Compton dalga boyu**dur.

---

## 4. Sayısal Örnekler

### Örnek A: Sodyum Üzerinde Fotoelektrik Olay
Sodyum metalinin iş fonksiyonu $\phi = 2.28\text{ eV}$ olsun. Yüzeye $\lambda = 300\text{ nm}$ dalga boylu UV ışık gönderilirse:

1. Foton enerjisi:
   $$E_\gamma = \frac{hc}{\lambda} \approx \frac{1239.84\text{ eV}\cdot\text{nm}}{300\text{ nm}} \approx 4.133\text{ eV}$$
2. Maksimum kinetik enerji:
   $$K_{\max} = 4.133 - 2.280 = 1.853\text{ eV}$$
3. Durdurma potansiyeli $V_s = 1.853\text{ V}$ olur.

### Örnek B: $90^\circ$ Compton Saçılması
$\lambda = 0.0711\text{ nm}$ (Molibden $K_\alpha$ X-ışını) fotonları grafitten $\theta = 90^\circ$ açıyla saçılırsa:

$$\Delta\lambda = \lambda_C (1 - \cos 90^\circ) = 2.4263\text{ pm} = 0.002426\text{ nm}$$
$$\lambda' = 0.0711 + 0.002426 \approx 0.0735\text{ nm}$$

Foton enerjisinin yaklaşık $\%3.3$'ünü elektrona aktarır. Görünür ışıkta ($\lambda \approx 500\text{ nm}$) $\Delta\lambda/\lambda \sim 10^{-6}$ olduğundan Compton kayması gözlenemez; X-ışını ve gama ışınlarında ise baskın etkileşim mekanizmasıdır.

---

## 5. Mühendislik ve Sistem Bağlantısı

* **CCD / CMOS Görüntü Sensörleri ve Fotodiyotlar:** Silikonun bant aralığı ($E_g \approx 1.12\text{ eV}$, $\lambda_0 \approx 1107\text{ nm}$) fotoelektrik soğurma eşiği gibi çalışır; her soğurulan foton bir elektron-boşluk çifti üretir.
* **Güneş Hücreleri (Fotovoltaik):** Bant aralığından küçük enerjili fotonlar soğurulmaz, büyük enerjili fotonların fazlalığı ise ısıya dönüşür (Shockley-Queisser limiti).
* **Gama Işını Spektroskopisi ve Tıbbi Görüntüleme:** PET ve CT dedektörlerinde Compton saçılması hem görüntü gürültüsünün kaynağı hem de Compton teleskoplarında yön kestiriminin temelidir.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [01.1 — Kara Cisim Işıması ve Planck Kuanta Hipotezi](01-blackbody-and-planck.md)
* Sonraki Bölüm: [01.3 — De Broglie Hipotezi ve Dalga-Parçacık İkiliği](03-wave-particle-duality.md)
