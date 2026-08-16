from django.shortcuts import render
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

def index_view(request):
    setting = SiteSetting.objects.first()
    if not setting:
        setting = SiteSetting.objects.create()

    hero = HeroSection.objects.first()
    if not hero:
        hero = HeroSection.objects.create()

    packages = HostingPackage.objects.filter(is_active=True)
    # Pre-calculate WhatsApp link for each package
    packages_with_links = []
    for pkg in packages:
        packages_with_links.append({
            'obj': pkg,
            'features': pkg.get_features(),
            'wa_link': pkg.get_whatsapp_order_link(setting)
        })

    testing_features = TestingFeature.objects.filter(is_active=True)
    testing_features_with_data = []
    for tf in testing_features:
        testing_features_with_data.append({
            'obj': tf,
            'deliverables': tf.get_deliverables()
        })

    why_us_list = WhyUsFeature.objects.filter(is_active=True)
    order_steps = OrderStep.objects.filter(is_active=True)
    testimonials = Testimonial.objects.filter(is_active=True)
    faqs = FAQItem.objects.filter(is_active=True)

    context = {
        'hero': hero,
        'packages': packages_with_links,
        'testing_features': testing_features_with_data,
        'why_us_list': why_us_list,
        'order_steps': order_steps,
        'testimonials': testimonials,
        'faqs': faqs,
    }
    return render(request, 'index.html', context)
