from django.urls import path
from . import views

urlpatterns = [
    path('apartmani/', views.apartman_list, name='apartman_list'),
    path('apartmani/<int:pk>/', views.apartman_detail, name='apartman_detail'),
    path('apartmani/create/', views.apartman_create, name='apartman_create'),
    path('apartmani/<int:pk>/update/', views.apartman_update, name='apartman_update'),
    path('apartmani/<int:pk>/delete/', views.apartman_delete, name='apartman_delete'),
]