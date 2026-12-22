import random
from datetime import datetime
from decimal import Decimal

import factory
from faker import Faker
from factory.django import DjangoModelFactory

from . import models

# نمونه‌ساز مشترک برای تولید داده‌های تصادفی
# Shared Faker instance used to generate random test data
faker = Faker()


class CategoryFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل دسته‌بندی.

    Factory for building random Category model instances.
    """

    class Meta:
        model = models.Category

    # عنوان کوتاه و تصادفی برای دسته‌بندی
    # Short random title for the category
    title = factory.Faker("sentence", nb_words=5, variable_nb_words=True)

    # توضیح تک‌جمله‌ای برای دسته‌بندی
    # Single-sentence description for the category
    description = factory.Faker("paragraph", nb_sentences=1, variable_nb_sentences=False)

    # اسلاگ یکتا و ASCII؛ چون عنوان‌ها فارسی/تصادفی‌اند از slugify استفاده نمی‌کنیم
    # Unique ASCII slug; titles are random, so we use a Sequence instead of slugify
    slug = factory.Sequence(lambda n: f"cat-{n:03d}")

    # دسته‌ی ریشه (بدون والد) تا ساختار درختی ساده بماند
    # Root category (no parent) to keep the tree flat
    parent = None

    # محصول برجسته هنوز وجود ندارد؛ بعد از ساخت محصولات می‌توان آن را ست کرد
    # No top product yet; it can be assigned after products are created
    top_prdct = None


class DiscountFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل تخفیف.

    Factory for building random Discount model instances.
    """

    class Meta:
        model = models.Discount

    # مقدار تخفیف بین ۵٪ تا ۷۶٪ به‌صورت کسری اعشاری
    # Discount value between 5% and 76%, stored as a decimal fraction
    discount = factory.LazyFunction(lambda: random.randint(5, 76) / 100)

    # توضیح تک‌جمله‌ای برای تخفیف
    # Single-sentence description for the discount
    description = factory.Faker("paragraph", nb_sentences=1, variable_nb_sentences=False)


class ProductFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل محصول.

    Factory for building random Product model instances.
    """

    class Meta:
        model = models.Product

    # نام محصول از سه واژه تصادفی با حرف اول بزرگ ساخته می‌شود
    # Product name built from three random words, each capitalized
    name = factory.LazyAttribute(lambda o: " ".join(w.capitalize() for w in faker.words(3)))

    # اسلاگ یکتا و ASCII برای محصول
    # Unique ASCII slug for the product
    slug = factory.Sequence(lambda n: f"product-{n:04d}")

    # توضیح چندجمله‌ای برای محصول
    # Multi-sentence description for the product
    description = factory.Faker("paragraph", nb_sentences=5, variable_nb_sentences=True)

    # قیمت واحد به‌صورت Decimal با دو رقم اعشار (DecimalField)
    # Unit price as a Decimal with two decimal places (DecimalField)
    price = factory.LazyFunction(
        lambda: Decimal(random.randint(10_000, 5_000_000)).quantize(Decimal("0.01"))
    )

    # موجودی انبار بین ۰ تا ۱۰۰
    # Inventory between 0 and 100
    inventory = factory.Faker("random_int", min=0, max=100)

    # category یک ManyToManyField است؛ انتساب مستقیم ممنوع است و باید در
    # post_generation با .set() پر شود (فقط در حالت create اجرا می‌شود).
    # category is a ManyToManyField; direct assignment is prohibited, so it is
    # populated via .set() inside post_generation (only runs with create()).
    @factory.post_generation
    def category(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            self.category.set(extracted)

    # prdct_prc_dscnt هم ManyToManyField است؛ همان الگو تکرار می‌شود.
    # prdct_prc_dscnt is also a ManyToManyField; same pattern applies.
    @factory.post_generation
    def prdct_prc_dscnt(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            self.prdct_prc_dscnt.set(extracted)


class CustomerFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل مشتری.

    Factory for building random Customer model instances.
    """

    class Meta:
        model = models.Customer

    # نام مشتری (فیلد مدل: f_name)
    # Customer first name (model field: f_name)
    f_name = factory.Faker("first_name")

    # نام خانوادگی مشتری (فیلد مدل: l_name)
    # Customer last name (model field: l_name)
    l_name = factory.Faker("last_name")

    # نشانی ایمیل معتبر
    # Valid email address
    email = factory.Faker("email")

    # شماره تلفن معتبر ایرانی برای PhoneNumberField با region="IR"
    # Valid Iranian phone number for PhoneNumberField with region="IR"
    phonenumber = factory.Sequence(lambda n: f"+98912{n:07d}")

    # تاریخ تولد تصادفی در بازه ۱۹۹۰ تا ۲۰۱۵ (فیلد DateField)
    # Random birth date within 1990–2015 (DateField)
    birthday_at = factory.LazyFunction(
        lambda: faker.date_time_ad(
            start_datetime=datetime(1990, 1, 1),
            end_datetime=datetime(2015, 1, 1),
        ).date()
    )


class AddressFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل نشانی.

    Factory for building random Address model instances.
    """

    class Meta:
        model = models.Address

    # کلید یک‌به‌یک به مشتری (هم‌زمان primary_key جدول Address)
    # One-to-one key to the customer (also Address's primary key)
    cstmr_adrs = factory.SubFactory(CustomerFactory)

    # نام استان
    # Province name
    province = factory.Faker("word")

    # نام شهر
    # City name
    city = factory.Faker("word")

    # خیابان با شماره تصادفی بین ۱ تا ۵۰
    # Street name with a random number between 1 and 50
    street = factory.LazyFunction(lambda: f"street {random.randint(1, 50)}")

    # جزئیات پلاک/واحد (فیلد اجباری مدل)
    # Unit/plate details (required model field)
    adrs_detail = factory.LazyFunction(lambda: f"Unit {random.randint(1, 20)}, No. {random.randint(1, 100)}")


class CommentFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل دیدگاه.

    Factory for building random Comment model instances.
    """

    class Meta:
        model = models.Comment

    # محصولی که این دیدگاه به آن تعلق دارد
    # Product this comment belongs to
    prdct_cmmnt = factory.SubFactory(ProductFactory)

    # عنوان کوتاه دیدگاه
    # Short comment title
    title = factory.Faker("sentence", nb_words=4, variable_nb_words=True)

    # متن دیدگاه در چند جمله
    # Comment body spanning a few sentences
    txt_body = factory.Faker("paragraph", nb_sentences=3, variable_nb_sentences=True)

    # وضعیت دیدگاه به‌صورت تصادفی بین «در انتظار»، «تأییدشده» و «ردشده»
    # Comment status randomly chosen among pending, approved and rejected
    approved_stts = factory.LazyFunction(
        lambda: random.choice([
            models.Comment.WaitingStatus.PENDING,
            models.Comment.WaitingStatus.APPROVED,
            models.Comment.WaitingStatus.REJECTED,
        ])
    )

    # امتیاز ستاره‌ای بین ۱ تا ۵
    # Star score between 1 and 5
    score = factory.LazyFunction(
        lambda: random.choice([
            models.Comment.Score.ONE,
            models.Comment.Score.TWO,
            models.Comment.Score.THREE,
            models.Comment.Score.FOUR,
            models.Comment.Score.FIVE,
        ])
    )


class OrderFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل سفارش.

    Factory for building random Order model instances.
    """

    class Meta:
        model = models.Order

    # مشتری ثبت‌کننده سفارش
    # Customer who placed the order
    ordr_cstmr = factory.SubFactory(CustomerFactory)

    # نشانی گیرنده؛ اگر مشتری از قبل نشانی داشته باشد همان استفاده می‌شود،
    # وگرنه یک نشانی تازه برایش ساخته می‌شود.
    # Shipping address; reuse the customer's existing address if present,
    # otherwise create one for them.
    @factory.lazy_attribute
    def ordr_cstmr_adrs(self):
        existing = getattr(self.ordr_cstmr, "cstmr_rel_1o1_adrs", None)
        if existing is None:
            existing = AddressFactory(cstmr_adrs=self.ordr_cstmr)
        return existing

    # توضیحات اختیاری همراه سفارش
    # Optional notes attached to the order
    order_notes = factory.Faker("sentence", nb_words=8, variable_nb_words=True)

    # وضعیت سفارش به‌صورت تصادفی بین «پرداخت‌نشده» و «لغوشده»
    # Order status randomly chosen between "unpaid" and "canceled"
    status = factory.LazyFunction(
        lambda: random.choice([
            models.Order.Status.UNPAID,
            models.Order.Status.CANCELED,
        ])
    )


class OrderItemFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل اقلام سفارش.

    Factory for building random OrderItem model instances.
    """

    class Meta:
        model = models.OrderItem

    # سفارشی که این ردیف به آن تعلق دارد
    # Order this row belongs to
    itms_ordr = factory.SubFactory(OrderFactory)

    # محصول انتخاب‌شده در این ردیف
    # Product chosen for this row
    ordr_prdct = factory.SubFactory(ProductFactory)

    # تعداد اقلام بین ۱ تا ۲۰ عدد
    # Item quantity between 1 and 20
    ordr_prdct_qntt = factory.LazyFunction(lambda: random.randint(1, 20))

    # قیمت واحد؛ از قیمت محصول کپی می‌شود ولی چون max_digits=6 است
    # حداکثر ۹۹۹۹.۹۹ قابل ذخیره است، پس مقدار محدود می‌شود.
    # Unit price copied from the product, clamped to 9999.99 because the
    # field is declared with max_digits=6.
    ordr_prdct_prce = factory.LazyAttribute(
        lambda o: min(Decimal(o.ordr_prdct.price), Decimal("9999.99"))
    )


class CartFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل سبد خرید.

    Factory for building random Cart model instances.
    """

    class Meta:
        model = models.Cart

    # کلید یک‌به‌یک به مشتری (هم‌زمان primary_key جدول Cart)
    # One-to-one key to the customer (also Cart's primary key)
    cstmr_cart = factory.SubFactory(CustomerFactory)


class CartItemFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل اقلام سبد خرید.

    Factory for building random CartItem model instances.
    """

    class Meta:
        model = models.CartItem

    # سبد خریدی که این ردیف به آن تعلق دارد
    # Cart this row belongs to
    itms_cart = factory.SubFactory(CartFactory)

    # محصول انتخاب‌شده در این ردیف سبد خرید
    # Product chosen for this cart row
    cartitms_prdct = factory.SubFactory(ProductFactory)

    # تعداد اقلام سبد خرید بین ۱ تا ۲۰ عدد
    # Cart item quantity between 1 and 20
    cart_prdct_qntt = factory.LazyFunction(lambda: random.randint(1, 20))

    # قیمت واحد؛ مانند OrderItem به سقف max_digits=6 محدود می‌شود
    # Unit price; clamped to the max_digits=6 ceiling like OrderItem
    cart_prdct_prce = factory.LazyAttribute(
        lambda o: min(Decimal(o.cartitms_prdct.price), Decimal("9999.99"))
    )
