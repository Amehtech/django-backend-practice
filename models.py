from django.db import models

# Create your models here.
class destination(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='images/') #picsp
    desc = models.TextField()
    price = models.IntegerField()
    offer = models.BooleanField(default=False)
   # def __init__(self, id, name, img, desc, price, offer):