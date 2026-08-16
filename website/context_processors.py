from .models import SiteSetting

def site_settings(request):
    """Menyediakan data SiteSetting dan warna kustom ke seluruh template Django"""
    setting = SiteSetting.objects.first()
    if not setting:
        # Buat default jika belum ada di database
        setting = SiteSetting.objects.create()
    return {
        'site_setting': setting,
        'wa_consult_url': setting.get_whatsapp_consult_url(),
    }
