from django.contrib import admin
from django.urls import path
from shop import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('product/<int:pk>/', views.product, name='product'),
    path('about/', views.about, name='about'),
    path('category/<int:pk>/', views.category, name='category'),
    path('deals/', views.deals, name='deals'),
    path('support/faq/', views.faq, name='faq'),
    path('support/warranty/', views.warranty, name='warranty'),
    path('support/shipping/', views.shipping, name='shipping'),
    path('contact/', views.contact, name='contact'),
    path('enquiry/', views.enquiry, name='enquiry'),
    path('enquiry/add/<int:pk>/', views.add, name='add'),
    path('enquiry/remove/<int:pk>/', views.remove, name='remove'),
]