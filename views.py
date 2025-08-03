from django.shortcuts import render, redirect, get_object_or_404
from serviceprovider.models import Product
from .form import OrderForm, RatingForm
from .models import Orders,Ratings
from serviceprovider.models import Product
from django.contrib.auth.decorators import login_required
def home(request):
    book = Product.objects.all()
    data={}
    data['object_list'] = book
    return render(request,'consumer/index.html', data)

def order(request):
    book = Orders.objects.filter(user=request.user)
    data={}
    data['object_list'] = book
    return render(request,'consumer/OrderedList.html', data)

@login_required
def deleteorder(request, pk):
    book= get_object_or_404(Orders, pk=pk, user=request.user)
    book.delete()
    print("got ============== here")
    book = Orders.objects.filter(user=request.user)
    data={}
    data['object_list'] = book
    return render(request,'consumer/OrderedList.html', data)

def viewprod(request,pk):
    book1= get_object_or_404(Product, pk=pk)
    form=OrderForm(request.POST or None, request.FILES)
    if form.is_valid():
        book = form.save(commit=False)
        book.prod= Product.objects.get(id=pk)
        book.user = request.user
        book.save()
        return redirect('consumer:home')
    else:
        form=OrderForm(request.POST or None, request.FILES)
    return render(request,'consumer/viewdata.html', {'book':book1,'form':form})

def addrating(request):
    book = Orders.objects.filter(user=request.user)
    data={}
    data['object_list'] = book
    return render(request,'consumer/addrating.html', data)

def ratings(request,order_id,product_id):
    if request.method =='POST':
        rpcost = request.POST.get('rpcost')
        rpquality = request.POST.get('rpquality')
        rsflexibitilty = request.POST.get('rsflexibitilty')
        rstrust = request.POST.get('rstrust')
        rstimedelivery = request.POST.get('rstimedelivery')
        orders=Orders.objects.get(id=order_id)
        prod= Product.objects.get(id=product_id)
        user = request.user
        rtng=Ratings(user=user,orders=orders,prod=prod,rpcost=rpcost,rpquality=rpquality,rsflexibitilty=rsflexibitilty,rstrust=rstrust,rstimedelivery=rstimedelivery)
        rtng.save()
        return redirect('consumer:home')
    return render(request,'consumer/rating.html', )

def graph(request,chart_vals):
    book = Ratings.objects.filter(user=request.user)
    data={}
    data['object_list'] = book
    data['chart_value'] = chart_vals
    print(data)
    return render(request,'consumer/graph.html',data)
