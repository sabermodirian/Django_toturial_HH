from django.utils import timezone
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator  


# Create your models here.


class Category(models.Model):
    """
    : مدل دسته‌بندی محصولات.
    هر دسته‌بندی می‌تواند یک دسته‌بندی والد (parent) داشته باشد تا ساختار
    درختی از دسته‌ها (دسته‌بندی اصلی و زیردسته‌ها) شکل بگیرد.
    رابطه چندبه‌چند با محصولات فقط از سمت Product تعریف شده و از این‌جا
    با related_name="products" قابل دسترسی است.
    """
    title = models.CharField(verbose_name=_("Title"), max_length=200, default='ctgrSample')

    # فقط حروف، اعداد، «_» و «-» مجاز است؛ به‌صورت یک اسلاگ یکتا در URL قرار می‌گیرد.
    slug = models.SlugField(verbose_name=_("Slug"), max_length=200, unique=True,)
    description = models.TextField(verbose_name=_("Description"), blank=True,)
    
    # این فیلد برای قرار دادن یک محصول برجسته و تاپ از هر دسته ای میباشد
    top_prdct = models.ForeignKey("Product", verbose_name=_("Category's Top-Product"), 
    # حتما رشته تعریف شود "Product" چون کلاس کتگوری بالاتر از کلاس پروداکت هست پس درینجا باید  Circular Dependancy برای جلوگیری از ارورر
        on_delete=models.SET_NULL, null=True, related_name='+') 
    """
    این داک‌استرینگ مفهوم related_name='+' را در ارتباط با جلوگیری از
    تداخل نام رابطهٔ معکوس (query name clash) توضیح می‌دهد:
    رابطهٔ معکوس این فیلد روی مدل Product ایجاد نمی‌شود؛ بنابراین نام دسترسی
    معکوس و query nameای برای این رابطه ثبت نمی‌شود که با نام رابطه‌های
    معکوس دیگر تداخل پیدا کند.
    """

    # کلید خارجی خودارجاع: هر دسته‌بندی می‌تواند زیرمجموعه‌ی یک دسته‌بندی دیگر باشد.
    # null/blank=True لازم است تا بتوان دسته‌بندی ریشه (بدون والد) ساخت.
    # on_delete=PROTECT مانع حذف تصادفی دسته‌ای می‌شود که زیردسته یا محصول دارد.
    parent = models.ForeignKey("self", verbose_name=_("Parent category"),
        on_delete=models.PROTECT, null=True, blank=True, related_name="children",
    )

    # ثبت زمان و تاریخ لحظه‌ی ایجاد (افزودن) رکورد به دیتابیس.
    created_at = models.DateTimeField(
        verbose_name=_("Created date"), auto_now_add=True,)

    # ثبت زمان و تاریخ لحظه‌ی تغییرات (بروزرسانی) رکورد در دیتابیس.
    updated_at = models.DateTimeField(
        verbose_name=_("Modified date"), auto_now=True,)

    class Meta:
        verbose_name = _("Category")
        verbose_name_plural = _("Categories")
        ordering = ["title"]

    def __str__(self):
       return self.title


class Discount(models.Model):
    """ برای قیمت محصولات جهت تخفیف"""
    discount = models.FloatField(verbose_name=_("Discount"))
    description = models.CharField(verbose_name=_("Description of Discount"), max_length=250)


class Product(models.Model):
    """
    مدل محصول فروشگاه.
    هر محصول می‌تواند به چندین دسته‌بندی تعلق داشته باشد و هر دسته‌بندی
    می‌تواند شامل چندین محصول باشد (رابطه چندبه‌چند).
    """
    name = models.CharField(verbose_name=_("Name"), max_length=200,)

    # فقط حروف، اعداد، «_» و «-» مجاز است؛ به‌صورت یک اسلاگ یکتا در URL قرار می‌گیرد.
    slug = models.SlugField(verbose_name=_("Slug"),max_length=200,unique=True,)
    description = models.TextField(verbose_name=_("Description"), blank=True,)

    # قیمت با دو رقم اعشار (استاندارد پول)؛ max_digits=12 فضای کافی برای
    # محصولات گران‌قیمت را فراهم می‌کند.
    price = models.DecimalField(
        verbose_name=_("Price"), max_digits=12, decimal_places=2,)

    # موجودی هر محصول در انبار فروشگاه؛ نمی‌تواند منفی باشد.
    inventory = models.PositiveIntegerField(verbose_name=_("Inventory"), default=0,)

    # ثبت زمان و تاریخ لحظه‌ی ایجاد (افزودن) رکورد به دیتابیس.
    created_at = models.DateTimeField(
        verbose_name=_("Created date"), auto_now_add=True,)

    # ثبت زمان و تاریخ لحظه‌ی تغییرات (بروزرسانی) رکورد در دیتابیس.
    updated_at = models.DateTimeField(
        verbose_name=_("Modified date"), auto_now=True,)

    # رابطه چندبه‌چند فقط یک‌طرفه تعریف می‌شود تا جدول واسط تکراری ساخته نشود.
    # سمت معکوس روی Category با related_name="ctgry_rel_prdcts" قابل دسترسی است.
    category = models.ManyToManyField(
        Category, verbose_name=_("Category's Products"),blank=True ,related_name="ctgry_rel_prdcts"
        )
    
    prdct_prc_dscnt = models.ManyToManyField(Discount,
                verbose_name=_("Product's Discounts"), blank=True, 
                # related_name="prdct_prc_dscnt_rel" , 
    )

    class Meta:
        verbose_name = _("Product")
        verbose_name_plural = _("Products")
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    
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
        if not self.birthday_at:
            return None
        today = timezone.localdate()
        years = today.year - self.birthday_at.year

        # اگر ماه و روز تولد امسال هنوز نرسیده، یک سال کم کن.
        if (today.month, today.day) < (self.birthday_at.month, self.birthday_at.day):
            years -= 1
        return years
    
class Address(models.Model):
    """
   : مدل آدرس مشتری.
    هر مشتری دقیقاً یک آدرس دارد و هر آدرس به یک مشتری تعلق دارد؛ به همین دلیل
    رابطه به‌صورت OneToOne تعریف شده است. با قرار دادن primary_key=True روی این
    فیلد، ستون customer_id هم‌زمان کلید اصلی جدول Address می‌شود و ستون id
    جداگانه‌ای ساخته نمی‌شود (الگوی رایج برای جداسازی اطلاعات آدرس از Customer).
    """
    # کلید خارجی یک‌به‌یک به مشتری؛ هم‌زمان کلید اصلی این جدول است.
    # on_delete=CASCADE یعنی با حذف مشتری، آدرس او هم حذف می‌شود.
    # related_name="address" امکان دسترسی customer.address را فراهم می‌کند.
    cstmr_adrs = models.OneToOneField(
        Customer, verbose_name=_("Customer's Address"), on_delete=models.CASCADE,
        primary_key=True, related_name="cstmr_rel_1o1_adrs"
    )
    province = models.CharField(verbose_name=_("Province"), max_length=50)
    city = models.CharField(verbose_name=_("City"), max_length=50)
    street = models.CharField(verbose_name=_("Street"), max_length=150)
    adrs_detail = models.CharField(verbose_name=_("Address Detail"), max_length=250)
    
    class Meta:
        # db_table = "customer_address" # نام جدول در دیتابیس به شکل دستی و دلخواه
        verbose_name = _("Address")
        verbose_name_plural = _("Addresses")

    def __str__(self):
        return f"{self.province}, {self.city}, {self.street}"
    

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
    prdct_cmmnt = models.ForeignKey(Product, verbose_name=_("Product's Comments"),
         on_delete=models.CASCADE , related_name="prdct_rel_cmmnts" )
    '''اگر این فیلد را داخل مدل Comment تعریف کنی، رابطه این‌طور خوانده می‌شود:

از سمت نظر به محصول: هر نظر به یک محصول تعلق دارد.
از سمت محصول به نظرها: هر محصول می‌تواند صفر، یک یا چند نظر داشته باشد.'''
    
    # 2) prdct_cmmnt = models.ManyToOneField("Product", verbose_name=_("Product's Comment"), on_delete=models.CASCADE)
  # خط ۲ اجرا نمی‌شود، چون جنگو فیلدی به نام models.ManyToOneField ندارد.
  #  در جنگو برای تعریف رابطهٔ چندبه‌یک (Many-to-One)
  # از models.ForeignKey استفاده می‌کنیم.
                                    
    
    title = models.CharField(_("Title"), max_length=50) 
    txt_body = models.TextField(verbose_name=_("Comment's Text"), max_length=500)
    cmnt_created_at = models.DateTimeField(verbose_name=_("Created Date"), auto_now_add=True)
    
    approved_stts = models.CharField(verbose_name=_("Approved Status"), max_length=1 , 
                choices=WaitingStatus.choices,default= WaitingStatus.PENDING)
    
    score = models.PositiveSmallIntegerField(verbose_name=_("Score"),
                choices=Score.choices, default=Score.FIVE)
    
    class Meta:
        """ این کلاس متا میباشد"""
        verbose_name = _("Comment")
        verbose_name_plural = _("Comments")
    
    
        
class Order(models.Model):
    """مدل سفارش و وضعیت پرداخت آن."""
    """ این فیلد یک کلید خارجی به مدل Customer است که نشان‌دهندهٔ مشتری‌ای است که سفارش را ثبت کرده است. """
    ordr_cstmr = models.ForeignKey(Customer, verbose_name=_("Customer's Orders"), on_delete=models.PROTECT,
            related_name="cstmr_rel_ordrs") # Cutomer's order
    
     # اطلاعات گیرنده و نشانی ثبت‌شده برای همین سفارش.
    ordr_cstmr_adrs = models.ForeignKey(Address, verbose_name=_("Customer's Address"),
            on_delete=models.CASCADE, related_name="cstmr_adrs_rel_ordrs"
            )
    # توضیحات اختیاریِ همراه سفارش.
    order_notes = models.TextField(blank=True,  verbose_name = _('Order Notes'))
    
    ''' اگر این فیلد را داخل مدل Order تعریف کنی، رابطه این‌طور خوانده می‌شود:
    از سمت سفارش به مشتری: هر سفارش به یک مشتری تعلق دارد.'''
    order_date = models.DateTimeField(verbose_name=_("Order Created at"), auto_now_add=True)  

    class Status(models.TextChoices):
        """وضعیت‌های ممکن برای سفارش."""

        PAID = "p", _("Paid")
        UNPAID = "u", _("Unpaid")
        CANCELED = "c", _("Canceled")
        
    # وضعیت سفارش؛ مقدار پیش‌فرض برای سفارش‌های پرداخت‌نشده است.
    status = models.CharField(
        verbose_name=_("Status"), max_length=1, choices=Status.choices, default=Status.UNPAID,
    )

class OrderItem(models.Model):
    """یک ردیف سفارش را که شامل ( محصول، تعداد و قیمت ثبت‌ شده) است در خود نگه می‌دارد."""
    
    # سفارشی که این ردیف به آن تعلق دارد.
    itms_ordr = models.ForeignKey(Order, verbose_name = _("Order's Items"),
            on_delete=models.PROTECT, related_name="ordr_rel_ordritms"
            )
    # محصول انتخاب‌شده در این ردیف سفارش.
    ordr_prdct = models.ForeignKey(Product, verbose_name=_("Order's Product"),
            on_delete=models.PROTECT, related_name="prdct_rel_ordritms"
    )
      # تعداد محصول در این ردیف باید دست‌کم یک عدد باشد.
    ordr_prdct_qntt = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(1)],
	    verbose_name = _("Product's Quantity of Order's Items")
    )
    # قیمت ثبت‌شده برای یک واحد محصول در این ردیف؛ واحد پول را پروژه تعیین می‌کند.
    ordr_prdct_prce = models.DecimalField(max_digits=6, decimal_places=2, default=1,
        validators=[MinValueValidator(1)], verbose_name =_("Product's Price of Order's Items")
    )
    # زمان ایجاد ردیف سفارش و زمان آخرین ذخیرهٔ آن.
    ordr_prdct_created_at = models.DateTimeField(auto_now_add=True)
    ordr_prdct_modified_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _("Order Item")
        verbose_name_plural = _("Order Items")
        ordering = ["-ordr_prdct_created_at"] # مرتب سازی برحسب تاریخ ثبت سفارش محصولات
        unique_together = [["itms_ordr", "ordr_prdct"]] # هر محصول فقط یک‌بار در یک سفارش می‌تواند ظاهر شود.
    
    def __str__(self):
        """خلاصهٔ خوانای ردیف سفارش را برمی‌گرداند."""
        
        return f'OrderItem with ID: {self.id}: for Product {self.ordr_prdct} X {self.ordr_prdct_qntt} \
	        	with Price : {self.ordr_prdct_prce}'
                #  f"ردیف سفارش {self.id}: محصول {self.ordr_prdct} × "
                #  f"{self.ordr_prdct_qntt}، قیمت واحد: {self.ordr_prdct_prce}"
                
class Cart(models.Model):
    """مدل سبد خرید مشتری."""
    cstmr_cart = models.OneToOneField(Customer, verbose_name=_("Customer's Cart"),
            on_delete=models.CASCADE, primary_key=True, related_name="cstmr_rel_1cart"
        )    
    created_at = models.DateTimeField(verbose_name=_("Created Date"), auto_now_add=True)
    updated_at = models.DateTimeField(verbose_name=_("Modified Date"), auto_now=True)
        
class CartItem(models.Model):
    """یک ردیف سبد خرید را که شامل ( محصول، تعداد و قیمت ثبت‌ شده) است در خود نگه می‌دارد."""
    
    # سبد خریدی که این ردیف به آن تعلق دارد.
    itms_cart = models.ForeignKey(Cart, verbose_name = _("Cart's crtItems"),
            on_delete=models.CASCADE, related_name="cart_rel_crtitms"
    )
    # محصول انتخاب‌شده در این ردیف سبد خرید.
    cartitms_prdct = models.ForeignKey(Product, verbose_name=_("Cart's Product"),
            on_delete=models.CASCADE, related_name="prdct_rel_crtitms"
            )
      # تعداد محصول در این ردیف باید دست‌کم یک عدد باشد.
    cart_prdct_qntt = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(1)],
        verbose_name = _("Product's Quantity of Cart's Items")
    )
    # قیمت ثبت‌شده برای یک واحد محصول در این ردیف؛ واحد پول را پروژه تعیین می‌کند.
    cart_prdct_prce = models.DecimalField(max_digits=6, decimal_places=2, default=1,
        validators=[MinValueValidator(1)], verbose_name =_("Product's Price of Cart's Items")
    )
    # زمان ایجاد ردیف سبد خرید و زمان آخرین ذخیرهٔ آن.
    cart_prdct_created_at = models.DateTimeField(auto_now_add=True)
    cart_prdct_modified_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _("Cart Item")
        verbose_name_plural = _("Cart Items")
        ordering = ["-cart_prdct_created_at"] # مرتب سازی برحسب تاریخ ثبت سفارش محصولات
        unique_together = [["itms_cart", "cartitms_prdct"]] # هر محصول فقط یک‌بار در یک سبد خرید می‌تواند ظاهر شود.
    
    def __str__(self):
     """خلاصهٔ خوانای ردیف سبد خرید را برمی‌گرداند."""
     return (
            f"CartItem with ID: {self.id}: "
            f"for Product {self.cartitms_prdct} X {self.cart_prdct_qntt} "
            f"with Price : {self.cart_prdct_prce}"
        )