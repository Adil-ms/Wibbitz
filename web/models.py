from django.db import models

COMPANY_SIZE = (
    ("1", "1-10"),
    ("2", "11-50"),
    ("3", "51-200"),
    ("4", "201-500")
)

INDUSTRY = (
    ("1", "Agriculture"),
    ("2", "Banking & Finance"),
    ("3", "Business Services & Software")
)

JOB_ROLE = (
    ("1", "C-Suite"),
    ("2", "VP"),
)

COUNTRY = (
    ("us", "United States"),
    ("albania", "Albania"),
)

class Customers(models.Model):
    product = models.ForeignKey("web.Product",on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    image = models.FileField(upload_to="customers/")
    white_logo = models.FileField(upload_to="customers/white",blank=True,null=True)


    class Meta:
        verbose_name= 'customer'
        verbose_name_plural = 'customers'
        


class Subscribers(models.Model):
    email = models.EmailField(unique=True)

    class Meta:
        verbose_name = 'subscriber'
        verbose_name_plural ='subscribers'
        db_table = "web_subscribe"
        ordering = ["-id"]
        

    def __str__(self):
        return self.email

class Features(models.Model):
    image = models.ImageField(upload_to="features/")
    icon = models.FileField(upload_to="icons/")
    icon_background = models.CharField(max_length=100)
    title = models.CharField(max_length=128)
    description = models.TextField()
    testimonial_description = models.TextField(max_length=256)
    testimonial_author = models.CharField(max_length=128)
    author_designation = models.CharField(max_length=128)
    testimonial_logo = models.FileField(upload_to="logos/")

    class Meta:
        db_table = "web_Feature"
        ordering = ["id"]

    def __str__(self):
        return str(self.title)


class videoBlog(models.Model):
    image = models.ImageField(upload_to="vblog")
    title = models.CharField(max_length=128)
    logo = models.FileField(upload_to="logo_vblog")

    class Meta:
        db_table = "web_blog"
        ordering = ["-id"]

    def __str__(self):
        return str(self.title)


class Testimonial(models.Model):
    image = models.ImageField(upload_to="profiles")
    logo = models.FileField(upload_to="logo_testimonial",blank=True,null=True)
    description = models.CharField(max_length=128, blank=True, null=True)
    name = models.CharField(max_length=128)
    designation = models.CharField(max_length=128)
    company_name = models.CharField(max_length=128)
    is_featured = models.BooleanField(default=False)


    class Meta:
        db_table = "web_testimonial"
        ordering = ["id"]

    def __str__(self):
        return str(self.name)


class MarketingFeature(models.Model):
    image = models.FileField(upload_to="marketing_feature")
    title = models.CharField(max_length=128)
    description = models.TextField()

    class Meta:
        db_table = "web_marketing_feature"
        ordering = ["id"]

    def __str__(self):
        return str(self.title)


class Product(models.Model):
    image = models.ImageField(upload_to="products")
    hero_image = models.ImageField(upload_to="products/hero")
    name = models.CharField(max_length=128)
    title = models.CharField(max_length=128)
    description = models.TextField()
    logo = models.FileField(upload_to="logo_product")
    product_background = models.CharField(max_length=128)
    theme_color = models.CharField(max_length=128)

    class Meta:
        db_table = "web_product"
        ordering = ["id"]

    def __str__(self):
        return str(self.title)


class Choices(models.Model):
    image = models.ImageField(upload_to="blog")
    title = models.CharField(max_length=128)
    content_type = models.TextField(choices=[
            ("BLOG", "Blog Post"),
            ("WEBINAR", "Webinar"),
            ("REPORT", "Report"),
        ])

    class Meta:
        db_table = "web_choices"
        ordering = ["id"]

    def __str__(self):
        return str(self.title)


class Contact(models.Model):
    email = models.EmailField()
    first_name = models.CharField(max_length=128)
    last_name = models.CharField(max_length=128)
    company = models.CharField(max_length=128)
    company_size = models.CharField(max_length=128,choices=COMPANY_SIZE)
    industry = models.CharField(max_length=128, choices=INDUSTRY)
    job_role = models.CharField(max_length=128, choices=JOB_ROLE)
    country = models.CharField(max_length=128, choices=COUNTRY)
    user_agreement = models.BooleanField(default=False)



    class Meta:
        db_table = "web_contact"
        ordering = ["-id"]

    def __str__(self):
        return self.first_name




