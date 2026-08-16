from django.core.management.base import BaseCommand
from website.models import (
    SiteSetting,
    HeroSection,
    HostingPackage,
    TestingFeature,
    WhyUsFeature,
    OrderStep,
    Testimonial,
    FAQItem
)

class Command(BaseCommand):
    help = "Seed initial data for TugasAkhirHost Neo-Brutalism student hosting & testing landing page"

    def handle(self, *args, **kwargs):
        self.stdout.write("Menyiapkan data awal TugasAkhirHost...")

        # 1. SiteSetting
        setting, created = SiteSetting.objects.get_or_create(id=1)
        setting.site_title = "TugasAkhirHost"
        setting.tagline = "Hosting Murah Mahasiswa untuk Tugas Akhir, Lomba & Skripsi + Bonus Tester"
        setting.meta_description = "Layanan web hosting terjangkau khusus mahasiswa untuk Tugas Akhir, Lomba/Hackathon, Skripsi, dan Website Portfolio. Dilengkapi bonus layanan kuesioner SUS dan user testing."
        setting.logo_icon = "⚡"
        setting.show_announcement_bar = True
        setting.announcement_badge = "🔥 PROMO MAHASISWA"
        setting.announcement_text = "Hosting Murah untuk Tugas Akhir, Lomba & Skripsi + Free Subdomain .tugasakhir.id + Bonus Responden SUS!"
        setting.whatsapp_number = "6281234567890"
        setting.whatsapp_button_text = "Chat WhatsApp 💬"
        setting.whatsapp_default_message = (
            "Halo TugasAkhirHost! 👋\n"
            "Saya mahasiswa ingin pesan paket hosting: *{package_name}* ({package_price}).\n\n"
            "Nama: \n"
            "Kampus / Jurusan: \n"
            "Keperluan (Tugas Akhir / Lomba / Skripsi / Website): \n"
            "Stack Proyek (Laravel/Node/Python/dll): \n"
            "Kebutuhan Bonus Tester (SUS/User Testing): \n\n"
            "Mohon info detail pembayaran dan cara aktivasinya ya. Terima kasih! 🚀"
        )
        setting.whatsapp_consult_message = (
            "Halo TugasAkhirHost! 👋\n"
            "Saya mahasiswa mau tanya-tanya dan konsultasi hosting + layanan tester untuk keperluan Tugas Akhir / Lomba / Skripsi saya."
        )
        setting.email = "halo@tugasakhirhost.id"
        setting.instagram_url = "https://instagram.com/tugasakhirhost"
        setting.github_url = "https://github.com/tugasakhirhost"
        setting.footer_text = "© 2026 HosTest. Solusi hosting ramah from Mahasiswa to Mahasiswa"
        
        # Neo-brutalist theme colors
        setting.color_primary = "#FFE500"
        setting.color_secondary = "#00F0FF"
        setting.color_accent = "#FF6B8B"
        setting.color_purple = "#A388EE"
        setting.color_green = "#54E38E"
        setting.color_bg = "#FFFDF8"
        setting.color_card = "#FFFFFF"
        setting.color_text = "#121212"
        setting.color_border = "#121212"
        setting.border_width = "3.5px"
        setting.shadow_offset = "5px"
        setting.save()

        # 2. HeroSection
        hero, _ = HeroSection.objects.get_or_create(id=1)
        hero.badge_text = "🚀 HOSTING MAHASISWA NO. 1 + BONUS JASA TESTER"
        hero.headline = "Hosting Murah Anti-Down untuk Tugas Akhir, Lomba & Skripsi!"
        hero.subheadline = (
            "Solusi hosting terjangkau khusus mahasiswa untuk Tugas Akhir, Lomba/Hackathon, Skripsi, maupun Website Portfolio. "
            "Deploy proyek kuliahmu dalam hitungan menit dan dapatkan bonus bantuan kuesioner usability (SUS) serta user testing gratis!"
        )
        hero.cta_primary_text = "Lihat Paket Hosting 🔥"
        hero.cta_primary_link = "#paket"
        hero.cta_secondary_text = "Layanan Tester SUS 🧪"
        hero.cta_secondary_link = "#tester"
        hero.stat_1_number = "99.9%"
        hero.stat_1_label = "Uptime Aman Pas Demo TA"
        hero.stat_2_number = "1.500+"
        hero.stat_2_label = "Proyek Mahasiswa Berhasil Deploy"
        hero.stat_3_number = "Rp 19rb"
        hero.stat_3_label = "Harga Mulai / Bulan"
        hero.save()

        # 3. HostingPackage
        HostingPackage.objects.all().delete()

        p1 = HostingPackage.objects.create(
            name="Paket Mahasiswa (Website & Mini Project)",
            tag_badge="HEMAT MAKSIMAL 💡",
            price_display="Rp 19.000",
            period_display="/ bulan",
            original_price="Rp 35.000",
            description="Pilihan tepat untuk website portfolio, tugas mata kuliah, mini project, atau demo tahap awal Tugas Akhir.",
            storage_highlight="3 GB NVMe Ultra SSD",
            database_highlight="1 Database MySQL / PostgreSQL",
            subdomain_highlight="Free Subdomain .tugasakhir.id & SSL",
            tester_bonus_highlight="✨ Bonus Bantuan 10 Responden Kuesioner SUS",
            supported_tech="PHP Native, CodeIgniter, Node.js, Express, HTML/CSS/JS",
            features_list=(
                "Auto Deploy via Git / GitHub\n"
                "Gratis Sertifikat SSL Let's Encrypt\n"
                "Akses phpMyAdmin & Web File Manager\n"
                "Garansi Server Bebas Down Saat Presentasi\n"
                "Panduan Deploy Step-by-Step Pemula"
            ),
            card_color="white",
            is_featured=False,
            order=1,
            is_active=True
        )

        p2 = HostingPackage.objects.create(
            name="Paket Tugas Akhir & Lomba Ready",
            tag_badge="PALING POPULER 🔥",
            price_display="Rp 39.000",
            period_display="/ bulan",
            original_price="Rp 75.000",
            description="Pilihan utama untuk Tugas Akhir, Proyek Lomba/Hackathon, dan Skripsi fullstack yang butuh database kencang dan anti-lag.",
            storage_highlight="8 GB NVMe Ultra Fast SSD",
            database_highlight="Unlimited Database MySQL & PostgreSQL",
            subdomain_highlight="Free Subdomain + Support Custom Domain (.id/.com)",
            tester_bonus_highlight="✨ Bonus Bantuan 25+ Responden SUS & User Testing",
            supported_tech="Laravel, Node.js, Python (Django/Flask), Go, React, Vue",
            features_list=(
                "Unlimited Bandwidth Kuota Gede\n"
                "Auto Deploy Webhook GitHub / GitLab\n"
                "Redis Cache & Background Worker Support\n"
                "Backup Otomatis Harian\n"
                "Prioritas Fast-Response Saat Hari H Demo TA/Lomba\n"
                "Laporan Rekap Skor SUS Otomatis Format Excel"
            ),
            card_color="primary",
            is_featured=True,
            order=2,
            is_active=True
        )

        p3 = HostingPackage.objects.create(
            name="Paket Full Semester (TA & Skripsi Priority)",
            tag_badge="FULL 1 SEMESTER 🎓",
            price_display="Rp 79.000",
            period_display="/ semester (6 bulan)",
            original_price="Rp 150.000",
            description="Solusi all-in-one aktif 6 bulan penuh sampai wisuda! Resource dedicated anti-lag plus bantuan pengujian intensif.",
            storage_highlight="20 GB NVMe Dedicated SSD",
            database_highlight="Full Dedicated High RAM Database",
            subdomain_highlight="Free Custom Domain .my.id / Subdomain Aktif 6 Bulan",
            tester_bonus_highlight="✨ Bonus Bantuan 40+ Responden SUS + Rekap Analisis Bab 4",
            supported_tech="Fullstack All Frameworks, Docker Containers, AI/ML APIs",
            features_list=(
                "Masa Aktif 6 Bulan Penuh Sampai Wisuda\n"
                "Dedicated CPU & RAM Anti-Lag Pas Demo\n"
                "Bantuan Migrasi & Setup Langsung dari Tim Teknis\n"
                "Simulasi Uji Coba Beban (Load Testing) Gratis\n"
                "Garansi 100% Uptime Selama Sesi Demo Tugas Akhir\n"
                "Konsultasi Teknis Error/Bug Deployment Gratis"
            ),
            card_color="secondary",
            is_featured=False,
            order=3,
            is_active=True
        )

        # 4. TestingFeature (Layanan Pengujian Proyek Khusus Mahasiswa)
        TestingFeature.objects.all().delete()

        tf1 = TestingFeature.objects.create(
            title="Kuesioner Usability & Skala SUS (System Usability Scale)",
            tag_badge="BONUS SPESIAL TUGAS AKHIR 📊",
            icon_emoji="📊",
            description=(
                "Sering pusing nyari responden mahasiswa buat ngisi kuesioner pengujian aplikasi untuk laporan Tugas Akhir & Skripsimu? "
                "Kami bantu sebar kuesioner terstandar SUS (10 butir pertanyaan baku) ke mahasiswa aktif sesuai kriteria target user aplikasimu."
            ),
            deliverables=(
                "Penyebaran kuesioner terverifikasi ke mahasiswa aktif\n"
                "Perhitungan otomatis skor SUS (Skala 0-100, Grade Scale, & Adjective Rating)\n"
                "Data mentah spreadsheet rapi (.xlsx / Google Sheets)\n"
                "Grafik visualisasi data & kesimpulan siap lampiran laporan TA"
            ),
            card_color="primary",
            order=1,
            is_active=True
        )

        tf2 = TestingFeature.objects.create(
            title="User Testing & Pengujian Skenario Aplikasi",
            tag_badge="EVALUASI FITUR & UX 👥",
            icon_emoji="🎯",
            description=(
                "Dapatkan masukan nyata dari sesama mahasiswa yang mencoba langsung alur navigasi, input formulir, dan fitur aplikasi Tugas Akhir, Lomba, atau Website-mu sebelum dinilai oleh dosen/juri."
            ),
            deliverables=(
                "Pengujian alur fitur aplikasi berdasarkan skenario uji (Test Scenario)\n"
                "Temuan kendala UI/UX atau bug validasi sebelum presentasi\n"
                "Feedback kualitatif kenyamanan dan kemudahan pengguna\n"
                "Dokumentasi bukti pengujian untuk kelengkapan laporan"
            ),
            card_color="green",
            order=2,
            is_active=True
        )

        # 5. WhyUsFeature
        WhyUsFeature.objects.all().delete()

        w1 = WhyUsFeature.objects.create(
            title="Garansi Anti-Down Pas Demo Dosen & Juri",
            description="Server dioptimasi khusus untuk demo Tugas Akhir, Skripsi, dan Lomba. Gak ada lagi momen panik server down atau 502 Bad Gateway saat kamu live demo.",
            icon_emoji="🛡️",
            card_color="accent",
            order=1,
            is_active=True
        )
        w2 = WhyUsFeature.objects.create(
            title="Setup Cepat 3 Menit Tanpa Ribet Sysadmin",
            description="Tinggal hubungkan repo GitHub atau upload file proyek. Konfigurasi database, environment variable, dan SSL otomatis terpasang dalam hitungan menit.",
            icon_emoji="⚡",
            card_color="purple",
            order=2,
            is_active=True
        )
        w3 = WhyUsFeature.objects.create(
            title="Harga Mahasiswa & Bayar Mudah via QRIS",
            description="Gak perlu kartu kredit atau biaya tagihan luar negeri yang membengkak. Bayar mudah pakai QRIS, DANA, GoPay, ShopeePay, atau Transfer Bank lokal.",
            icon_emoji="💰",
            card_color="primary",
            order=3,
            is_active=True
        )
        w4 = WhyUsFeature.objects.create(
            title="Support Ramah Sesama Mahasiswa IT",
            description="Bingung error config database, path routing, atau deployment framework? Tim support kami paham stack mahasiswa dan siap bantu langsung via WhatsApp.",
            icon_emoji="💬",
            card_color="secondary",
            order=4,
            is_active=True
        )

        # 5.5 OrderStep (3 Langkah Dari Order Sampai Server Aktif)
        OrderStep.objects.all().delete()

        s1 = OrderStep.objects.create(
            step_number=1,
            title="Pilih Paket & Chat WhatsApp",
            description="Pilih paket hosting yang sesuai dengan kebutuhan proyek Tugas Akhir, Lomba, atau Skripsimu, lalu klik tombol order untuk terhubung ke admin via WhatsApp.",
            badge_color="primary",
            order=1,
            is_active=True
        )
        s2 = OrderStep.objects.create(
            step_number=2,
            title="Bayar Mudah via QRIS / Bank",
            description="Selesaikan pembayaran dengan scan QRIS (GoPay, OVO, Dana, ShopeePay) atau transfer bank lokal dengan nominal yang tertera.",
            badge_color="secondary",
            order=2,
            is_active=True
        )
        s3 = OrderStep.objects.create(
            step_number=3,
            title="Aktivasi Instan & Bantuan Tester",
            description="Akun cPanel dan subdomain langsung aktif dalam 3 menit! Tim kami juga langsung menjadwalkan bantuan pengujian kuesioner SUS untuk aplikasimu.",
            badge_color="green",
            order=3,
            is_active=True
        )

        # 6. Testimonial
        Testimonial.objects.all().delete()

        t1 = Testimonial.objects.create(
            student_name="Rian Aditya",
            university="Teknik Informatika - Univ. Indonesia (UI)",
            project_title="Tugas Akhir: E-Ticketing Wisata (Laravel 11 + MySQL)",
            quote="Pas hari H demo Tugas Akhir alhamdulillah lancar jaya di depan dosen penguji! Bonus bantuan 25 responden SUS juga nyelamatin bab pengujian laporan TA saya yang mepet deadline.",
            grade_badge="🎓 Nilai A (Tugas Akhir)",
            rating=5,
            avatar_emoji="👨‍💻",
            card_color="white",
            order=1,
            is_active=True
        )
        t2 = Testimonial.objects.create(
            student_name="Nabila Putri & Tim",
            university="Sistem Informasi - Telkom University",
            project_title="Lomba Hackathon Nasional: Aplikasi Mental Health (React + Node.js)",
            quote="Kami pakai hosting ini buat prototype lomba hackathon dan lanjut untuk Tugas Akhir. Setup super cepat, gak pernah down pas juri uji coba, dan kami berhasil bawa pulang Juara 2!",
            grade_badge="🏆 Juara 2 Lomba Nasional",
            rating=5,
            avatar_emoji="👩‍💻",
            card_color="white",
            order=2,
            is_active=True
        )
        t3 = Testimonial.objects.create(
            student_name="Fikri Ramadhan",
            university="Ilmu Komputer - Univ. Gadjah Mada (UGM)",
            project_title="Skripsi: Klasifikasi Citra Medis (Django + Flask API)",
            quote="Deployment Django dan PostgreSQL super gampang. Admin WhatsApp-nya juga responsif banget pas aku tanya setting env variable malam-malam sebelum gladi bersih presentasi.",
            grade_badge="🎓 Nilai A (Lulus)",
            rating=5,
            avatar_emoji="👨‍🎓",
            card_color="white",
            order=3,
            is_active=True
        )

        # 7. FAQItem
        FAQItem.objects.all().delete()

        f1 = FAQItem.objects.create(
            question="Bagaimana cara memesan paket hosting?",
            answer="Cukup pilih paket yang kamu inginkan, lalu klik tombol 'Pesan via WhatsApp'. Kamu akan langsung terhubung ke admin TugasAkhirHost via WhatsApp dengan format pesan otomatis. Admin akan memberikan instruksi pembayaran via QRIS/Transfer dan akun hostingmu akan langsung aktif dalam 5 menit.",
            order=1,
            is_active=True
        )
        f2 = FAQItem.objects.create(
            question="Apakah bisa untuk keperluan Tugas Akhir, Lomba, Skripsi, atau Website Portfolio?",
            answer="Sangat bisa! Layanan kami dirancang fleksibel untuk segala kebutuhan mahasiswa: mulai dari Tugas Akhir (TA / Capstone), Proyek Lomba / Hackathon, Skripsi, hingga Website Portfolio pribadi.",
            order=2,
            is_active=True
        )
        f3 = FAQItem.objects.create(
            question="Apakah benar sudah termasuk bonus bantuan pencarian tester & kuesioner SUS?",
            answer="Ya, 100% benar! Setiap paket hosting sudah mendapatkan kuota bantuan penyebaran kuesioner SUS (System Usability Scale) atau User Testing ke responden mahasiswa aktif. Kamu akan menerima data spreadsheet dan skor kalkulasi SUS yang siap dimasukkan ke naskah laporan Tugas Akhir atau Skripsimu.",
            order=3,
            is_active=True
        )
        f4 = FAQItem.objects.create(
            question="Framework dan bahasa pemrograman apa saja yang didukung?",
            answer="Kami mendukung hampir semua stack favorit mahasiswa: PHP (Native, Laravel, CodeIgniter), JavaScript/Node.js (Express, Nest, Next.js), Python (Django, Flask, FastAPI), Go, dan frontend (React, Vue, Tailwind, Bootstrap). Database MySQL, MariaDB, dan PostgreSQL sudah tersedia.",
            order=4,
            is_active=True
        )
        f5 = FAQItem.objects.create(
            question="Bisa menggunakan domain sendiri atau subdomain gratis?",
            answer="Bisa keduanya! Kamu mendapatkan gratis subdomain (contoh: proyekmu.tugasakhir.id) yang langsung terpasang SSL HTTPS. Jika kamu punya custom domain sendiri (seperti .com, .id, atau .my.id), kamu bisa menghubungkannya dengan mudah.",
            order=5,
            is_active=True
        )

        self.stdout.write(self.style.SUCCESS("Berhasil mengisi sample data awal TugasAkhirHost!"))
