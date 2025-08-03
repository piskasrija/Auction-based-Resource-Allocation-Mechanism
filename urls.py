from django.conf.urls import include, url
from django.contrib import admin
from . import views as ind_views

urlpatterns = [
   url(r'^$',ind_views.home,name='home'),
   url(r'^order/$',ind_views.order,name='order'),
   url(r'^addrating/$',ind_views.addrating,name='addrating'),
   url(r'^graph/(?:(?P<chart_vals>.+))?$',ind_views.graph,name='graph'),
   url(r'^view/product/(?P<pk>\d+)$',ind_views.viewprod,name='view_det'),
   url(r'^rating/(?P<order_id>\d+)/(?P<product_id>\d+)$',ind_views.ratings,name='ratings'),
   url(r'^deleteorder/(?P<pk>\d+)$',ind_views.deleteorder,name='deleteorder'),
]