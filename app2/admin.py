from django.contrib import admin
from .models import *

# Register your models here.
class ContactDetailAdmin(admin.ModelAdmin):
    model = ContactDetail
    list_display =['id','company_name','email','phone_no','location_url','address','logo','privacy_policy']
admin.site.register(ContactDetail,ContactDetailAdmin)
