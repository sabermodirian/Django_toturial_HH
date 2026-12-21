import random
import factory
from datetime import datetime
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
    title = factory.Faker(
        "sentence",
        nb_words=5,
        variable_nb_words=True
    )
    # توضیح تک‌جمله‌ای برای دسته‌بندی
    # Single-sentence description for the category
    description = factory.Faker('paragraph', nb_sentences=1, variable_nb_sentences=False)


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
    description = factory.Faker('paragraph', nb_sentences=1, variable_nb_sentences=False)


class ProductFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل محصول.

    Factory for building random Product model instances.
    """

    class Meta:
        model = models.Product

    # نام محصول از سه واژه تصادفی با حرف اول بزرگ ساخته می‌شود
    # Product name built from three random words, each capitalized
    name = factory.LazyAttribute(lambda x: ' '.join([x.capitalize() for x in faker.words(3)]))
    # نامک یکتا که از نام محصول مشتق و با خط تیره جدا می‌شود
    # Unique slug derived from the product name, joined by hyphens
    slug = factory.LazyAttribute(lambda x: '-'.join(x.name.split(' ')).lower())
    # توضیح چندجمله‌ای برای محصول
    # Multi-sentence description for the product
    description = factory.Faker('paragraph', nb_sentences=5, variable_nb_sentences=True)
    # قیمت واحد: بخش صحیح بین ۱ تا ۱۰۰۰ و بخش اعشاری بین ۰ تا ۱
    # Unit price: integer part 1–1000 plus a fractional part 0–1
    unit_price = factory.LazyFunction(lambda: random.randint(1, 1000) + random.randint(0, 100) / 100)
    # موجودی انبار بین ۱ تا ۱۰۰ عدد
    # Inventory count between 1 and 100
    inventory = factory.LazyFunction(lambda: random.randint(1, 100))


class CustomerFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل مشتری.

    Factory for building random Customer model instances.
    """

    class Meta:
        model = models.Customer

    # نام مشتری
    # Customer first name
    first_name = factory.Faker("first_name")
    # نام خانوادگی مشتری
    # Customer last name
    last_name = factory.Faker("last_name")
    # نشانی ایمیل معتبر
    # Valid email address
    email = factory.Faker("email")
    # شماره تلفن
    # Phone number
    phone_number = factory.Faker("phone_number")
    # تاریخ تولد تصادفی در بازه ۱۹۹۰ تا ۲۰۱۵
    # Random birth date within the 1990–2015 range
    birth_date = factory.LazyFunction(
        lambda: faker.date_time_ad(
            start_datetime=datetime(1990, 1, 1),
            end_datetime=datetime(2015, 1, 1)
        )
    )


class AddressFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل نشانی.

    Factory for building random Address model instances.
    """

    class Meta:
        model = models.Address

    # نام استان
    # Province name
    province = factory.Faker("word")
    # نام شهر
    # City name
    city = factory.Faker("word")
    # خیابان با شماره تصادفی بین ۱ تا ۵۰
    # Street name with a random number between 1 and 50
    street = factory.LazyFunction(lambda: f'street {random.randint(1, 50)}')


class OrderFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل سفارش.

    Factory for building random Order model instances.
    """

    class Meta:
        model = models.Order

    # وضعیت سفارش به‌صورت تصادفی بین «پرداخت‌نشده» و «لغوشده» انتخاب می‌شود
    # Order status randomly chosen between "unpaid" and "canceled"
    status = factory.LazyFunction(
        lambda: random.choice([
            models.Order.ORDER_STATUS_UNPAID,
            models.Order.ORDER_STATUS_CANCELED
        ])
    )


class OrderItemFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل اقلام سفارش.

    Factory for building random OrderItem model instances.
    """

    class Meta:
        model = models.OrderItem

    # تعداد اقلام بین ۱ تا ۲۰ عدد
    # Item quantity between 1 and 20
    quantity = factory.LazyFunction(lambda: random.randint(1, 20))


class CommentFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل دیدگاه.

    Factory for building random Comment model instances.
    """

    class Meta:
        model = models.Comment

    # نام نویسنده دیدگاه
    # Comment author name
    name = factory.Faker("first_name")
    # متن دیدگاه در چند جمله
    # Comment body spanning a few sentences
    body = factory.Faker('paragraph', nb_sentences=3, variable_nb_sentences=True)
    # وضعیت دیدگاه به‌صورت تصادفی بین «در انتظار»، «تأییدشده» و «ردشده»
    # Comment status randomly chosen among "waiting", "approved" and "not approved"
    status = factory.LazyFunction(
        lambda: random.choice([
            models.Comment.COMMENT_STATUS_WAITING,
            models.Comment.COMMENT_STATUS_APPROVED,
            models.Comment.COMMENT_STATUS_NOT_APPROVED
        ])
    )


class CartFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل سبد خرید.

    Factory for building random Cart model instances.
    """

    class Meta:
        model = models.Cart


class CartItemFactory(DjangoModelFactory):
    """کارخانه ساخت نمونه‌های تصادفی برای مدل اقلام سبد خرید.

    Factory for building random CartItem model instances.
    """

    class Meta:
        model = models.CartItem

    # تعداد اقلام سبد خرید بین ۱ تا ۲۰ عدد
    # Cart item quantity between 1 and 20
    quantity = factory.LazyFunction(lambda: random.randint(1, 20))
