from django.contrib import admin
from django.utils.html import format_html
from .models import (
    SiteSetting,
    HeroSection,
    HostingPackage,
    TestingFeature,
    WhyUsFeature,
    OrderStep,
    Testimonial,
    FAQItem
)

# Admin Site Branding
admin.site.site_header = "TugasAkhirHost Administration"
admin.site.site_title = "TugasAkhirHost Admin"
admin.site.index_title = "Site Administration & Customization"


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Identitas Brand & Header", {
            "fields": ("site_title", "tagline", "logo_image", "logo_icon", "meta_description"),
            "description": "Atur nama startup, logo (upload logo gambar kustom atau gunakan emoji/icon bawaan), dan deskripsi website yang tampil kepada pengunjung."
        }),
        ("Banner Promo Berjalan (Ticker)", {
            "fields": ("show_announcement_bar", "announcement_badge", "announcement_text"),
            "description": "Pengumuman bergerak di bagian paling atas halaman."
        }),
        ("Integrasi WhatsApp & Pemesanan", {
            "fields": (
                "whatsapp_number",
                "whatsapp_button_text",
                "whatsapp_default_message",
                "whatsapp_consult_message"
            ),
            "description": "PENGATURAN WHATSAPP: Masukkan nomor tujuan order (format 628xxx). Pengunjung yang mengklik tombol order/konsultasi akan otomatis membuka WhatsApp dengan format pesan yang telah ditentukan."
        }),
        ("Palet Warna & Tema Neo-Brutalism (Dapat Diubah Kapan Saja!)", {
            "fields": (
                ("color_primary", "color_secondary"),
                ("color_accent", "color_purple"),
                ("color_green", "color_bg"),
                ("color_card", "color_text"),
                ("color_border", "border_width", "shadow_offset"),
            ),
            "description": "Ubah warna desain Neo-Brutalism secara dinamis! Masukkan kode warna HEX (misal: #FFE500 untuk kuning, #00F0FF untuk cyan, #FF6B8B untuk pink)."
        }),
        ("Kontak & Media Sosial", {
            "fields": ("email", "instagram_url", "github_url", "telegram_url", "footer_text"),
        }),
    )

    def has_add_permission(self, request):
        # Mencegah duplikasi settings jika sudah ada 1
        if SiteSetting.objects.exists():
            return False
        return True


@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Teks Utama Hero", {
            "fields": ("badge_text", "headline", "subheadline"),
        }),
        ("Tombol Call-To-Action (CTA)", {
            "fields": (
                ("cta_primary_text", "cta_primary_link"),
                ("cta_secondary_text", "cta_secondary_link"),
            )
        }),
        ("Statistik Mahasiswa (Highlight)", {
            "fields": (
                ("stat_1_number", "stat_1_label"),
                ("stat_2_number", "stat_2_label"),
                ("stat_3_number", "stat_3_label"),
            ),
            "description": "Statistik terbukti yang meningkatkan kepercayaan calon pelanggan mahasiswa."
        }),
    )

    def has_add_permission(self, request):
        if HeroSection.objects.exists():
            return False
        return True


@admin.register(HostingPackage)
class HostingPackageAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'price_display',
        'period_display',
        'tag_badge_display',
        'color_badge',
        'is_featured',
        'order',
        'is_active'
    )
    list_editable = ('order', 'is_active', 'is_featured')
    list_filter = ('is_active', 'is_featured', 'card_color')
    search_fields = ('name', 'description', 'supported_tech')

    fieldsets = (
        ("Informasi Paket", {
            "fields": ("name", "tag_badge", "is_featured", "is_active", "order")
        }),
        ("Harga & Periode", {
            "fields": (("price_display", "period_display"), "original_price"),
            "description": "Kolom 'Harga coret (opsional)' boleh dikosongkan jika tidak ingin menampilkan harga coret diskon."
        }),
        ("Deskripsi & Highlight", {
            "fields": (
                "description",
                "database_highlight",
                "subdomain_highlight",
                "tester_bonus_highlight",
                "supported_tech"
            ),
            "description": "Highlight utama yang akan ditampilkan paling atas kartu paket."
        }),
        ("Daftar Fitur Lengkap", {
            "fields": ("features_list",),
            "description": "Tulis tiap fitur checklist dalam 1 baris baru."
        }),
        ("Kustomisasi Tampilan & WhatsApp", {
            "fields": ("card_color", "custom_whatsapp_message"),
            "description": "Pilih warna kartu. custom_whatsapp_message opsional jika ingin pesan WA khusus untuk paket ini."
        }),
    )

    def tag_badge_display(self, obj):
        if obj.tag_badge:
            return format_html('<span style="background:#FFE500; border:2px solid #000; padding:2px 6px; font-weight:bold; border-radius:4px;">{}</span>', obj.tag_badge)
        return "-"
    tag_badge_display.short_description = "Badge Promo"

    def color_badge(self, obj):
        colors = {
            'primary': '#FFE500',
            'secondary': '#00F0FF',
            'accent': '#FF6B8B',
            'purple': '#A388EE',
            'green': '#54E38E',
            'white': '#EEEEEE'
        }
        hex_color = colors.get(obj.card_color, '#EEEEEE')
        return format_html(
            '<span style="background:{}; border:1px solid #000; padding:2px 8px; font-weight:bold; border-radius:3px;">{}</span>',
            hex_color,
            obj.get_card_color_display()
        )
    color_badge.short_description = "Warna Kartu"


@admin.register(TestingFeature)
class TestingFeatureAdmin(admin.ModelAdmin):
    list_display = ('icon_emoji', 'title', 'tag_badge', 'card_color', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'card_color')
    search_fields = ('title', 'description', 'deliverables')

    fieldsets = (
        ("Info Layanan Pengujian Proyek", {
            "fields": ("title", "tag_badge", "icon_emoji", "description")
        }),
        ("Deliverables / Hasil yang Diterima Mahasiswa", {
            "fields": ("deliverables",),
            "description": "Tuliskan hasil konkret (misal: skor SUS, spreadsheet, laporan bab 4) per baris baru."
        }),
        ("Tampilan", {
            "fields": ("card_color", "order", "is_active")
        })
    )


@admin.register(WhyUsFeature)
class WhyUsFeatureAdmin(admin.ModelAdmin):
    list_display = ('icon_emoji', 'title', 'card_color', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'card_color')
    search_fields = ('title', 'description')


@admin.register(OrderStep)
class OrderStepAdmin(admin.ModelAdmin):
    list_display = ('step_number', 'title', 'image_preview', 'badge_color_display', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'badge_color')
    search_fields = ('title', 'description')

    fieldsets = (
        ("Informasi Langkah", {
            "fields": ("step_number", "title", "description", "order", "is_active")
        }),
        ("Media Gambar & Tampilan", {
            "fields": ("image", "badge_color"),
            "description": "Upload gambar, mockup, screenshot, atau ilustrasi untuk ditampilkan di kartu langkah ini (Opsional)."
        })
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 38px; border-radius: 4px; border: 1.5px solid #000;" />', obj.image.url)
        return "-"
    image_preview.short_description = "Preview Gambar"

    def badge_color_display(self, obj):
        colors = {
            'primary': '#FFE500',
            'secondary': '#00F0FF',
            'accent': '#FF6B8B',
            'purple': '#A388EE',
            'green': '#54E38E',
            'white': '#FFFFFF'
        }
        hex_color = colors.get(obj.badge_color, '#FFE500')
        return format_html(
            '<span style="background:{}; border:1px solid #000; padding:2px 8px; font-weight:bold; border-radius:3px;">{}</span>',
            hex_color,
            obj.get_badge_color_display()
        )
    badge_color_display.short_description = "Warna Nomor"


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'university', 'project_title', 'grade_badge', 'rating_stars', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'rating')
    search_fields = ('student_name', 'university', 'project_title', 'quote')

    def rating_stars(self, obj):
        return "⭐" * obj.rating
    rating_stars.short_description = "Rating"


@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('question', 'answer')
    list_filter = ('is_active',)
