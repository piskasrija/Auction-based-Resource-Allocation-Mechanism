from django.db import models
from django.conf import settings
from serviceprovider.models import Product
class Orders(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL)
    prod = models.ForeignKey(Product)
    prodqty = models.IntegerField()
    location = models.CharField(max_length=200)
    
    def __unicode__(self):
        return self.name
        
class Ratings(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL)
    orders = models.ForeignKey(Orders)
    prod = models.ForeignKey(Product)
    rpcost = models.IntegerField(max_length=200)
    rpquality = models.IntegerField(max_length=200)
    rsflexibitilty = models.IntegerField(max_length=200)
    rstrust = models.IntegerField(max_length=200)
    rstimedelivery = models.IntegerField(max_length=200)
    
    def __unicode__(self):
        return self.name