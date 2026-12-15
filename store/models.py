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
    
    """ این فیلد یک کلید خارجی به مدل Customer است که نشان‌دهندهٔ مشتری‌ای است که سفارش را ثبت کرده است. """
    cstmr_ordr = models.ForeignKey("Customer", verbose_name=_("Customer's Order"), on_delete=models.CASCADE)
    
    ''' اگر این فیلد را داخل مدل Order تعریف کنی، رابطه این‌طور خوانده می‌شود:
    از سمت سفارش به مشتری: هر سفارش به یک مشتری تعلق دارد.'''
    cstmr_ordr_at = models.DateTimeField(verbose_name=_("Order Created"), auto_now_add=True)  # Cutomer's order

    class Status(models.TextChoices):
        """وضعیت‌های ممکن برای سفارش."""

        PAID = "p", _("Paid")
        UNPAID = "u", _("Unpaid")
        CANCELED = "c", _("Canceled")
    # وضعیت سفارش؛ مقدار پیش‌فرض برای سفارش‌های پرداخت‌نشده است.
    status = models.CharField(
        verbose_name=_("Status"), max_length=1, choices=Status.choices,
        default=Status.UNPAID,
    )

class Comment(models.Model):
    """ مدل نظر مشتری دربارهٔ محصول. """
    class Score(models.IntegerChoices):
        ONE = 1, _("Star ⭐ 1")
        TWO = 2, _("Stars ⭐⭐ 2")
        THREE = 3, _("Stars ⭐⭐⭐ 3")
        FOUR = 4, _("Stars ⭐⭐⭐⭐ 4")
        FIVE = 5, _("Stars ⭐⭐⭐⭐⭐ 5")

            
    class WaitingStatus(models.TextChoices):
        """وضعیت انتظار برای نظر مشتری."""
        PENDING = "p", _("Pending")
        APPROVED = "a", _("Approved")
        REJECTED = "r", _("Rejected")
        
        
    """ این فیلد یک کلید خارجی به مدل 
    Product است که نشان‌دهندهٔ محصولی
    است که نظر مشتری دربارهٔ آن ثبت شده است.
    """
    prdct_cmmnt = models.ForeignKey("Product", verbose_name=_("Product's Comment"),
                                    on_delete=models.CASCADE)
    '''اگر این فیلد را داخل مدل Comment تعریف کنی، رابطه این‌طور خوانده می‌شود:

از سمت نظر به محصول: هر نظر به یک محصول تعلق دارد.
از سمت محصول به نظرها: هر محصول می‌تواند صفر، یک یا چند نظر داشته باشد.'''
    
    # 2) prdct_cmmnt = models.ManyToOneField("Product", verbose_name=_("Product's Comment"), on_delete=models.CASCADE)
  # خط ۲ اجرا نمی‌شود، چون جنگو فیلدی به نام models.ManyToOneField ندارد.
  #  در جنگو برای تعریف رابطهٔ چندبه‌یک (Many-to-One)
  # از models.ForeignKey استفاده می‌کنیم.
                                    
    
    title = models.CharField(_("Title"), max_length=50) 
    txt_body = models.TextField(verbose_name=_("Comment's Text"), max_length=500)
    cmnt_created_at = models.DateTimeField(verbose_name=_("Created Date"),
                                           auto_now_add=True
                                           )
    approved_stts = models.CharField(verbose_name=_("Approved Status"), max_length=1 , 
                              choices=WaitingStatus.choices,
                              default= WaitingStatus.PENDING
                              )
    score = models.PositiveSmallIntegerField(verbose_name=_("Score"), choices=Score.choices,
                              default=Score.FIVE, max_length=1
                              )
    
    class Meta:
        """ این کلاس متا میباشد"""
        verbose_name = _("Comment")
        verbose_name_plural = _("Comments")
    
    