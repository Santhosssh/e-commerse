from django.urls import path
from myapp import views


urlpatterns = [
    path('',views.index,name="index"),
    path('register',views.register,name="register"),
    path('complet',views.complet,name="complet"),
    path('login',views.login,name="login"),
    path('logout',views.logout,name="logout"),
    path('dashboard',views.dashboard,name="dashboard"),
    path('products',views.products,name="products"),
    path('orders',views.orders,name="orders"),
    path('update_status<int:id>',views.update_status,name='update_status'),
    path('users',views.users,name="users"),
    path('settings',views.settings,name="settings"),
    path('addproduct',views.addproduct,name="addproduct"),
    path('aselect<int:id>',views.aselect,name='aselect'),
    path('aupdate<int:id>',views.aupdate, name='aupdate'),
    path('adelete<int:id>',views.adelete,name='adelete'),
    path('aupdate_data<int:id>', views.aupdate_data, name='aupdate_data'),
    
    path('home', views.uhome, name="home"),
    path('myorders', views.umyorders, name="myorders"),
    path('about', views.uabout, name="uabout"),
    path('update_user_details<int:id>', views.update_user_details, name='update_user_details'),
    path("data_update<int:id>", views.data_update, name="data_update"),
    path('cart',views.ucart, name="cart"),
    path('cart_delete<int:product_id>', views.cart_delete, name="cart-delete"),
    path('add_cart<int:product_id>',views.add_cart,name="add_cart"),
    path('buy<int:product_id>', views.buy, name="buy"),
    path('savee<int:product_id>', views.savee, name='savee'),


 
]