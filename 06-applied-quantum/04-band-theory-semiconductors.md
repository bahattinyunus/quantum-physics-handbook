# 06.4 — Katı Hal Fiziği ve Yarı İletken Bant Teorisi

> *"Tüm modern bilişim devrimi — işlemcilerden belleklere ve LED'lere kadar — elektronların periyodik kristal örgülerindeki kuantum bant yapısının mühendisliğidir."*

---

## 1. Periyodik Potansiyeller ve Bloch Teoremi

Bir kristal katıda elektronlar, atom çekirdeklerinin oluşturduğu periyodik bir potansiyel içinde hareket eder ($a$ örgü sabiti olmak üzere):

$$V(x + a) = V(x)$$

1928'de Felix Bloch, öteleme operatörü $\hat{T}_a \psi(x) = \psi(x + a)$ ile Hamiltonyenin değiştiğini ($[\hat{H}, \hat{T}_a] = 0$) kullanarak **Bloch Teoremi**'ni ispatladı. Buna göre periyodik potansiyeldeki TISE özçözümleri, bir düzlem dalga ile periyodik bir fonksiyonun çarpımıdır:

$$\psi_{nk}(x) = e^{i k x} u_{nk}(x), \qquad u_{nk}(x + a) = u_{nk}(x)$$

Burada $k$ **kristal momentumu** (veya Bloch dalga vektörü), $n$ ise **bant indisi**dir. $k$ uzayı $2\pi/a$ periyotlu olduğundan tüm bağımsız fiziksel durumlar **Birinci Brillouin Bölgesi** içinde yer alır:

$$k \in \left[ -\frac{\pi}{a}, \, \frac{\pi}{a} \right]$$

---

## 2. Enerji Bantlarının Oluşumu: Kronig-Penney ve Sıkı Bağ Modeli

### 2.1. Sıkı Bağ Yaklaşımı (Tight-Binding Model)
İzole atomlar birbirine yaklaştırıldığında keskin atomik enerji seviyeleri, komşu atomlar arasındaki kuantum tünelleme ($t$ atlama genliği) nedeniyle genişleyerek **enerji bantlarına** dönüşür:

$$E(k) = E_0 - 2t \cos(k a)$$

* Bant genişliği $W = 4t$ olup komşu atomların orbital örtüşmesine bağlıdır.
* **Bragg Yansıması ve Yasak Bant Aralıkları ($E_g$):** Brillouin bölgesi sınırında ($k = \pm\pi/a$) elektron dalgaları duran dalga oluşturur ($\cos(\pi x/a)$ ve $\sin(\pi x/a)$). İki duran dalganın iyon çekirdekleri üzerinde yoğunlaşma farkı iki farklı enerji üretir ve aralarında elektronların bulunamadığı **yasak enerji bant aralığı ($E_g$)** doğar! (Aynı sonuç periyodik delta bariyerli **Kronig-Penney modelinde** $\cos(ka) = \cos(\alpha a) + P \frac{\sin(\alpha a)}{\alpha a}$ şartından çıkar.)

---

## 3. İletkenler, Yarı İletkenler ve Yalıtkanlar

Pauli dışlama ilkesi ve Fermi-Dirac dağılımı uyarınca elektronlar $T = 0\text{ K}$'de **Fermi Enerjisi ($E_F$)** seviyesine kadar olan durumları doldurur:

$$f(E) = \frac{1}{e^{(E - E_F)/(k_B T)} + 1}$$

1. **İletkenler (Metaller — Cu, Al):** $E_F$ yarı dolu bir bandın içindedir (veya valans ve iletim bantları örtüşür). Küçük bir elektrik alan bile elektronları boş seviyelere hızlandırabilir.
2. **Yalıtkanlar ($\text{SiO}_2$, Elmas):** Valans bandı tamamen dolu, iletim bandı tamamen boştur ve bant aralığı geniştir ($E_g > 4\text{ eV}$).
3. **Yarı İletkenler (Si, Ge, GaAs):** $T = 0$'da yalıtkan gibidirler; ancak bant aralığı küçüktür (**Silikon $E_g \approx 1.12\text{ eV}$**, **GaAs $E_g \approx 1.42\text{ eV}$**). Oda sıcaklığında ($k_B T \approx 25.85\text{ meV}$) termal uyarım veya katkılamayla elektronlar iletim bandına geçer.

### Etkin Kütle ($m^*$) Kavramı
Kristal içi periyodik kuvvetler elektronun dinamik tepkisini değiştirir. Dalga paketinin ivmelenmesi serbest kütle $m_e$ yerine **etkin kütle** ile belirlenir:

$$\frac{1}{m^*} = \frac{1}{\hbar^2} \frac{d^2 E(k)}{d k^2}$$

Bandın tepesinde eğrilik negatiftir ($m^* < 0$); bu boşluklara pozitif yüklü, pozitif etkin kütleli **delik (hole)** adı verilir.

---

## 4. Katkılama (Doping), p-n Eklemi ve Modern Çip Fiziği

* **n-tipi Yarı İletken:** Silikona ($4$ valans) Fosfor ($5$ valans) eklendiğinde iletim bandının hemen altında verici (*donor*) seviyesi oluşur; çoğunluk taşıyıcıları elektronlardır.
* **p-tipi Yarı İletken:** Bor ($3$ valans) eklendiğinde valans bandının üzerinde alıcı (*acceptor*) seviyesi oluşur; çoğunluk taşıyıcıları deliklerdir.
* **p-n Eklemi ve Diyot / MOSFET:** p ve n bölgeleri birleştiğinde taşıyıcı difüzyonuyla bir **tükenim bölgesi (depletion region)** ve dahili potansiyel bariyeri oluşur. MOSFET transistörlerde kapı gerilimi ($V_{GS}$) bu kuantum potansiyel bariyerini aşağı çekerek kaynak-oluk kanalı açar.

### Moore Yasasının Kuantum Sınırları
Transistör kapı uzunlukları $2\text{–}3\text{ nm}$ ölçeğine indiğinde:
1. İnce kapı yalıtkanından istenmeyen **kuantum tünelleme** akımları akar.
2. Küçülen kanal genişliği kuantum hapsi (quantum confinement) nedeniyle etkin bant aralığını ve eşik gerilimini ($V_{\text{th}}$) kaydırır.
Bu yüzden geleceğin hesaplama mimarileri yalnızca daha küçük CMOS değil, **kuantum etkilerini engel değil kaynak olarak kullanan** tünel FET'lere, spintroniğe ve kuantum işlemcilere yönelmektedir.

---

## 📚 İleri Okuma ve Geçiş
* Önceki Bölüm: [06.3 — Kübitler, Bloch Küresi ve Kuantum Kapıları](03-qubits-and-quantum-gates.md)
* Kaynakça: [Referanslar ve Okuma Listesi](../references/bibliography.md)
* Ana Sayfa: [Quantum Physics Handbook](../README.md)
