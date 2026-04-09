from django.db import models

class table1user(models.Model):
    user_id = models.AutoField(primary_key=True)   # Auto increment PK
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    customername = models.CharField(max_length=50, default="")
    mobile = models.CharField(max_length=50, default="")
    pincode = models.CharField(max_length=50, default="")
    address = models.CharField(max_length=250, default="")
 

    def __str__(self):
        return self.username


class table2products(models.Model):
    productname = models.CharField(max_length=100)
    price = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    photo = models.FileField(max_length=100, upload_to='', blank=True, null=True)

    def __str__(self):
        return self.productname


class table3orders(models.Model):
    order_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(table1user, on_delete=models.CASCADE)  
    name = models.CharField(max_length=100)
    quantity = models.CharField(max_length=15)
    mobile = models.CharField(max_length=15)
    address = models.CharField(max_length=250)
    status = models.CharField(max_length=100, default="pending")
    pincode = models.CharField(max_length=10)
    landmark = models.CharField(max_length=100, blank=True, null=True) 
    productname = models.CharField(max_length=100)
    orderdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.order_id} by {self.user.username}"
    

class table4cart(models.Model):
    cart_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(table1user, on_delete=models.CASCADE)
    product = models.ForeignKey(table2products, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.productname}"


