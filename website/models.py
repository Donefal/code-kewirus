from django.db import models
from django.utils.html import format_html
import urllib.parse


class SiteSetting(models.Model):
    """Pengaturan Umum & Kustomisasi Tampilan Web (Neo-Brutalism)"""
    site_title = models.CharField(
        max_length=100,
        default="TugasAkhirHost",
        help_text="Nama brand atau startup yang muncul di title bar & navbar"
    )
    tagline = models.CharField(
        max_length=255,
        default="Hosting Murah Mahasiswa untuk Tugas Akhir, Lomba & Skripsi + Bonus Tester",
        help_text="Tagline singkat startup"
    )
    meta_description = models.TextField(
        default="Layanan web hosting terjangkau khusus mahasiswa untuk Tugas Akhir, Lomba/Hackathon, Skripsi, dan Website Portfolio. Dilengkapi bonus layanan kuesioner SUS dan user testing.",
        help_text="Deskripsi SEO untuk Google search"
    )
    logo_icon = models.CharField(
        max_length=20,
        default="⚡",
        help_text="Emoji atau teks icon default untuk logo (misal: ⚡, 🚀, 🎓, 💻)"
    )
    logo_image = models.ImageField(
        upload_to='logos/',
        blank=True,
        null=True,
        help_text="Upload logo gambar sendiri (PNG, JPG, SVG, WebP). Jika diunggah, gambar ini akan digunakan sebagai logo."
    )
    
    # Pengumuman / Marquee Banner
    show_announcement_bar = models.BooleanField(
        default=True,
        help_text="Tampilkan running banner / ticker promo di bagian paling atas"
    )
    announcement_badge = models.CharField(
        max_length=50,
        default="🔥 PROMO TUGAS AKHIR",
        help_text="Teks label pada badge banner"
    )
    announcement_text = models.CharField(
        max_length=255,
        default="Diskon Khusus Mahasiswa untuk Tugas Akhir, Lomba & Skripsi + Bonus Responden Kuesioner SUS!",
        help_text="Teks berjalan / running ticker"
    )

    # WhatsApp & Kontak Order
    whatsapp_number = models.CharField(
        max_length=30,
        default="6281234567890",
        help_text="Nomor WhatsApp aktif untuk menerima pesanan (format internasional tanpa +, misal: 6281234567890)"
    )
    whatsapp_button_text = models.CharField(
        max_length=100,
        default="Chat WhatsApp 💬",
        help_text="Teks tombol WhatsApp di navigasi & floating button"
    )
    whatsapp_default_message = models.TextField(
        default="Halo TugasAkhirHost! 👋\nSaya mahasiswa ingin pesan paket hosting: *{package_name}* ({package_price}).\n\nNama: \nKampus: \nKeperluan (Tugas Akhir / Lomba / Skripsi / Website): \nStack Proyek (Laravel/Node/Python/dll): \n\nMohon info detail dan cara aktivasinya ya. Terima kasih! 🚀",
        help_text="Template pesan WhatsApp ketika klik Order. Gunakan placeholder {package_name} dan {package_price}."
    )
    whatsapp_consult_message = models.TextField(
        default="Halo TugasAkhirHost! 👋\nSaya mahasiswa mau tanya-tanya & konsultasi hosting untuk keperluan Tugas Akhir / Lomba / Skripsi saya.",
        help_text="Template pesan WhatsApp untuk tombol konsultasi umum."
    )
    email = models.EmailField(
        default="halo@tugasakhirhost.id",
        help_text="Email resmi untuk kontak"
    )
    instagram_url = models.URLField(blank=True, default="https://instagram.com/tugasakhirhost")
    github_url = models.URLField(blank=True, default="https://github.com/tugasakhirhost")
    telegram_url = models.URLField(blank=True, default="")
    footer_text = models.CharField(
        max_length=255,
        default="© 2026 HosTest. Solusi hosting ramah from Mahasiswa to Mahasiswa",
        help_text="Teks hak cipta di bagian footer"
    )

    # KUSTOMISASI WARNA NEO-BRUTALISM (Dapat diubah bebas di Admin!)
    color_primary = models.CharField(
        max_length=20,
        default="#FFE500",
        verbose_name="Warna Utama (Primary / Kuning)",
        help_text="Hex code warna utama neo-brutalist (Default: #FFE500)"
    )
    color_secondary = models.CharField(
        max_length=20,
        default="#00F0FF",
        verbose_name="Warna Sekunder (Cyan / Biru Muda)",
        help_text="Hex code warna sekunder (Default: #00F0FF)"
    )
    color_accent = models.CharField(
        max_length=20,
        default="#FF6B8B",
        verbose_name="Warna Aksen (Pink / Coral)",
        help_text="Hex code warna aksen (Default: #FF6B8B)"
    )
    color_purple = models.CharField(
        max_length=20,
        default="#A388EE",
        verbose_name="Warna Ungu (Lavender)",
        help_text="Hex code warna ungu (Default: #A388EE)"
    )
    color_green = models.CharField(
        max_length=20,
        default="#54E38E",
        verbose_name="Warna Hijau (Mint)",
        help_text="Hex code warna hijau (Default: #54E38E)"
    )
    color_bg = models.CharField(
        max_length=20,
        default="#FFFDF8",
        verbose_name="Warna Background Halaman",
        help_text="Hex code background canvas (Default: #FFFDF8)"
    )
    color_card = models.CharField(
        max_length=20,
        default="#FFFFFF",
        verbose_name="Warna Background Kartu",
        help_text="Hex code kartu konten (Default: #FFFFFF)"
    )
    color_text = models.CharField(
        max_length=20,
        default="#121212",
        verbose_name="Warna Teks",
        help_text="Hex code warna font/teks (Default: #121212)"
    )
    color_border = models.CharField(
        max_length=20,
        default="#121212",
        verbose_name="Warna Border & Shadow",
        help_text="Hex code garis pinggir border & hard shadow (Default: #121212)"
    )
    border_width = models.CharField(
        max_length=10,
        default="3px",
        verbose_name="Ketebalan Border",
        help_text="Contoh: 3px, 4px, atau 2.5px"
    )
    shadow_offset = models.CharField(
        max_length=10,
        default="5px",
        verbose_name="Jarak Drop Shadow Hard",
        help_text="Contoh: 4px, 5px, 6px"
    )

    class Meta:
        verbose_name = "Pengaturan Situs & Warna"
        verbose_name_plural = "Pengaturan Situs & Warna"

    def __str__(self):
        return f"{self.site_title} - Pengaturan Situs"

    def get_whatsapp_consult_url(self):
        """Membuat URL WhatsApp langsung untuk konsultasi umum"""
        clean_number = "".join(filter(str.isdigit, self.whatsapp_number))
        encoded_msg = urllib.parse.quote(self.whatsapp_consult_message)
        return f"https://wa.me/{clean_number}?text={encoded_msg}"

    def get_whatsapp_order_url(self, package_name, package_price):
        """Membuat URL WhatsApp terformat untuk order paket tertentu"""
        clean_number = "".join(filter(str.isdigit, self.whatsapp_number))
        msg = self.whatsapp_default_message.format(
            package_name=package_name,
            package_price=package_price
        )
        encoded_msg = urllib.parse.quote(msg)
        return f"https://wa.me/{clean_number}?text={encoded_msg}"


class HeroSection(models.Model):
    """Section Hero / Banner Utama"""
    badge_text = models.CharField(
        max_length=100,
        default="🚀 HOSTING MAHASISWA NO. 1 + BONUS JASA TESTER",
        help_text="Label badge di atas headline"
    )
    headline = models.CharField(
        max_length=255,
        default="Hosting Murah Anti-Down untuk Tugas Akhir, Lomba & Skripsi!",
        help_text="Judul besar utama di Hero"
    )
    subheadline = models.TextField(
        default="Solusi hosting ramah kantong mahasiswa untuk Tugas Akhir, Lomba/Hackathon, Skripsi, dan Website Portfolio. Lengkap dengan bonus bantuan kuesioner usability (SUS) dan user testing agar demo aplikasimu sukses tanpa kendala server.",
        help_text="Subjudul penjelas di bawah headline"
    )
    cta_primary_text = models.CharField(max_length=100, default="Lihat Paket Hosting 🔥")
    cta_primary_link = models.CharField(max_length=100, default="#paket")
    cta_secondary_text = models.CharField(max_length=100, default="Layanan Tester SUS 🧪")
    cta_secondary_link = models.CharField(max_length=100, default="#tester")

    # Statistik Highlight Mahasiswa
    stat_1_number = models.CharField(max_length=50, default="99.9%")
    stat_1_label = models.CharField(max_length=100, default="Uptime Aman Pas Demo TA")
    stat_2_number = models.CharField(max_length=50, default="1.500+")
    stat_2_label = models.CharField(max_length=100, default="Proyek & TA Berhasil Lulus")
    stat_3_number = models.CharField(max_length=50, default="Rp 19rb")
    stat_3_label = models.CharField(max_length=100, default="Harga Mulai / Bulan")

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Section"

    def __str__(self):
        return f"Hero: {self.headline[:40]}..."


COLOR_THEME_CHOICES = (
    ('primary', 'Kuning (Primary)'),
    ('secondary', 'Cyan (Secondary)'),
    ('accent', 'Pink / Coral (Accent)'),
    ('purple', 'Ungu (Lavender)'),
    ('green', 'Hijau (Mint)'),
    ('white', 'Putih Bersih'),
)


class HostingPackage(models.Model):
    """Daftar Paket Hosting Khusus Mahasiswa"""
    name = models.CharField(max_length=100, help_text="Contoh: Paket Mahasiswa Santai, Paket Skripsi Ready, Paket Sidang Priority")
    tag_badge = models.CharField(max_length=50, blank=True, help_text="Badge khusus, contoh: 'PALING POPULER 🔥', 'HEMAT 50% 💡'")
    price_display = models.CharField(max_length=50, help_text="Contoh: Rp 29.000")
    period_display = models.CharField(max_length=50, default="/ bulan", help_text="Contoh: / bulan, / semester (6 bulan)")
    original_price = models.CharField(max_length=50, blank=True, verbose_name="Harga coret (opsional)", help_text="Kosongkan jika tidak ingin menampilkan harga coret diskon. Contoh isi: Rp 60.000")
    description = models.TextField(help_text="Deskripsi ringkas paket")
    
    # Spesifikasi & Fitur
    storage_highlight = models.CharField(max_length=100, default="5 GB NVMe SSD Super Cepat")
    database_highlight = models.CharField(max_length=100, default="MySQL / PostgreSQL Database")
    subdomain_highlight = models.CharField(max_length=100, default="Free Subdomain .skripsiku.id & SSL")
    tester_bonus_highlight = models.CharField(
        max_length=200,
        default="✨ Bonus Bantuan 15 Responden SUS / Usability Testing",
        help_text="Bonus jasa tester yang disertakan dalam paket ini"
    )
    supported_tech = models.CharField(
        max_length=200,
        default="PHP, Laravel, Node.js, Python Flask/Django, MySQL",
        help_text="Stack teknologi yang didukung"
    )
    
    # Checklist Fitur Tambahan (satu baris per fitur)
    features_list = models.TextField(
        default="Auto Deploy Git / GitHub\nGratis Akun cPanel / Control Panel\nBackup Otomatis Harian\nGaransi Server Bebas Down Saat Sidang\nBantuan Setup & Konfigurasi Gratis",
        help_text="Daftar checklist fitur (pisahkan tiap fitur dengan baris baru)"
    )

    card_color = models.CharField(
        max_length=20,
        choices=COLOR_THEME_CHOICES,
        default='white',
        help_text="Warna latar kartu Neo-Brutalist"
    )
    is_featured = models.BooleanField(
        default=False,
        help_text="Tandai sebagai paket rekomendasi / terlaris (diberi efek visual lebih mencolok)"
    )
    custom_whatsapp_message = models.TextField(
        blank=True,
        help_text="Kosongkan jika ingin menggunakan template pesan WhatsApp bawaan dari Pengaturan Situs"
    )
    order = models.PositiveIntegerField(default=1, help_text="Urutan posisi tampil di web")
    is_active = models.BooleanField(default=True, help_text="Centang untuk menampilkan di website")

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Paket Hosting"
        verbose_name_plural = "Daftar Paket Hosting"

    def __str__(self):
        return f"{self.name} - {self.price_display}{self.period_display}"

    def get_features(self):
        """Mengubah teks multiline menjadi list python"""
        return [f.strip() for f in self.features_list.strip().split('\n') if f.strip()]

    def get_whatsapp_order_link(self, site_setting):
        """Membuat direct link WA untuk paket ini"""
        if not site_setting:
            return "#"
        clean_number = "".join(filter(str.isdigit, site_setting.whatsapp_number))
        if self.custom_whatsapp_message:
            msg = self.custom_whatsapp_message.format(
                package_name=self.name,
                package_price=f"{self.price_display} {self.period_display}".strip()
            )
        else:
            msg = site_setting.whatsapp_default_message.format(
                package_name=self.name,
                package_price=f"{self.price_display} {self.period_display}".strip()
            )
        encoded_msg = urllib.parse.quote(msg)
        return f"https://wa.me/{clean_number}?text={encoded_msg}"


class TestingFeature(models.Model):
    """Showcase Layanan Bonus Tester (Fokus: Kuesioner Usability/SUS & User Testing)"""
    title = models.CharField(max_length=150, help_text="Contoh: Kuesioner Usability & Skor SUS (System Usability Scale)")
    tag_badge = models.CharField(max_length=50, default="BONUS SPESIAL 🎁", help_text="Badge label atas kartu")
    icon_emoji = models.CharField(max_length=20, default="📊", help_text="Icon emoji, contoh: 📊, 👥, 🎯, 🧪")
    description = models.TextField(help_text="Penjelasan bagaimana layanan pengujian ini membantu skripsi/tugas akhir")
    deliverables = models.TextField(
        default="Penyebaran kuesioner ke mahasiswa aktif sesuai kriteria target user\nPerhitungan skor SUS otomatis lengkap dengan grade ranking\nData mentah format spreadsheet (.xlsx / Google Sheets)\nGrafik visualisasi & kesimpulan siap copy-paste ke Bab 4 Skripsi",
        help_text="Hasil/output yang didapatkan mahasiswa (pisahkan dengan baris baru)"
    )
    card_color = models.CharField(
        max_length=20,
        choices=COLOR_THEME_CHOICES,
        default='primary',
        help_text="Warna kartu neo-brutalist"
    )
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Layanan Tester & Usability"
        verbose_name_plural = "Layanan Tester & Usability"

    def __str__(self):
        return self.title

    def get_deliverables(self):
        return [d.strip() for d in self.deliverables.strip().split('\n') if d.strip()]


class WhyUsFeature(models.Model):
    """Keunggulan Khusus untuk Mahasiswa"""
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon_emoji = models.CharField(max_length=20, default="💡")
    card_color = models.CharField(
        max_length=20,
        choices=COLOR_THEME_CHOICES,
        default='white'
    )
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Keunggulan / Kenapa Kami"
        verbose_name_plural = "Daftar Keunggulan"

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    """Testimoni Mahasiswa Lulus"""
    student_name = models.CharField(max_length=100, help_text="Nama mahasiswa")
    university = models.CharField(max_length=150, help_text="Jurusan & Kampus, misal: Teknik Informatika - Univ. Brawijaya")
    project_title = models.CharField(max_length=200, help_text="Judul tugas akhir/skripsi, misal: Aplikasi E-Commerce UMKM (Laravel)")
    quote = models.TextField(help_text="Kesan & pengalaman menggunakan hosting + bonus tester")
    grade_badge = models.CharField(max_length=50, default="🎓 Nilai A (Lulus 2025)", help_text="Badge kelulusan/nilai")
    rating = models.PositiveSmallIntegerField(default=5, help_text="Jumlah bintang (1-5)")
    avatar_emoji = models.CharField(max_length=10, default="👨‍💻", help_text="Avatar emoji, misal: 👨‍🎓, 👩‍💻, 👨‍💻, 🚀")
    card_color = models.CharField(
        max_length=20,
        choices=COLOR_THEME_CHOICES,
        default='white'
    )
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Testimoni Mahasiswa"
        verbose_name_plural = "Testimoni Mahasiswa"

    def __str__(self):
        return f"{self.student_name} - {self.university}"


class OrderStep(models.Model):
    """Langkah-Langkah Pemesanan (3 Langkah Dari Order Sampai Server Aktif)"""
    step_number = models.PositiveSmallIntegerField(
        default=1,
        verbose_name="Nomor Langkah",
        help_text="Nomor urut langkah (1, 2, 3, dst.)"
    )
    title = models.CharField(
        max_length=150,
        verbose_name="Judul Langkah",
        help_text="Contoh: Pilih Paket & Chat WhatsApp"
    )
    description = models.TextField(
        verbose_name="Deskripsi Langkah",
        help_text="Penjelasan ringkas proses pada langkah ini"
    )
    image = models.ImageField(
        upload_to='steps/',
        blank=True,
        null=True,
        verbose_name="Gambar / Screenshot Langkah",
        help_text="Upload gambar, screenshot, mockup, atau ilustrasi untuk langkah ini (Opsional)"
    )
    badge_color = models.CharField(
        max_length=20,
        choices=COLOR_THEME_CHOICES,
        default='primary',
        verbose_name="Warna Nomor",
        help_text="Warna badge nomor langkah"
    )
    order = models.PositiveIntegerField(default=1, verbose_name="Urutan")
    is_active = models.BooleanField(default=True, verbose_name="Aktif Tampil")

    class Meta:
        ordering = ['order', 'step_number', 'id']
        verbose_name = "Langkah Order (3 Langkah)"
        verbose_name_plural = "Daftar Langkah Order (3 Langkah)"

    def __str__(self):
        return f"Langkah {self.step_number}: {self.title}"


class FAQItem(models.Model):
    """Pertanyaan yang Sering Diajukan (FAQ)"""
    question = models.CharField(max_length=255, help_text="Pertanyaan")
    answer = models.TextField(help_text="Jawaban penjelasan")
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "FAQ"
        verbose_name_plural = "Daftar FAQ"

    def __str__(self):
        return self.question
