from django.http import HttpResponse
from django.shortcuts import render

from . models import Product

# Create your views here.

def show_data(request):
    """
        queryset :ClassName.objects.all() , کوئریستها از جنس لیست نیستند
        Product.objects.all()
    """
    q=Product.objects.all() # objects is a manager:  manager:  یک واسط یا پلی(orm) بین ما و دیتابیس است
    # Queries are lazy : کوءری ها لیزی(تنبل) هستند یعنی تا جایی که بتوانند اجرا نمیشوند
    
    print(q[0])  # hit: مگر اینکه دیگر مطمئن شوند که به نتیجه درخواست نیازست تا اجرا شوند 
    '''
    انواع hit: query evaluation:
    1) iteration : حلقه زدن , 
    2) list(): تبدیل به لیست شدن
    3) slicing : برش زدن و تکه ای خواستن :q[0] 
    '''
    print(type(q))
    print(list(q))
    return render(request, "hello.html", context={
        
    })