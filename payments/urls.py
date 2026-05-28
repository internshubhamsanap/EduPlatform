from django.urls import path

from . import views


urlpatterns = [

path('buy/<int:id>/<str:type>/', views.buy_material,name='buy_material'),

path('success/', views.payment_success,name='payment_success'),

]