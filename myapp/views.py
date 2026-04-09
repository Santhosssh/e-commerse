from django.shortcuts import render,HttpResponseRedirect, redirect
from .models import table1user,table2products,table3orders,table4cart
# Create your views here.
def index(request):
    return render(request,"index.html")

def register(request):
    return render(request, "register.html")

def complet(request):
    if request.method == "POST":
        name = request.POST["name"]
        password = request.POST["pas"]
        obj=table1user()
        obj.username=name
        obj.password=password
        obj.save()
    return render(request,"index.html")

def login(request):
    if request.method == "POST":
        name = request.POST["name"]
        password = request.POST["pas"]
        if name == "admin" and password == "admin":
            request.session['username'] = 'admin'
            return render(request, "admin.html")
        elif table1user.objects.filter(username=name, password=password).exists():
            user = table1user.objects.get(username=name, password=password)
            request.session['userid'] = user.user_id  
            request.session['username'] = user.username 
            res = table2products.objects.all()
            return render(request, "user.html", {"res": res})
        else:
            return render(request, "index.html", {"msg": "Invalid Login"})
    return render(request, "index.html")
    
def logout(request):
    request.session.flush()
    return redirect("/")

def dashboard(request):
    if request.session.get('username') != 'admin':  
        return redirect('/')
    return render(request, "admin.html")

def products(request):
    res = table2products.objects.all()
    return render(request, "aproduct.html", {"res": res})

def orders(request):
    res = table3orders.objects.all().order_by('-orderdate') 
    return render(request, "aorders.html", {"res": res})

def update_status(request, id):
    if request.method == 'POST':
        new_status = request.POST['status']
        order = table3orders.objects.get(order_id=id)
        order.status = new_status
        order.save()
    return redirect('orders')
    
def users(request):
    res = table1user.objects.all()
    return render(request,'auserdetails.html',{"res": res})

def settings(request):
    return render(request, "asettings.html")

def addproduct(request):
    if request.method =="POST":
        name = request.POST["productname"]
        description= request.POST["description"]
        price = request.POST["price"]
        photos= request.FILES["photo"]
        obj=table2products()
        obj.productname=name
        obj.price=price
        obj.description=description
        obj.photo=photos
        obj.save()
        res=table2products.objects.all()
    return render(request, "aproduct.html", {"res": res})

def aselect(request, id):
    res=table2products.objects.get(id=id)
    return render(request,"aselect.html",{"res":res})

def aupdate(request, id):
    res=table2products.objects.get(id=id)
    return render(request,"aupdate.html",{"res":res})

def aupdate_data(request, id):
    res = table2products.objects.get(id=id)
    if request.method == "POST":
        res.productname = request.POST.get("name")
        res.price = request.POST.get("price")
        res.description = request.POST.get("description")
        if request.FILES.get('photo'):
            res.photo = request.FILES['photo']
        res.save()
    return render(request,"aupdate.html", {"res": res})
    
def adelete(request,id):
    res=table2products.objects.get(id=id)
    res.delete()
    return render(request,"aproduct.html")

# user
def umyorders(request):
    uid = request.session.get("userid") 
    orders = table3orders.objects.filter(user_id=uid)
    return render(request, "umyorder.html", {"res": orders})

def uhome(request):
    if 'username' not in request.session:  
        return redirect('/')
    res= table2products.objects.all()
    return render(request,"user.html",{"res":res})
    
def ucart(request):
    userid = request.session.get('userid')
    if not userid:
        return redirect('login')
    user = table1user.objects.get(user_id=userid)
    cart_items = table4cart.objects.filter(user=user)
    for item in cart_items:
        qty = int(item.quantity)
        price = float(item.product.price)
        item.total = qty * price
    return render(request, "ucart.html", {"res": cart_items})

def add_cart(request,product_id):
    userid = request.session.get('userid')
    if not userid:
        return redirect('login')
    user = table1user.objects.get(user_id=userid)
    product = table2products.objects.get(id=product_id)
    cart_item, created = table4cart.objects.get_or_create(
        user=user,
        product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    # cart_data = table4cart.objects.filter(user=user)
    # return render(request, 'ucart.html', {"res": cart_data})
    return redirect('cart')

def cart_delete(request, product_id):
    userid = request.session.get('userid')
    if not userid:
        return redirect('login')
    user = table1user.objects.get(user_id=userid)
    if not user:
        return redirect('login')
    cart_item = table4cart.objects.filter(product_id=product_id, user=user).first()
    if cart_item:
        cart_item.delete()
    return redirect('cart')

def buy(request, product_id):
    res = table2products.objects.get(id=product_id)
    return render(request, "ubuy.html", {"res": res})

def savee(request, product_id):
    if request.method == 'POST':
        userid = request.session.get('userid')
        if not userid:
            return redirect('login') 
        user = table1user.objects.get(user_id=userid)
        productname = request.POST.get('productname')
        quantity = request.POST.get('quantity')
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        pincode = request.POST.get('pincode') 
        landmark = request.FILES.get('landmark')
        productname = table2products.objects.get(id=product_id)
        order = table3orders(
            user=user,  
            productname=productname,
            quantity=quantity,
            name=name,
            mobile=mobile,
            address=address,
            pincode=pincode,
            landmark=landmark)
        order.save()
        user_orders = table3orders.objects.filter(user=user)
        return render(request, 'umyorder.html', {"res": user_orders})

def uabout(request):
    if not request.session.get('username'):
        return redirect('/')
    username = request.session.get('username')
    res = table1user.objects.filter(username=username)
    return render(request, 'uabout.html', {"res": res})

def update_user_details(request, id):
    user = table1user.objects.get(user_id=id)
    return render(request, "uabout_data.html", {"res": user})

def data_update(request, id):
    if request.method == "POST":
        username = request.POST["username"]
        pas = request.POST["password"]
        mobile = request.POST["mobile"]
        address = request.POST["address"]
        pincode = request.POST["pincode"]
        custname = request.POST["customername"]

        obj = table1user.objects.get(user_id=id)
        obj.username = username
        obj.password = pas
        obj.mobile = mobile
        obj.address = address
        obj.pincode = pincode
        obj.customername = custname
        obj.save()

        return redirect('uabout')

