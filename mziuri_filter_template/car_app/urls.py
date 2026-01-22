from django.urls import path
from . import views

urlpatterns = [
    path('all/', views.get_all, name='get_all'),

    path('<int:car_id>/', views.get, name='get_car'),

    path('make/<str:make>/', views.get_by_make, name='get_by_make'),

    path('price/<float:min_price>/<float:max_price>/', views.get_by_price_range, name='get_by_price_range'),

    path('filter/<float:price>/<int:stock>/', views.get_by_price_less_or_stock_less_then_price, name='get_filtered_cars'),
]
