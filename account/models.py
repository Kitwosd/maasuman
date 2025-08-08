from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin
from django.contrib.auth.models import Permission
from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
class UserManager(BaseUserManager):
    def create_user(self, email, name, phone_No, password=None, password2=None):
        if not email:
            raise ValueError('User must have an email address')
        user = self.model(
            email=self.normalize_email(email),
            name=name,
            phone_No=phone_No
        )
        user.is_user = True
        # user.is_staff = True
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self, email, name, phone_No, password=None):
        user = self.create_user(
            email,
            name=name,
            phone_No=phone_No,
            password=password
        )
        
        user.is_admin = True
        user.is_staff = True
        user.save(using=self._db)
        return user
class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(
        verbose_name='Email',
        max_length=255,
        unique=True,
    )
    name = models.CharField(max_length=200)
    is_user = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_delivery_agent = models.BooleanField(default=False)
    is_wholeseller = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)  # Add this line
    phone_No = models.CharField(max_length=150, null=True, blank=True)
    avatar = models.ImageField(upload_to="avatarimage/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'phone_No']
    def __str__(self):
      return self.name
    def has_perm(self, perm, obj=None):
        return self.is_admin
    def has_module_perms(self, app_label):
        return True
   
    
   
    
# @receiver(pre_save, sender=User)
# def create_user_permissions(sender, instance, **kwargs):
#     if instance.pk is None and instance.is_delivery_agent:
#         change_order_status_permission = Permission.objects.get(codename='can_change_order')
#         print(change_order_status_permission)
#         instance.user_permissions.add(change_order_status_permission)

        
class UserOTP(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='user_otp')
    otp_code = models.CharField(max_length=50)
    otp_code_expiration = models.DateTimeField()
    def __str__(self):
        return str(self.user.name) + str(self.otp_code)
    
    
    
 
   
   
class WholesellerData(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='wholeseller')
    address = models.CharField(max_length =50)
    business = models.CharField(max_length =30)
    national_id_image = models.ImageField(upload_to="verification_images/",null=True,blank=True)
    def __str__(self):
        return f"Verification for {self.user.name}"
