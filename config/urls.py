from django.contrib import admin
from django.urls import path
from shop import views
urlpatterns=[path('admin/',admin.site.urls),path('',views.home,name='home'),path('product/<int:pk>/',views.product,name='product'),path('enquiry/',views.enquiry,name='enquiry'),path('enquiry/add/<int:pk>/',views.add,name='add'),path('enquiry/remove/<int:pk>/',views.remove,name='remove')]
