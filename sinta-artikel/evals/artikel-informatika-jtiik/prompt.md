---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

tolong buatin artikel ilmiah buat aku submit ke JTIIK (Jurnal Teknologi Informasi dan Ilmu Komputer, Brawijaya). topiknya analisis sentimen ulasan aplikasi transportasi online di google play, bandingin IndoBERT sama SVM dan Naive Bayes. simpan hasilnya di artikel_jtiik.md

data dan hasil penelitianku:
- 6.000 ulasan aplikasi transportasi daring di Google Play, diambil Januari–Juni 2025 pakai google-play-scraper
- label manual 3 kelas: positif 2.910, negatif 2.180, netral 910 (dilabeli 3 anotator, Cohen's kappa rata-rata 0,81)
- preprocessing: case folding, hapus URL/emoji/angka, normalisasi kata tidak baku pakai kamus 3.500 entri, tokenisasi. stopword removal + stemming Sastrawi cuma buat SVM & NB
- split 80:20 stratified, 5-fold CV di data latih buat tuning
- SVM linear + TF-IDF unigram-bigram (C=1): akurasi 0,842, F1-macro 0,781
- Multinomial Naive Bayes + TF-IDF: akurasi 0,803, F1-macro 0,724
- IndoBERT-base (indobenchmark/indobert-base-p1) fine-tuning 4 epoch, lr 2e-5, batch 16, AdamW: akurasi 0,917, F1-macro 0,889
- kelas netral paling susah: F1 netral SVM 0,52, NB 0,41, IndoBERT 0,74
- pengguna internet Indonesia 221,56 juta jiwa (APJII, 2024)

referensi yang aku punya:
Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. Proceedings of NAACL-HLT 2019, 4171–4186. https://doi.org/10.18653/v1/N19-1423
Wilie, B., Vincentio, K., Winata, G. I., Cahyawijaya, S., Li, X., Lim, Z. Y., Soleman, S., Mahendra, R., Fung, P., Bahar, S., & Purwarianti, A. (2020). IndoNLU: Benchmark and resources for evaluating Indonesian natural language understanding. Proceedings of AACL-IJCNLP 2020, 843–857.
Koto, F., Rahimi, A., Lau, J. H., & Baldwin, T. (2020). IndoLEM and IndoBERT: A benchmark dataset and pre-trained language model for Indonesian NLP. Proceedings of COLING 2020, 757–770. https://doi.org/10.18653/v1/2020.coling-main.66
Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). Attention is all you need. Advances in Neural Information Processing Systems, 30.
Cortes, C., & Vapnik, V. (1995). Support-vector networks. Machine Learning, 20(3), 273–297. https://doi.org/10.1007/BF00994018
Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830.
Liu, B. (2012). Sentiment analysis and opinion mining. Synthesis Lectures on Human Language Technologies, 5(1), 1–167. https://doi.org/10.2200/S00416ED1V01Y201204HLT016
Pang, B., Lee, L., & Vaithyanathan, S. (2002). Thumbs up? Sentiment classification using machine learning techniques. Proceedings of EMNLP 2002, 79–86. https://doi.org/10.3115/1118693.1118704
Joachims, T. (1998). Text categorization with support vector machines: Learning with many relevant features. ECML 1998, LNCS 1398, 137–142. https://doi.org/10.1007/BFb0026683
Wolf, T., et al. (2020). Transformers: State-of-the-art natural language processing. Proceedings of EMNLP 2020: System Demonstrations, 38–45. https://doi.org/10.18653/v1/2020.emnlp-demos.6
Sokolova, M., & Lapalme, G. (2009). A systematic analysis of performance measures for classification tasks. Information Processing & Management, 45(4), 427–437. https://doi.org/10.1016/j.ipm.2009.03.002
Sun, C., Qiu, X., Xu, Y., & Huang, X. (2019). How to fine-tune BERT for text classification? CCL 2019, LNCS 11856, 194–206. https://doi.org/10.1007/978-3-030-32381-3_16
Loshchilov, I., & Hutter, F. (2019). Decoupled weight decay regularization. ICLR 2019.
Manning, C. D., Raghavan, P., & Schütze, H. (2008). Introduction to information retrieval. Cambridge University Press.
Medhat, W., Hassan, A., & Korashy, H. (2014). Sentiment analysis algorithms and applications: A survey. Ain Shams Engineering Journal, 5(4), 1093–1113. https://doi.org/10.1016/j.asej.2014.04.011
Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. Journal of Artificial Intelligence Research, 16, 321–357. https://doi.org/10.1613/jair.953
Asosiasi Penyelenggara Jasa Internet Indonesia. (2024). Survei penetrasi internet Indonesia 2024. APJII.
