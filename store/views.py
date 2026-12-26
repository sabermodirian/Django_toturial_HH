from django.http import HttpResponse
from django.shortcuts import render

from . models import Product , Customer

# Create your views here.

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
    
    return render(request, "hello.html", context={ 'products':list(qs3) ,
    'customer': list(qs4)
    })   