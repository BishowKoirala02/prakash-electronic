from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    intro = models.TextField(blank=True, help_text='Short introduction shown on the category page')

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    name = models.CharField(max_length=180)
    brand = models.CharField(max_length=100, blank=True)
    model_number = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    specifications = models.TextField(blank=True)
    warranty = models.CharField(max_length=200, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    offer_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    image_url = models.URLField(blank=True, help_text='Public HTTPS product image URL')
    featured = models.BooleanField(default=False)
    published = models.BooleanField(default=False)
    demo = models.BooleanField(default=False)

    class Meta:
        ordering = ['-featured', 'name']

    def __str__(self):
        return self.name


class SiteContent(models.Model):
    slogan = models.CharField(max_length=160, default='Smarter Technology. Better Living.')
    hero = models.CharField(max_length=180, default='Upgrade your home. Upgrade your life.')
    intro = models.TextField(default='Discover electronics, smart technology and home appliances for everyday living.')
    offer = models.CharField(max_length=180, default='Big savings. Smarter shopping.')
    offer_text = models.TextField(default='Contact our team to discover available offers and product bundles.')
    about = models.TextField(default='Prakash Electronic brings together electronics, home appliances and everyday technology.')
    phone = models.CharField(max_length=30, default='9845030052')
    contact_text = models.CharField(max_length=200, default='9845030052 / 9860921010 / 9807239566')
    location = models.CharField(max_length=180, default='Lalitpur, Nepal')
    seo_description = models.CharField(max_length=160, default='Explore electronics and home appliances at Prakash Electronic, Nepal.')
    banner_url = models.URLField(blank=True)
    # --- new fields (from the Word proposal) ---
    new_arrivals_text = models.CharField(max_length=200, default='Explore the latest in tech and home essentials.')
    hot_deals_text = models.CharField(max_length=200, default="Don't miss our limited-time offers on top brands.")
    category_text = models.CharField(max_length=200, default='Quick access to TVs, Refrigerators, Laptops & more.')
    mini_about = models.TextField(default='Delivering innovation to every Nepali home. We bring you the best electronics and appliances at unbeatable value.')
    about_more = models.TextField(blank=True, help_text='Second About Us paragraph')
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    warranty_text = models.TextField(blank=True)
    shipping_text = models.TextField(blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return 'Website content'