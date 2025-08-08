import uuid 
from django.db import models
from autoslug import AutoSlugField
from account.models import User
from django.db.models.signals import pre_save,pre_delete
from django.dispatch import receiver


class Slider(models.Model):
    image = models.ImageField(upload_to='sliderimage/')
    order_number = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        verbose_name = "Slider"
        verbose_name_plural = "Sliders"
        ordering =['order_number']

    def __str__(self):
        return str(self.image.name)

class Category(models.Model):
    category_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    categories_name = models.CharField(max_length=500)
    image = models.ImageField(upload_to='categoriesimage/')
    order_number = models.IntegerField()
    categories_slug = AutoSlugField(populate_from='categories_name', unique=True, default=None)

    class Meta:
        verbose_name = "Masu Category"
        verbose_name_plural = "Masu Categorie's"
        ordering = ['-order_number']

    def __str__(self):
        return self.categories_name



@receiver(pre_delete, sender=Category)
def prevent_category_deletion(sender, instance, **kwargs):
    if instance.category.exists():
        raise models.ProtectedError(
            "Cannot delete this category because it has related question sets.",
            models.SET_NULL  
        )


class Product(models.Model):
    product_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category')
    product_name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='productimage/')
    current_price = models.PositiveIntegerField()
    previous_price = models.PositiveIntegerField(null=True, blank=True)
    wholesaler = models.PositiveIntegerField(null=True, blank=True)
    short_discriptions = models.TextField()
    ordering =models.PositiveIntegerField()

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Product's"
        ordering =['ordering','-product_id']

    def __str__(self):
        return self.product_name