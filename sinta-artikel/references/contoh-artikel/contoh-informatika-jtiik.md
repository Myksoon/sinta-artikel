<!-- Contoh latihan yang lulus cek_gaya.py. Data penelitian di contoh ini adalah data uji yang diberikan dalam permintaan, bukan hasil penelitian nyata; rujukannya nyata. Tiru struktur dan bahasanya, jangan angkanya. -->

# Perbandingan IndoBERT, Support Vector Machine, dan Naive Bayes untuk Analisis Sentimen Ulasan Aplikasi Transportasi Daring di Google Play

**Comparison of IndoBERT, Support Vector Machine, and Naive Bayes for Sentiment Analysis of Online Transportation App Reviews on Google Play**

[Nama Penulis 1], [Nama Penulis 2]
[Program Studi, Fakultas, Universitas, Kota]
Email korespondensi: [email]

## ABSTRAK

Ulasan pengguna di Google Play memuat penilaian langsung terhadap kualitas layanan aplikasi transportasi daring, tetapi jumlahnya terlalu besar untuk dibaca secara manual sehingga diperlukan klasifikasi sentimen otomatis yang andal. Penelitian ini bertujuan membandingkan kinerja model IndoBERT dengan dua metode pembelajaran mesin klasik, yaitu Support Vector Machine (SVM) dan Multinomial Naive Bayes, dalam mengklasifikasikan sentimen ulasan berbahasa Indonesia ke dalam tiga kelas. Dataset terdiri atas 6.000 ulasan yang dikumpulkan dari Google Play pada Januari hingga Juni 2025 dan dilabeli secara manual oleh tiga anotator dengan nilai Cohen's kappa rata-rata 0,81. Data dibagi secara bertingkat dengan rasio 80:20, sedangkan penyetelan hiperparameter dilakukan dengan validasi silang lima lipatan pada data latih. Hasil pengujian menunjukkan bahwa IndoBERT memperoleh akurasi 0,917 dan F1-macro 0,889, lebih tinggi daripada SVM dengan akurasi 0,842 dan F1-macro 0,781 serta Naive Bayes dengan akurasi 0,803 dan F1-macro 0,724. Selisih terbesar terdapat pada kelas netral, dengan F1 sebesar 0,74 pada IndoBERT, 0,52 pada SVM, dan 0,41 pada Naive Bayes. Temuan ini mengindikasikan bahwa representasi kontekstual IndoBERT lebih mampu menangkap ulasan bermuatan sentimen campuran yang menjadi sumber utama kesalahan klasifikasi pada model berbasis TF-IDF.

**Kata kunci:** analisis sentimen; IndoBERT; Naive Bayes; Support Vector Machine; ulasan aplikasi

## ABSTRACT

User reviews on Google Play contain direct assessments of the service quality of online transportation applications, but their volume is too large to be read manually, so a reliable automatic sentiment classification is required. This study aims to compare the performance of IndoBERT with two classical machine learning methods, Support Vector Machine (SVM) and Multinomial Naive Bayes, in classifying Indonesian-language reviews into three sentiment classes. The dataset consists of 6,000 reviews collected from Google Play between January and June 2025 and manually labeled by three annotators with an average Cohen's kappa of 0.81. The data were split in a stratified manner with an 80:20 ratio, and hyperparameters were tuned using five-fold cross-validation on the training data. The results show that IndoBERT achieved an accuracy of 0.917 and a macro-F1 of 0.889, higher than SVM with an accuracy of 0.842 and a macro-F1 of 0.781 and Naive Bayes with an accuracy of 0.803 and a macro-F1 of 0.724. The largest gap was found in the neutral class, with F1 scores of 0.74 for IndoBERT, 0.52 for SVM, and 0.41 for Naive Bayes. These findings indicate that the contextual representations of IndoBERT capture reviews with mixed sentiment better, which are the main source of misclassification in TF-IDF-based models.

**Keywords:** app reviews; IndoBERT; Naive Bayes; sentiment analysis; Support Vector Machine

## PENDAHULUAN

Jumlah pengguna internet di Indonesia mencapai 221,56 juta jiwa pada tahun 2024 (Asosiasi Penyelenggara Jasa Internet Indonesia, 2024), dan sebagian besar layanan sehari-hari, termasuk pemesanan transportasi, kini diakses melalui aplikasi bergerak. Pengguna aplikasi transportasi daring menuliskan pengalaman mereka di kolom ulasan Google Play, mulai dari keluhan tarif, ketepatan waktu pengemudi, hingga gangguan teknis aplikasi. Kumpulan ulasan tersebut merupakan sumber umpan balik yang bernilai bagi penyedia layanan, tetapi jumlahnya yang mencapai ribuan ulasan per bulan membuat pembacaan manual tidak lagi efisien. Analisis sentimen, yaitu bidang yang mengkaji pendapat, penilaian, dan emosi seseorang terhadap suatu entitas dalam bentuk teks (Liu, 2012), dapat dipakai untuk mengelompokkan ulasan tersebut secara otomatis ke dalam kategori positif, negatif, atau netral.

Pendekatan pembelajaran mesin klasik telah lama dipakai untuk klasifikasi sentimen. Pang, Lee dan Vaithyanathan (2002) menunjukkan bahwa metode pembelajaran terawasi seperti Naive Bayes dan SVM dapat mengungguli pendekatan berbasis aturan pada klasifikasi ulasan film. SVM bekerja dengan mencari bidang pemisah yang memaksimalkan margin antarkelas (Cortes dan Vapnik, 1995) dan terbukti efektif pada data teks berdimensi tinggi yang bersifat jarang (Joachims, 1998). Naive Bayes, di sisi lain, menghitung peluang suatu dokumen termasuk ke dalam kelas tertentu berdasarkan frekuensi kata dengan asumsi independensi antarfitur, dan karena asumsi itu prosesnya cepat dan sederhana (Manning, Raghavan dan Schütze, 2008). Survei Medhat, Hassan dan Korashy (2014) mencatat bahwa kedua metode tersebut termasuk yang paling banyak dipakai dalam penelitian analisis sentimen berbasis pembelajaran mesin.

Kelemahan utama kedua metode tersebut terletak pada representasi teks berbasis frekuensi kata seperti TF-IDF, yang tidak memperhitungkan urutan dan konteks kata dalam kalimat. Keterbatasan ini mulai diatasi oleh arsitektur Transformer yang memakai mekanisme perhatian (*attention*) untuk memodelkan hubungan antarkata dalam satu kalimat (Vaswani et al., 2017). BERT kemudian memanfaatkan arsitektur tersebut untuk melatih representasi bahasa secara dua arah pada korpus berukuran besar, lalu menyesuaikannya pada tugas tertentu melalui *fine-tuning* (Devlin et al., 2019). Untuk bahasa Indonesia, Wilie et al. (2020) memperkenalkan tolok ukur IndoNLU beserta model IndoBERT, sedangkan Koto et al. (2020) mengembangkan IndoLEM dan model IndoBERT yang dilatih secara terpisah. Kedua penelitian tersebut melaporkan bahwa model praterlatih berbahasa Indonesia unggul atas model multibahasa maupun metode klasik pada sejumlah tugas, termasuk analisis sentimen.

Meskipun keunggulan model berbasis Transformer telah banyak dilaporkan, sebagian besar evaluasi dilakukan pada dataset tolok ukur yang telah dibersihkan dan umumnya hanya terdiri atas dua kelas. Ulasan aplikasi memiliki karakteristik yang berbeda, karena kalimatnya pendek, banyak memakai kata tidak baku dan singkatan, serta sering memuat pujian dan keluhan sekaligus dalam satu ulasan. Karakteristik terakhir membuat kelas netral sulit dibedakan dari kelas lainnya, padahal kemampuan memisahkan ulasan netral penting agar penyedia layanan tidak salah membaca tingkat kepuasan pengguna. Selain itu, model klasik masih banyak dipilih dalam praktik karena kebutuhan komputasinya jauh lebih rendah. Oleh karena itu, besarnya selisih kinerja perlu diketahui secara terukur sebelum memutuskan model yang akan dipakai.

Kebaruan penelitian ini terletak pada perbandingan IndoBERT, SVM, dan Naive Bayes pada ulasan aplikasi transportasi daring dengan tiga kelas sentimen yang dilabeli secara manual oleh tiga anotator, disertai analisis kinerja per kelas untuk mengetahui pada kelas mana keunggulan model kontekstual paling besar. Berdasarkan uraian tersebut, penelitian ini bertujuan membandingkan akurasi dan F1-macro ketiga model, serta menganalisis perbedaan kinerjanya pada kelas netral yang paling sulit diklasifikasikan.

## METODE PENELITIAN

Penelitian ini merupakan penelitian eksperimen komputasional yang membandingkan tiga model klasifikasi sentimen. Tahapan penelitian meliputi pengumpulan data, pelabelan, pra-pemrosesan, pembagian data, pelatihan dan penyetelan model, serta evaluasi.

### Pengumpulan dan Pelabelan Data

Data berupa 6.000 ulasan aplikasi transportasi daring di Google Play yang diambil pada Januari hingga Juni 2025 menggunakan pustaka google-play-scraper. Setiap ulasan dilabeli secara manual ke dalam tiga kelas, yaitu positif, negatif, dan netral, oleh tiga anotator. Ulasan dikategorikan netral apabila tidak memuat penilaian yang jelas atau memuat penilaian positif dan negatif dalam porsi yang seimbang. Kesepakatan antaranotator diukur dengan Cohen's kappa dan menghasilkan nilai rata-rata 0,81, yang menunjukkan tingkat kesepakatan yang tinggi. Distribusi kelas hasil pelabelan disajikan pada Tabel 1.

**Tabel 1.** Distribusi kelas sentimen

| Kelas | Jumlah ulasan | Persentase |
| --- | --- | --- |
| Positif | 2.910 | 48,5% |
| Negatif | 2.180 | 36,3% |
| Netral | 910 | 15,2% |
| Total | 6.000 | 100% |

Berdasarkan Tabel 1, kelas netral hanya mencakup 15,2% dari keseluruhan data, sehingga dataset bersifat tidak seimbang dan F1-macro dipakai sebagai ukuran utama di samping akurasi.

### Pra-pemrosesan

Pra-pemrosesan dilakukan melalui tahap *case folding*, penghapusan URL, emoji, dan angka, normalisasi kata tidak baku menggunakan kamus berisi 3.500 entri, serta tokenisasi. Untuk SVM dan Naive Bayes, tahap tersebut dilanjutkan dengan penghapusan *stopword* dan *stemming* menggunakan pustaka Sastrawi, karena kedua model bergantung pada frekuensi kata dasar. Penghapusan *stopword* dan *stemming* tidak diterapkan pada IndoBERT agar struktur kalimat yang diperlukan oleh model kontekstual tetap utuh.

### Pembagian Data dan Pelatihan Model

Data dibagi menjadi 80% data latih dan 20% data uji secara bertingkat (*stratified*) agar proporsi ketiga kelas tetap sama pada kedua bagian. Penyetelan hiperparameter dilakukan dengan validasi silang lima lipatan pada data latih, sedangkan data uji hanya dipakai satu kali untuk evaluasi akhir. SVM linear dan Multinomial Naive Bayes dibangun dengan pustaka scikit-learn (Pedregosa et al., 2011) memakai representasi TF-IDF unigram dan bigram, dengan parameter regularisasi C = 1 pada SVM. IndoBERT memakai model praterlatih indobenchmark/indobert-base-p1 (Wilie et al., 2020) yang di-*fine-tune* melalui pustaka Transformers (Wolf et al., 2020) selama empat epoch dengan laju pembelajaran 2 × 10⁻⁵, ukuran *batch* 16, dan pengoptimal AdamW (Loshchilov dan Hutter, 2019). Nilai laju pembelajaran tersebut berada dalam rentang yang direkomendasikan untuk *fine-tuning* BERT pada klasifikasi teks (Sun et al., 2019).

### Evaluasi

Kinerja model diukur dengan akurasi dan F1-macro pada data uji. F1-macro dihitung sebagai rata-rata nilai F1 ketiga kelas tanpa pembobotan jumlah data, yang membuat kinerja pada kelas minoritas berpengaruh sama besar dengan kelas mayoritas (Sokolova dan Lapalme, 2009). Nilai F1 per kelas juga dianalisis untuk mengetahui kelas yang paling sulit diklasifikasikan oleh setiap model.

## HASIL DAN PEMBAHASAN

### Kinerja Keseluruhan Model

Hasil pengujian ketiga model pada data uji disajikan pada Tabel 2.

**Tabel 2.** Kinerja model pada data uji

| Model | Representasi | Akurasi | F1-macro | F1 kelas netral |
| --- | --- | --- | --- | --- |
| Multinomial Naive Bayes | TF-IDF unigram-bigram | 0,803 | 0,724 | 0,41 |
| SVM linear | TF-IDF unigram-bigram | 0,842 | 0,781 | 0,52 |
| IndoBERT-base | Representasi kontekstual | 0,917 | 0,889 | 0,74 |

Berdasarkan Tabel 2, IndoBERT memperoleh kinerja tertinggi dengan akurasi 0,917 dan F1-macro 0,889, diikuti SVM dengan akurasi 0,842 dan F1-macro 0,781, kemudian Naive Bayes dengan akurasi 0,803 dan F1-macro 0,724. Selisih akurasi IndoBERT terhadap SVM sebesar 7,5 poin persentase, sedangkan selisih F1-macro mencapai 10,8 poin persentase. Selisih F1-macro yang lebih besar daripada selisih akurasi menunjukkan bahwa keunggulan IndoBERT juga berasal dari kemampuannya mengenali kelas minoritas, bukan dari kelas mayoritas saja. Temuan ini sejalan dengan Wilie et al. (2020) dan Koto et al. (2020) yang melaporkan keunggulan IndoBERT atas metode klasik pada tugas analisis sentimen berbahasa Indonesia.

Di antara kedua metode klasik, SVM unggul atas Naive Bayes pada kedua ukuran. Hasil ini sesuai dengan temuan Pang, Lee dan Vaithyanathan (2002) serta Joachims (1998) bahwa SVM cenderung lebih baik pada data teks berdimensi tinggi, karena SVM tidak bergantung pada asumsi independensi antarfitur seperti yang digunakan Naive Bayes. Representasi bigram juga diduga membantu SVM menangkap frasa negasi seperti "tidak bagus" atau "kurang cepat", tetapi informasi tersebut tetap terbatas pada pasangan kata yang berdekatan.

### Kinerja pada Kelas Netral

Kelas netral merupakan kelas dengan kinerja terendah pada ketiga model. Nilai F1 kelas netral hanya 0,41 pada Naive Bayes dan 0,52 pada SVM, sedangkan IndoBERT mencapai 0,74. Dengan demikian, selisih antara IndoBERT dan SVM pada kelas netral mencapai 22 poin, jauh lebih besar daripada selisih akurasi keseluruhan. Rendahnya kinerja kelas netral diduga disebabkan oleh dua hal. Pertama, jumlah ulasan netral hanya 15,2% dari dataset, yang berarti contoh yang dapat dipelajari model jauh lebih sedikit daripada kelas lainnya. Kedua, banyak ulasan netral memuat kata bermuatan positif dan negatif sekaligus, seperti ulasan yang memuji pengemudi tetapi mengeluhkan tarif, sehingga model berbasis frekuensi kata menerima sinyal yang saling bertentangan.

IndoBERT lebih mampu menangani ulasan semacam itu karena representasinya dibangun dari seluruh konteks kalimat melalui mekanisme perhatian (Vaswani et al., 2017; Devlin et al., 2019). Selain kemunculan kata seperti "bagus" atau "mahal", model juga memperhitungkan hubungan kata tersebut dengan kata lain di sekitarnya. Keunggulan ini juga didukung oleh pra-pemrosesan yang mempertahankan kata fungsi dan bentuk kata asli. Dengan cara ini, penanda kontras seperti "tapi" dan "cuma" tetap tersedia bagi model. Sebaliknya, penghapusan *stopword* pada SVM dan Naive Bayes berpotensi menghilangkan sebagian penanda tersebut, sehingga ulasan bermuatan campuran lebih mudah tergolong ke kelas positif atau negatif.

Meskipun unggul, IndoBERT masih menyisakan kesalahan pada kelas netral dengan F1 sebesar 0,74. Hal ini menunjukkan bahwa ketidakseimbangan kelas tetap memengaruhi model kontekstual. Teknik penyeimbangan data seperti SMOTE (Chawla et al., 2002) dapat diuji pada model klasik, sedangkan pada IndoBERT penyeimbangan dapat dilakukan melalui pembobotan fungsi kerugian atau penambahan data netral. Dari sisi praktik, pilihan model perlu mempertimbangkan kebutuhan komputasi. SVM memberikan akurasi 0,842 dengan biaya pelatihan yang jauh lebih rendah dan dapat dipakai untuk pemantauan cepat, sedangkan IndoBERT lebih sesuai apabila penyedia layanan memerlukan pemisahan ulasan netral yang lebih akurat.

## KESIMPULAN

Penelitian ini menunjukkan bahwa IndoBERT memberikan kinerja terbaik dalam klasifikasi sentimen tiga kelas pada 6.000 ulasan aplikasi transportasi daring, dengan akurasi 0,917 dan F1-macro 0,889, diikuti SVM dengan akurasi 0,842 dan F1-macro 0,781 serta Naive Bayes dengan akurasi 0,803 dan F1-macro 0,724. Keunggulan IndoBERT paling besar terdapat pada kelas netral, dengan F1 sebesar 0,74 dibandingkan 0,52 pada SVM dan 0,41 pada Naive Bayes, yang mengindikasikan bahwa representasi kontekstual lebih mampu mengenali ulasan bermuatan sentimen campuran. Penelitian ini terbatas pada satu kategori aplikasi dan satu periode pengambilan data, serta belum menerapkan teknik penyeimbangan kelas. Penelitian selanjutnya disarankan untuk menguji model pada kategori aplikasi lain dan membandingkan teknik penanganan ketidakseimbangan kelas untuk meningkatkan kinerja pada kelas netral.

## DAFTAR PUSTAKA

ASOSIASI PENYELENGGARA JASA INTERNET INDONESIA, 2024. Survei penetrasi internet Indonesia 2024. Jakarta: APJII.

CHAWLA, N.V., BOWYER, K.W., HALL, L.O. DAN KEGELMEYER, W.P., 2002. SMOTE: synthetic minority over-sampling technique. Journal of Artificial Intelligence Research, 16, hal.321–357. https://doi.org/10.1613/jair.953

CORTES, C. DAN VAPNIK, V., 1995. Support-vector networks. Machine Learning, 20(3), hal.273–297. https://doi.org/10.1007/BF00994018

DEVLIN, J., CHANG, M.-W., LEE, K. DAN TOUTANOVA, K., 2019. BERT: pre-training of deep bidirectional transformers for language understanding. Dalam: Proceedings of NAACL-HLT 2019, hal.4171–4186. https://doi.org/10.18653/v1/N19-1423

JOACHIMS, T., 1998. Text categorization with support vector machines: learning with many relevant features. Dalam: ECML 1998, LNCS 1398, hal.137–142. https://doi.org/10.1007/BFb0026683

KOTO, F., RAHIMI, A., LAU, J.H. DAN BALDWIN, T., 2020. IndoLEM and IndoBERT: a benchmark dataset and pre-trained language model for Indonesian NLP. Dalam: Proceedings of COLING 2020, hal.757–770. https://doi.org/10.18653/v1/2020.coling-main.66

LIU, B., 2012. Sentiment analysis and opinion mining. Synthesis Lectures on Human Language Technologies, 5(1), hal.1–167. https://doi.org/10.2200/S00416ED1V01Y201204HLT016

LOSHCHILOV, I. DAN HUTTER, F., 2019. Decoupled weight decay regularization. Dalam: International Conference on Learning Representations (ICLR) 2019.

MANNING, C.D., RAGHAVAN, P. DAN SCHÜTZE, H., 2008. Introduction to information retrieval. Cambridge: Cambridge University Press.

MEDHAT, W., HASSAN, A. DAN KORASHY, H., 2014. Sentiment analysis algorithms and applications: a survey. Ain Shams Engineering Journal, 5(4), hal.1093–1113. https://doi.org/10.1016/j.asej.2014.04.011

PANG, B., LEE, L. DAN VAITHYANATHAN, S., 2002. Thumbs up? Sentiment classification using machine learning techniques. Dalam: Proceedings of EMNLP 2002, hal.79–86. https://doi.org/10.3115/1118693.1118704

PEDREGOSA, F. ET AL., 2011. Scikit-learn: machine learning in Python. Journal of Machine Learning Research, 12, hal.2825–2830.

SOKOLOVA, M. DAN LAPALME, G., 2009. A systematic analysis of performance measures for classification tasks. Information Processing & Management, 45(4), hal.427–437. https://doi.org/10.1016/j.ipm.2009.03.002

SUN, C., QIU, X., XU, Y. DAN HUANG, X., 2019. How to fine-tune BERT for text classification? Dalam: CCL 2019, LNCS 11856, hal.194–206. https://doi.org/10.1007/978-3-030-32381-3_16

VASWANI, A., SHAZEER, N., PARMAR, N., USZKOREIT, J., JONES, L., GOMEZ, A.N., KAISER, Ł. DAN POLOSUKHIN, I., 2017. Attention is all you need. Advances in Neural Information Processing Systems, 30.

WILIE, B., VINCENTIO, K., WINATA, G.I., CAHYAWIJAYA, S., LI, X., LIM, Z.Y., SOLEMAN, S., MAHENDRA, R., FUNG, P., BAHAR, S. DAN PURWARIANTI, A., 2020. IndoNLU: benchmark and resources for evaluating Indonesian natural language understanding. Dalam: Proceedings of AACL-IJCNLP 2020, hal.843–857.

WOLF, T. ET AL., 2020. Transformers: state-of-the-art natural language processing. Dalam: Proceedings of EMNLP 2020: System Demonstrations, hal.38–45. https://doi.org/10.18653/v1/2020.emnlp-demos.6
