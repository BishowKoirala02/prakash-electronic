from django.db import migrations

CONTENT = dict(
    hero="Nepal's Trusted Destination for Quality Electronics & Appliances – Best Prices Guaranteed!",
    intro="Delivering innovation to every Nepali home.",
    new_arrivals_text="Explore the latest in tech and home essentials.",
    hot_deals_text="Don't miss our limited-time offers on top brands.",
    category_text="Quick access to TVs, Refrigerators, Laptops & more.",
    mini_about="Delivering innovation to every Nepali home. We bring you the best electronics and appliances at unbeatable value.",
    offer="Deals & Promotions",
    offer_text="Save more every day with exclusive online discounts, bundle offers, and seasonal deals. Shop smarter with our curated list of promotions and limited-time sales.",
    about="At Prakash Electronic, we're passionate about bringing technology and convenience to your doorstep. Since our inception, we've aimed to make premium electronics and home appliances accessible to every household in Nepal.",
    about_more="With a wide range of products, competitive pricing, and trusted customer service, we strive to deliver the best digital shopping experience. From the latest smart TVs to everyday kitchen appliances, our catalog features top brands and quality you can count on.",
    vision="To become Nepal's most reliable and customer-friendly electronics e-commerce platform.",
    mission="To deliver value through innovation, selection, and service—connecting every home with technology that matters.",
    warranty_text="Most products come with a standard manufacturer warranty. Specific terms are available on each product page.",
    shipping_text="We deliver across Nepal with standard and express delivery options.",
    contact_text="9845030052 / 9860921010 / 9807239566",
    location="Lalitpur, Nepal",
)

INTROS = {
    "Televisions": "Discover a world of immersive entertainment with our range of Smart, LED, and 4K UHD televisions. Whether you're upgrading your living room or building a home theater, we have the perfect screen to match your lifestyle.",
    "Refrigerators": "Keep your food fresh and your kitchen running smoothly with our range of refrigerators for homes of every size.",
    "Washing Machines": "Make laundry day easier with washing machines built for everyday family use.",
    "Kitchen Appliances": "From everyday essentials to time-saving helpers, find appliances that make cooking simpler.",
    "Laptops & Gadgets": "Stay productive and connected with laptops and gadgets for study, work and play.",
    "Air Conditioners": "Stay comfortable all year round with air conditioners for your home or office.",
    "Audio Systems": "Enjoy rich, clear sound with audio systems for music, movies and gatherings.",
}


def load(apps, schema_editor):
    SiteContent = apps.get_model("shop", "SiteContent")
    Category = apps.get_model("shop", "Category")
    obj = SiteContent.objects.first() or SiteContent()
    for k, v in CONTENT.items():
        setattr(obj, k, v)
    obj.save()
    for name, intro in INTROS.items():
        cat, _ = Category.objects.get_or_create(name=name)
        cat.intro = intro
        cat.save()


class Migration(migrations.Migration):
    dependencies = [("shop", "0002_content_from_proposal")]
    operations = [migrations.RunPython(load, migrations.RunPython.noop)]