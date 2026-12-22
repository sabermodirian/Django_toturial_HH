import random
from datetime import datetime, timedelta

from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from faker import Faker

from store.factories import (
    AddressFactory,
    CartFactory,
    CartItemFactory,
    CategoryFactory,
    CommentFactory,
    CustomerFactory,
    DiscountFactory,
    OrderFactory,
    OrderItemFactory,
    ProductFactory,
)
from store.models import (
    Address,
    Cart,
    CartItem,
    Category,
    Comment,
    Customer,
    Discount,
    Order,
    OrderItem,
    Product,
)

# نمونه‌ساز مشترک برای تولید مقادیر تصادفی
# Shared generator used to produce random values
faker = Faker()

# ترتیب حذف داده‌ها؛ مدل‌های وابسته ابتدا پاک می‌شوند تا محدودیت PROTECT نقض نشود
# Deletion order; dependent models are removed first to avoid PROTECT violations
list_of_models = [
    CartItem, Cart,
    OrderItem, Order,
    Comment,
    Product,
    Category,
    Discount,
    Address,
    Customer,
]

# تعداد رکوردهای ساخته‌شده برای هر موجودیت
# Number of records created for each entity
NUM_CATEGORIES = 100
NUM_DISCOUNTS = 10
NUM_PRODUCTS = 1000
NUM_CUSTOMERS = 100
NUM_ORDERS = 30
NUM_CARTS = 100  # نمی‌تواند از NUM_CUSTOMERS بیشتر باشد (OneToOne)


def make_aware(dt):
    """اگر USE_TZ فعال باشد، datetime ساده را آگاه به منطقه زمانی می‌کند.

    Makes a naive datetime timezone-aware when USE_TZ is enabled.
    """
    if settings.USE_TZ and timezone.is_naive(dt):
        return timezone.make_aware(dt, timezone.get_current_timezone())
    return dt


class Command(BaseCommand):
    """فرمان مدیریتی برای پر کردن پایگاه داده با داده‌های آزمایشی.

    Management command that populates the database with sample test data.
    """

    help = "Generates fake data"

    @transaction.atomic
    def handle(self, *args, **kwargs):
        """اجرای کامل فرایند پاک‌سازی و تولید داده در یک تراکنش واحد.

        Runs the full wipe-and-generate flow inside a single transaction.
        """
        self.stdout.write("Deleting old data...")
        for m in list_of_models:
            m.objects.all().delete()

        self.stdout.write("Creating new data...\n")

        # ---------- دسته‌بندی‌ها ----------
        # Categories: flat tree (no parent) and no top product yet
        print(f"Adding {NUM_CATEGORIES} categories...", end="")
        all_categories = [CategoryFactory() for _ in range(NUM_CATEGORIES)]
        print("DONE")

        # ---------- تخفیف‌ها ----------
        # Discounts: random values and descriptions
        print(f"Adding {NUM_DISCOUNTS} discounts...", end="")
        all_discounts = [DiscountFactory() for _ in range(NUM_DISCOUNTS)]
        print("DONE")

        # ---------- محصولات ----------
        # Products: each linked to 1 random category and 0–2 random discounts.
        # created_at/updated_at are auto_now_add/auto_now, so they are overwritten
        # afterwards with queryset.update() (which bypasses auto_now).
        print(f"Adding {NUM_PRODUCTS} products...", end="")
        all_products = []
        for _ in range(NUM_PRODUCTS):
            new_product = ProductFactory(
                category=[random.choice(all_categories)],
                prdct_prc_dscnt=random.sample(all_discounts, k=random.randint(0, 2)),
            )

            # زمان ساخت تصادفی در سال ۲۰۲۲
            # Random creation time within 2022
            created = make_aware(
                faker.date_time_ad(
                    start_datetime=datetime(2022, 1, 1),
                    end_datetime=datetime(2023, 1, 1),
                )
            )
            # زمان ویرایش همیشه بعد از زمان ساخت و حداکثر ۵۰۰۰ ساعت بعد
            # Modification time always after creation, at most 5000 hours later
            modified = created + timedelta(hours=random.randint(1, 5000))

            Product.objects.filter(pk=new_product.pk).update(
                created_at=created, updated_at=modified
            )
            new_product.refresh_from_db()
            all_products.append(new_product)
        print("DONE")

        # ---------- مشتریان ----------
        # Customers: random name, email, phone and birth date
        print(f"Adding {NUM_CUSTOMERS} customers...", end="")
        all_customers = [CustomerFactory() for _ in range(NUM_CUSTOMERS)]
        print("DONE")

        # ---------- نشانی‌ها ----------
        # Addresses: exactly one per customer (OneToOne with primary_key)
        print("Adding customers addresses...", end="")
        all_addresses = [AddressFactory(cstmr_adrs=customer) for customer in all_customers]
        print("DONE")

        # ---------- سفارش‌ها ----------
        # Orders: each assigned to a random customer; the shipping address is
        # resolved automatically from that customer's address by OrderFactory.
        print(f"Adding {NUM_ORDERS} orders...", end="")
        all_orders = [
            OrderFactory(ordr_cstmr=random.choice(all_customers))
            for _ in range(NUM_ORDERS)
        ]
        # بازنویسی زمان ثبت سفارش در بازه نیمه دوم ۲۰۲۲ (order_date = auto_now_add)
        # Overwriting order creation times within the second half of 2022
        for order in all_orders:
            order_date = make_aware(
                faker.date_time_ad(
                    start_datetime=datetime(2022, 6, 1),
                    end_datetime=datetime(2023, 1, 1),
                )
            )
            Order.objects.filter(pk=order.pk).update(order_date=order_date)
            order.refresh_from_db()
        print("DONE")

        # ---------- اقلام سفارش ----------
        # Order items: each order holds 1 to 10 distinct random products
        print("Adding order items...", end="")
        all_order_items = []
        for order in all_orders:
            products = random.sample(all_products, random.randint(1, 10))
            for product in products:
                # قیمت واحد از محصول کپی و به سقف max_digits=6 محدود می‌شود
                # Unit price copied from the product, clamped to max_digits=6
                order_item = OrderItemFactory(
                    itms_ordr=order,
                    ordr_prdct=product,
                )
                # بازنویسی زمان ایجاد/ویرایش ردیف (auto_now_add / auto_now)
                # Overwriting the row's created/modified timestamps
                created = make_aware(
                    faker.date_time_ad(
                        start_datetime=datetime(2022, 6, 1),
                        end_datetime=datetime(2023, 1, 1),
                    )
                )
                OrderItem.objects.filter(pk=order_item.pk).update(
                    ordr_prdct_created_at=created,
                    ordr_prdct_modified_at=created + timedelta(hours=random.randint(1, 500)),
                )
                order_item.refresh_from_db()
                all_order_items.append(order_item)
        print("DONE")

        # ---------- دیدگاه‌ها ----------
        # Comments: each product receives 1 to 5 random comments
        print("Adding product comments...", end="")
        for product in all_products:
            for _ in range(random.randint(1, 5)):
                comment = CommentFactory(prdct_cmmnt=product)
                # زمان ثبت دیدگاه در بازه ۲۰۱۵ تا ۲۰۲۳ (cmnt_created_at = auto_now_add)
                # Comment submission time within the 2015–2023 range
                cmnt_created_at = make_aware(
                    faker.date_time_ad(
                        start_datetime=datetime(2015, 1, 1),
                        end_datetime=datetime(2023, 1, 1),
                    )
                )
                Comment.objects.filter(pk=comment.pk).update(cmnt_created_at=cmnt_created_at)
        print("DONE")

        # ---------- سبدهای خرید ----------
        # Carts: one cart per customer (OneToOne with primary_key), so we pick
        # distinct customers; NUM_CARTS must not exceed NUM_CUSTOMERS.
        print(f"Adding {NUM_CARTS} carts...", end="")
        cart_owners = random.sample(all_customers, k=min(NUM_CARTS, len(all_customers)))
        all_carts = [CartFactory(cstmr_cart=customer) for customer in cart_owners]
        print("DONE")

        # ---------- اقلام سبد ----------
        # Cart items: each cart holds 1 to 10 distinct random products
        print("Adding cart items...", end="")
        all_cart_items = []
        for cart in all_carts:
            products = random.sample(all_products, random.randint(1, 10))
            for product in products:
                cart_item = CartItemFactory(
                    itms_cart=cart,
                    cartitms_prdct=product,
                )
                created = make_aware(
                    faker.date_time_ad(
                        start_datetime=datetime(2022, 1, 1),
                        end_datetime=datetime(2023, 1, 1),
                    )
                )
                CartItem.objects.filter(pk=cart_item.pk).update(
                    cart_prdct_created_at=created,
                    cart_prdct_modified_at=created + timedelta(hours=random.randint(1, 500)),
                )
                all_cart_items.append(cart_item)
        print("DONE")
