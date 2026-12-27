from django.http import HttpResponse
from django.shortcuts import render

from . models import Category, Product , Customer

# Create your views here.



"""
    نمایش نمونه‌ای از کوئری‌های ORM جنگو روی مدل‌های Product و Customer.

    در این ویو سه نوع فیلتر تمرین می‌شود:
      - inventory__in        : عضویت مقدار در یک مجموعه
      - birthday_at__isnull  : بررسی خالی بودن فیلد
      - category__id / category__title : فیلتر روی رابطه چندبه‌چند
"""
def show_data(request):
    """
        queryset :ClassName.objects.all() , کوئریستها از جنس لیست نیستند
        Product.objects.all()
    """
    # q=Product.objects.all() # objects is a manager:  manager:  یک واسط یا پلی(orm) بین ما و دیتابیس است
    # Queries are lazy : کوءری ها لیزی(تنبل) هستند یعنی تا جایی که بتوانند اجرا نمیشوند
    
    # print(q[0])  # hit: مگر اینکه دیگر مطمئن شوند که به نتیجه درخواست نیازست تا اجرا شوند 
    '''
    انواع hit: query evaluation:
    1) iteration : حلقه زدن , 
    2) list(): تبدیل به لیست شدن
    3) slicing : برش زدن و تکه ای خواستن :q[0] 
    '''
    # print(type(q))
    # print(list(q))
    # print(len(q))
    # prdct=Product.objects.get(id=5) # چون یک کوئری تک عنصری برمیگرداند و دیگر قابل تجزیه ی بیشتر نیست استثنائا کوئریست نمیباشد
    # print(len(q2))
    # print(q2.count())
    # print(prdct, prdct.id)
    # print(prdct.name)
    # print(prdct.price)
    # print(prdct.description)
    
    # prdct_s = queryset[0] # [جنسش دیگه تک عنصری شد]
    # prdct_s = queryset.first() # [جنسش دیگه تک عنصری شد] معادل خط بالا ولی بهتر و زیباتر
    # print(queryset.exists()) # اگه در نتیجه ی کوئریست ردیفی موجود باشد یا نباشد ،True/False
    # print(prdct_s, prdct_s.id)
    # print(prdct_s.name)
    # print(prdct_s.price)
    # print(prdct_s.description)
    
    # queryset = Product.objects.filter(inventory=1)
    queryset = Product.objects.filter(inventory__lt = 5) # lookup: lower than or less than or <
    # queryset =  Product.objects.filter(inventory__gt = 5) # lookup: # greater than or >
    # queryset =  Product.objects.filter(inventory__gte = 5 # lookup:) # greater than or equal >=
    # queryset =  Product.objects.filter(inventory__lte = 5) # lookup: # less than or equal <=
    
    qs = Product.objects.filter(name__contains='Site') # lookup: برای کوئریهایی که شامل محتوا خاصی میشوند
    # لیست محصولاتی که نامشان شامل کلمه ی Site باشد
   # ضمنا به حروف کوچ و بزرگ هم حساس است name__contains:case-sensitive میباشد
   
    qs2 = Product.objects.filter(name__icontains='site') # lookup: برای کوئریهایی که شامل محتوا خاصی میشوند
# ضمنا به حروف کوچک و بزرگ هم حساس نیست name__icontains:
# میباشد case-sensitive  قرار بگیره دیگه __icontains عبارت  __contains ن اگر بجای 
    
    qs3 = Product.objects.filter(inventory__in=[1, 99,47]) # lookup: برای کوئریهایی که شامل اعداد خاصی میشوند
#inventory__in=[1, 99,47]: یعنی  کوئری ای که عدد اینونتوریش شامل هریک ازین اعداد درون مجموعه باشه

    qs4 = Customer.objects.filter(birthday_at__isnull=False) ## lookup: برای کوئریهایی که شامل (پوچی باشد یا نباشد(Nullable)) میشوند
   
      # دسته‌ای که محصول دارد (یا هر دسته‌ای که خواستی)
      
    # ─────────────────────────────────────────────────────────────
    # گرفتن شناسه نخستین دسته‌بندی موجود در دیتابیس
    #
    # چرا عدد را مستقیم نمی‌نویسیم؟
    #   شناسه‌ها همیشه از یک شروع نمی‌شوند و ممکن است رکوردها حذف
    #   شده باشند. در این دیتابیس شناسه‌ها از ۱۰۳ آغاز می‌شوند،
    #   پس فیلتر با شناسه ۵ همیشه تهی برمی‌گردد.
    #
    # زنجیره متدها، مرحله به مرحله:
    #   ۱) Category.objects
    #        دسترسی به مدیر مدل؛ هنوز هیچ کوئری‌ای اجرا نشده است.
    #   ۲) order_by('id')
    #        مرتب‌سازی صعودی بر پایه شناسه. بدون آن ترتیب ردیف‌ها
    #        در SQL تضمین‌شده نیست و نتیجه هر بار تغییر می‌کند.
    #   ۳) values_list('id', flat=True)
    #        شکل خروجی را عوض می‌کند: به‌جای شیء کامل مدل، فقط
    #        مقدار یک ستون را می‌دهد. چهار حالت مقایسه‌ای:
    #
    #          Category.objects.order_by('id')[:3]
    #            → [<Category: ...>, <Category: ...>, ...]   شیء کامل
    #
    #          ...values_list('id')[:3]
    #            → [(103,), (104,), (105,)]                  تاپل تک‌عضوی
    #
    #          ...values_list('id', flat=True)[:3]
    #            → [103, 104, 105]                           مقدار ساده
    #
    #          ...values_list('id', 'title')[:2]
    #            → [(103, 'Else sign...'), (104, 'Feeling...')]  تاپل دو عضوی
    #
    #        نکته: flat=True فقط با یک ستون مجاز است؛ با دو ستون
    #        خطای نوع می‌دهد. بدون آن، first() یک تاپل برمی‌گرداند
    #        و فیلتر بعدی با تاپل به‌جای عدد کار نمی‌کند.
    #
    #        فرق با values(): آن متد دیکشنری می‌دهد ({'id': 103})،
    #        ولی این متد تاپل یا مقدار ساده. برای یک مقدار تکی،
    #        همین ترکیب سبک‌ترین و مستقیم‌ترین راه است.
    #   ۴) first()
    #        نخستین عضو را برمی‌گرداند و اگر جدول تهی باشد None
    #        می‌دهد؛ برخلاف [0] که خطای نمایه می‌دهد. همچنین این
    #        نقطه‌ای است که کوئری واقعاً به دیتابیس می‌رود، چون
    #        مجموعه‌پرس‌وجو تنبل است و تا پیش از آن اجرا نمی‌شود.
    #
    # خروجی: یک عدد صحیح مانند ۱۰۳، نه یک شیء Category
    # معادل SQL: SELECT id FROM store_category ORDER BY id ASC LIMIT 1;
    # ─────────────────────────────────────────────────────────────
    cid = Category.objects.order_by('id').values_list('id', flat=True).first()

    # ─────────────────────────────────────────────────────────────
    # محصولات متعلق به همان دسته‌بندی
    #
    # category__id=cid
    #   - category یک رابطه چندبه‌چند در مدل Product است.
    #   - پسوند __id یعنی شناسه مدل مقصد رابطه.
    #   - جنگو پیوند درونی روی جدول واسط می‌زند و شرط
    #     category_id = cid را اعمال می‌کند.
    #
    # distinct()
    #   - در رابطه چندبه‌چند یک محصول می‌تواند به چند دسته وصل
    #     باشد و در پیوند، ردیف‌های تکراری بسازد.
    #   - این متد تکراری‌ها را حذف می‌کند تا هر محصول یک بار بیاید.
    # ─────────────────────────────────────────────────────────────
    qs5 = Product.objects.filter(category__id=cid).distinct()

    # ─────────────────────────────────────────────────────────────
    # حالت مطمئن‌تر: دسته‌ای که حتماً محصول دارد
    #
    # ctgry_rel_prdcts نام معکوس همان رابطه چندبه‌چند است؛
    # شرط خالی‌نبودن آن یعنی «دسته‌هایی که دست‌کم یک محصول دارند».
    #
    # cid = (
    #     Category.objects
    #     .filter(ctgry_rel_prdcts__isnull=False)
    #     .order_by('id')
    #     .values_list('id', flat=True)
    #     .distinct()
    #     .first()
    # )
    # ─────────────────────────────────────────────────────────────
    # یادت باشد distinct() را بگذاری، چون در M2M ممکن است یک محصول چند بار برگردد.
    
    # ── ۵) محصولات یک دسته مشخص، این بار با فیلتر روی نام دسته ──
    # فیلد نام دسته در مدل Category برابر title است، نه name
    qs6 = Product.objects.filter(
        category__title='Kind want garden expect.'
    ).distinct()

    # ── ۶) ادغام دو QuerySet در یک QuerySet واحد ──
    # عملگر | یعنی UNION؛ چون هر دو از یک مدل‌اند و
    # slice یا order_by متفاوت ندارند، این کار مجاز است
    # distinct() هم می‌گذاریم تا محصولات مشترک دو بار نیایند
    qs_all = (qs5 | qs6).distinct()
    
    qs7 = Product.objects.filter(category__title__icontains='he') # lookup: دسته بندی محصولات --> نام دسته --> دسته هایی که نامشان شامل اچ ای باشه رو برام بیار

    qs8 = Product.objects.filter(created_at__year=2022) # lookup:>محصولات که درین سال تولید شده  باشن
    
    qs9 = Product.objects.filter(name__icontains='site').filter(
        created_at__year=2022).filter(inventory__in=(57,72))
    # chaining lookup :زنجیره ای:>محصولات که درین سال تولید شده  باشن و نامشون شامل عبارت سایت باشه و موجودیشون هم درین سه تا عدد موحود باشه
    # qs9 = Product.objects.filter(name__icontains='site' ,created_at__year=2024, inventory__in=(21,56,99))
 
    # ── ۷) بسته‌بندی داده‌ها برای قالب ──
    # نام کلیدها  باید بدون آپاستروف باشند تا در قالب قابل استفاده گردد
    context = {
        'products': qs3,                 # محصولات با فیلتر موجودی
        'customer': qs4,                 # مشتری‌های دارای تاریخ تولد
        'cat_id': cid,                   # آیدی دسته انتخابی
        'products_by_cat': qs5,          # محصولات دسته بر اساس آیدی
        'products_by_cat_name': qs6,     # محصولات دسته بر اساس نام
        'products_all': qs_all,          # هر دو با هم، برای یک حلقه واحد
        'prdct_ctgry_ttl_he': qs7,        # محصولات دسته بر اساس نامهای شامل he 
        'created_at_year' : qs8,        # درین سال تولید شده
        'chaining_lookup' : qs9,
    }

    # ── ۸) رندر قالب ──
    # نیازی به list() نیست؛ QuerySet در قالب مستقیم iterate می‌شود
    return render(request, "hello.html", context=context)