from django.http import HttpResponse
from django.shortcuts import render

from . models import Category, Product , Customer,OrderItem

# Create your views here.


def show_data_exercise(request):
   
    # فیلتر بر اساس ستون خام کلید خارجی (سریع‌تر و بدون JOIN)
    eqs = OrderItem.objects.filter(ordr_prdct__id=4)

    # روش معادل: پاس دادن خود شیء یا شناسه به نام فیلد
    # eqs = OrderItem.objects.filter(ordr_prdct=4)
    context = {
            'all_ordritms_prdct_id_4' : eqs,
        }

    
    return render(request, "hello.html", context=context)