from django.db import models
from django.utils.translation import gettext as _
from phonenumber_field.modelfields import PhoneNumberField
from django.utils import timezone

# Create your models here.

class Product(models.Model):
    name = models.CharField(verbose_name= _("Name"), max_length=200)
    slug = models.SlugField(verbose_name=_("Slug"), unique=True) # فقط حروف و _ و - و اعداد را میتوان در نام محصول بصورت یک جمله ی خاص در URL قرار میگیرد
    description = models.TextField(verbose_name=_("Description"))
    price = models.DecimalField(verbose_name=_("Price"), max_digits=10, decimal_places=3)
    inventory = models.PositiveIntegerField(verbose_name=_("Inventory"), default=0 ) #  موجودی هر محصول در انبار فروشگاه
    create_at = models.DateTimeField(verbose_name=_("Created date "),  auto_now_add=True) #ثبت زمان و تاریخ لحظه ی تولید(اضافه کردن) به دیتابیس
    modified_at= models.DateTimeField(verbose_name=_("Modified date"), auto_now=True)  #ثبت زمان و تاریخ لحظه ی تغییرات(بروزرسانی کردن) در دیتابیس
    
    

class Customer(models.Model):
    f_name = models.CharField(verbose_name=_("First Name"), max_length= 30)
    l_name = models.CharField(verbose_name=_("Last Name"), max_length= 30)
    email = models.EmailField(verbose_name=_("Email"), max_length=250)
    phonenumber = PhoneNumberField(verbose_name=_("Phone Number"), region="IR",) # با استفاده از پکیج  "django-phonenumber-field[phonenumbers]"
    
    birthday_at = models.DateField(verbose_name=_("Birth Date"),null=True )
    """فیلد کاربر که تاریخ تولد را ذخیره می‌کند."""
    
    @property
    def age(self):
        """سن کاربر را به تعداد سال‌های کامل برمی‌گرداند.
        سن با هر بار دسترسی به `Customer.age` محاسبه می‌شود.
        """
        # تاریخ امروز را بر اساس منطقهٔ زمانی فعال جنگو بگیر.
        today = timezone.localdate()
        birthday = self.birthday_at
        years = today.year - birthday.year

        # اگر ماه و روز تولد امسال هنوز نرسیده، یک سال کم کن.
        if (today.month, today.day) < (birthday.month, birthday.day):
            years -= 1
        return years
    
class Order(models.Model):
    """مدل سفارش و وضعیت پرداخت آن."""
    cstmr_ordr_at = models.DateTimeField(verbose_name=_("Order Created"), auto_now_add=True)  # Cutomer's order

    class Status(models.TextChoices):
        """وضعیت‌های ممکن برای سفارش."""

        PAID = "p", _("Paid")
        UNPAID = "u", _("Unpaid")
        CANCELED = "c", _("Canceled")
    # وضعیت سفارش؛ مقدار پیش‌فرض برای سفارش‌های پرداخت‌نشده است.
    status = models.CharField(
        verbose_name=_("Status"), max_length=1, choices=Status.choices, default=Status.UNPAID,
    )

        