# 06.1 — Pertürbasyon Teorisi ve Fermi'nin Altın Kuralı

> *"Gerçek dünyada tam çözülebilen yalnızca birkaç ideal model vardır; fiziğin geri kalanının neredeyse tamamı pertürbasyon teorisiyle fethedilir."*

---

## 1. Zamandan Bağımsız Pertürbasyon Teorisi (Dejenere Olmayan)

Birçok gerçek sistemin Hamiltonyeni, tam çözümünü bildiğimiz bir $\hat{H}_0$ ($\hat{H}_0 \lvert n^{(0)}\rangle = E_n^{(0)} \lvert n^{(0)}\rangle$) ile küçük bir $\lambda \hat{H}'$ ($\lambda \ll 1$) bozucu terimin toplamı olarak yazılabilir:

$$\hat{H} = \hat{H}_0 + \lambda \hat{H}'$$

Özdeğer ve özdurumları $\lambda$ kuvvet serisi olarak açalım:

$$E_n = E_n^{(0)} + \lambda E_n^{(1)} + \lambda^2 E_n^{(2)} + \dots, \qquad \lvert n \rangle = \lvert n^{(0)} \rangle + \lambda \lvert n^{(1)} \rangle + \lambda^2 \lvert n^{(2)} \rangle + \dots$$

### Birinci ve İkinci Mertebe Düzeltmeler
TISE içine yerleştirip $\lambda$'nın aynı kuvvetlerini eşitlediğimizde:

1. **Birinci Mertebe Enerji Kayması:**
   $$E_n^{(1)} = \langle n^{(0)} \vert \hat{H}' \vert n^{(0)} \rangle$$
   Yani birinci mertebe enerji düzeltmesi, pertürbasyonun bozulmamış durumdaki **beklenen değeridir**.

2. **Birinci Mertebe Durum Düzeltmesi:**
   $$\lvert n^{(1)} \rangle = \sum_{k \neq n} \frac{\langle k^{(0)} \vert \hat{H}' \vert n^{(0)} \rangle}{E_n^{(0)} - E_k^{(0)}} \lvert k^{(0)} \rangle$$

3. **İkinci Mertebe Enerji Kayması:**
   $$E_n^{(2)} = \sum_{k \neq n} \frac{\lvert \langle k^{(0)} \vert \hat{H}' \vert n^{(0)} \rangle \rvert^2}{E_n^{(0)} - E_k^{(0)}}$$
   **Dikkat:** Taban durumu ($n = 0$) için paydadaki $E_0^{(0)} - E_k^{(0)} < 0$ olduğundan ikinci mertebe düzeltme $E_0^{(2)} \leq 0$ olur — pertürbasyon taban durumu enerjisini daima aşağı çeker!

---

## 2. Dejenere Pertürbasyon Teorisi ve Fiziksel Etkiler

Eğer $E_n^{(0)}$ seviyesi $g$-katlı dejenere ise payda $E_n^{(0)} - E_k^{(0)} = 0$ patlar. Bu durumda bozucu $\hat{H}'$ matrisi yalnızca bu $g \times g$ dejenere alt uzayda kurulup **köşegenleştirilir**:

$$W_{ij} = \langle n, i^{(0)} \vert \hat{H}' \vert n, j^{(0)} \rangle$$

$W$ matrisinin özdeğerleri birinci mertebe enerji yarılmalarını, özvektörleri ise doğru "sıfırıncı mertebe" bazını verir.

### Başlıca Fiziksel Uygulamalar
* **Stark Etkisi:** Atomun dış bir elektrik alana ($\hat{H}' = -e \mathcal{E} z$) konması. Hidrojen $n=1$ taban durumunda parite simetrisi nedeniyle birinci mertebe kayma sıfırdır (kuadratik Stark etkisi $\propto \mathcal{E}^2$); ancak $n=2$'de $2s$ ve $2p_z$ dejenere olduğu için doğrusal yarılma ($\Delta E = \pm 3 e a_0 \mathcal{E}$) görülür.
* **Zeeman Etkisi:** Dış manyetik alan $\mathbf{B}$ altında $\hat{H}' = \frac{\mu_B}{\hbar}(\hat{\mathbf{L}} + 2\hat{\mathbf{S}})\cdot\mathbf{B}$ etkileşimi spektral çizgileri yarar (astrofizikte yıldız manyetik alanlarını ölçmek için kullanılır).
* **İnce Yapı (Fine Structure):** Göreli kinetik enerji düzeltmesi ($\propto \hat{p}^4$), spin-yörünge eşleşmesi ($\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$) ve Darwin teriminin toplamı.

---

## 3. Zamana Bağlı Pertürbasyon ve Fermi'nin Altın Kuralı

$\hat{H}(t) = \hat{H}_0 + \hat{V}(t)$ sisteminde zamanla değişen $\hat{V}(t)$, başlangıçtaki $\lvert i \rangle$ durumundan $\lvert f \rangle$ durumuna geçişleri tetikler. Etkileşim resminde birinci mertebe geçiş genliği:

$$c_f(t) = -\frac{i}{\hbar} \int_0^t \langle f \vert \hat{V}(t') \vert i \rangle e^{i \omega_{fi} t'} \, dt', \qquad \omega_{fi} = \frac{E_f - E_i}{\hbar}$$

Harmonik (sinüzoidal) bir elektromanyetik alan $\hat{V}(t) = \hat{V}_0 e^{-i\omega t} + \hat{V}_0^\dagger e^{i\omega t}$ altında son durumlar $\rho(E_f)$ durum yoğunluğuna sahip bir süreklilik oluşturuyorsa $t \to \infty$ limitinde sabit bir geçiş hızı (**Fermi'nin Altın Kuralı**) elde edilir:

$$\Gamma_{i \to f} = \frac{2\pi}{\hbar} \left\lvert \langle f \vert \hat{V}_0 \vert i \rangle \right\rvert^2 \rho(E_f)$$

### Lazer Fiziği ve Uyarılmış Emisyon
* $\omega \approx \omega_{fi}$ rezonansında soğurma (absorption) ve **uyarılmış emisyon (stimulated emission)** aynı $\lvert \langle f \vert \hat{V}_0 \vert i \rangle \rvert^2$ matris elemanını paylaşır; foton fazı ve yönü gelen fotonla birebir eşleşir (**LASER**).
* $\langle f \vert \hat{\mathbf{r}} \vert i \rangle$ elektrik dipol matris elemanının sıfırdan farklı olması $\Delta l = \pm 1, \Delta m_l \in \{0, \pm 1\}$ seçim kurallarını doğurur.

---

## 4. Sayısal Örnek: Eğimli Kuyu Pertürbasyonu

$0 < x < L$ sonsuz kuyusunun tabanına zayıf bir elektrik alan uygulanarak $\hat{H}'(x) = \epsilon \frac{x}{L}$ ($\epsilon \ll E_1$) eklensin. Birinci mertebe enerji düzeltmesi:

$$E_n^{(1)} = \frac{2\epsilon}{L^2} \int_0^L x \sin^2\left(\frac{n\pi x}{L}\right) dx = \frac{\epsilon}{2}$$

Tüm enerji seviyeleri eşit miktarda $\epsilon/2$ yukarı kayar (çünkü $\langle x \rangle = L/2$).

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [05.3 — Elektron Spini, Pauli Matrisleri ve Özdeş Parçacıklar](../05-atomic-structure/03-spin-pauli-matrices-and-fermions.md)
* Sonraki Bölüm: [06.2 — Kuantum Dolanıklık, EPR Paradoksu ve Bell Teoremi](02-entanglement-and-bell-theorem.md)
