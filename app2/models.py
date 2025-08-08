from django.db import models
from ckeditor.fields import RichTextField



class ContactDetail(models.Model):
    company_name=models.CharField(max_length=200)
    email=models.EmailField()
    phone_no=models.PositiveIntegerField()
    location_url=models.URLField(max_length=1000)
    address=models.CharField(max_length=500)
    logo=models.ImageField(upload_to='company_logo')
    privacy_policy=RichTextField()
    
    