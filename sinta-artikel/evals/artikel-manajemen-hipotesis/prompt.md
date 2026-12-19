---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Saya butuh artikel jurnal manajemen SDM (target jurnal SINTA 2, gaya Jurnal Ilmu Manajemen Unesa) dari hasil penelitian skripsi saya. Judul kerja: pengaruh work-life balance terhadap turnover intention dengan kepuasan kerja sebagai variabel mediasi pada karyawan Gen Z di perusahaan rintisan (startup) X di Surabaya. Tolong tulis lengkap dan simpan ke artikel_manajemen.md.

Data penelitian:
- Turnover karyawan perusahaan: 27% (2023), 34% (2024), menurut data HR perusahaan; 61% karyawan berusia 20–28 tahun
- Kuantitatif, survei, kuesioner skala Likert 1–5 disebar Februari–Maret 2025
- Populasi 214 karyawan tetap kelahiran 1997–2004; sampel 152 (rumus Slovin, e = 5%), proportionate random sampling per divisi
- Indikator: WLB 9 item (Fisher et al.), kepuasan kerja 8 item, turnover intention 5 item
- Analisis SEM-PLS, SmartPLS 4, bootstrapping 5.000 subsampel
- Outer model: semua loading > 0,70; AVE WLB 0,62, KK 0,66, TI 0,71; composite reliability 0,89–0,92; HTMT semua < 0,85
- R² kepuasan kerja 0,41; R² turnover intention 0,53
- H1 WLB → turnover intention: β = -0,284, t = 3,412, p = 0,001 (diterima)
- H2 WLB → kepuasan kerja: β = 0,641, t = 11,207, p < 0,001 (diterima)
- H3 kepuasan kerja → turnover intention: β = -0,512, t = 6,083, p < 0,001 (diterima)
- H4 WLB → kepuasan kerja → turnover intention (efek tidak langsung): β = -0,328, t = 5,214, p < 0,001 (diterima, mediasi parsial)
- Indikator WLB dengan rata-rata terendah: "pekerjaan menyita waktu pribadi saya" (2,71)

Referensi yang boleh dipakai (semua sudah saya cek):
Bakker, A. B., & Demerouti, E. (2017). Job demands–resources theory: Taking stock and looking forward. Journal of Occupational Health Psychology, 22(3), 273–285. https://doi.org/10.1037/ocp0000056
Hair, J. F., Risher, J. J., Sarstedt, M., & Ringle, C. M. (2019). When to use and how to report the results of PLS-SEM. European Business Review, 31(1), 2–24. https://doi.org/10.1108/EBR-11-2018-0203
Hair, J. F., Hult, G. T. M., Ringle, C. M., & Sarstedt, M. (2022). A primer on partial least squares structural equation modeling (PLS-SEM) (3rd ed.). SAGE.
Henseler, J., Ringle, C. M., & Sarstedt, M. (2015). A new criterion for assessing discriminant validity in variance-based structural equation modeling. Journal of the Academy of Marketing Science, 43(1), 115–135. https://doi.org/10.1007/s11747-014-0403-8
Fornell, C., & Larcker, D. F. (1981). Evaluating structural equation models with unobservable variables and measurement error. Journal of Marketing Research, 18(1), 39–50. https://doi.org/10.1177/002224378101800104
Mobley, W. H. (1977). Intermediate linkages in the relationship between job satisfaction and employee turnover. Journal of Applied Psychology, 62(2), 237–240. https://doi.org/10.1037/0021-9010.62.2.237
Greenhaus, J. H., Collins, K. M., & Shaw, J. D. (2003). The relation between work–family balance and quality of life. Journal of Vocational Behavior, 63(3), 510–531. https://doi.org/10.1016/S0001-8791(02)00042-8
Locke, E. A. (1976). The nature and causes of job satisfaction. Dalam M. D. Dunnette (Ed.), Handbook of industrial and organizational psychology (hlm. 1297–1349). Rand McNally.
Tett, R. P., & Meyer, J. P. (1993). Job satisfaction, organizational commitment, turnover intention, and turnover: Path analyses based on meta-analytic findings. Personnel Psychology, 46(2), 259–293. https://doi.org/10.1111/j.1744-6570.1993.tb00874.x
Griffeth, R. W., Hom, P. W., & Gaertner, S. (2000). A meta-analysis of antecedents and correlates of employee turnover. Journal of Management, 26(3), 463–488. https://doi.org/10.1177/014920630002600305
Hobfoll, S. E. (1989). Conservation of resources: A new attempt at conceptualizing stress. American Psychologist, 44(3), 513–524. https://doi.org/10.1037/0003-066X.44.3.513
Podsakoff, P. M., MacKenzie, S. B., Lee, J.-Y., & Podsakoff, N. P. (2003). Common method biases in behavioral research: A critical review of the literature and recommended remedies. Journal of Applied Psychology, 88(5), 879–903. https://doi.org/10.1037/0021-9010.88.5.879
Haar, J. M., Russo, M., Suñe, A., & Ollier-Malaterre, A. (2014). Outcomes of work–life balance on job satisfaction, life satisfaction and mental health: A study across seven cultures. Journal of Vocational Behavior, 85(3), 361–373. https://doi.org/10.1016/j.jvb.2014.08.010
Kossek, E. E., & Ozeki, C. (1998). Work–family conflict, policies, and the job–life satisfaction relationship: A review and directions for organizational behavior–human resources research. Journal of Applied Psychology, 83(2), 139–149. https://doi.org/10.1037/0021-9010.83.2.139
Zhao, X., Lynch, J. G., & Chen, Q. (2010). Reconsidering Baron and Kenny: Myths and truths about mediation analysis. Journal of Consumer Research, 37(2), 197–206. https://doi.org/10.1086/651257
Fisher, G. G., Bulger, C. A., & Smith, C. S. (2009). Beyond work and family: A measure of work/nonwork interference and enhancement. Journal of Occupational Health Psychology, 14(4), 441–456. https://doi.org/10.1037/a0016737
