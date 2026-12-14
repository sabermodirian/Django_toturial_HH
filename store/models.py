from django.db import models
from django.utils.translation import gettext as _

# Create your models here.

class Product(models.Model):
    name = models.CharField(verbose_name= _("Name"), max_length=255)
    slug = models.SlugField(verbose_name=_("Slug"), unique=True) # فقط حروف و _ و - و اعداد را میتوان در نام محصول بصورت یک جمله ی خاص در URL قرار میگیرد
    description = models.TextField(verbose_name=_("Description"))
    price = models.DecimalField(verbose_name=_("Price"), max_digits=10, decimal_places=3)
    inventory = models.PositiveIntegerField(verbose_name=_("Inventory")) #  موجودی هر محصول در انبار فروشگاه
    create_at = models.DateTimeField(verbose_name=_("Created date "),  auto_now_add=True) #ثبت زمان و تاریخ لحظه ی تولید(اضافه کردن) به دیتابیس
    modified_at= models.DateTimeField(verbose_name=_("Modified date"), auto_now=True)  #ثبت زمان و تاریخ لحظه ی تغییرات(بروزرسانی کردن) در دیتابیس
    
    
    