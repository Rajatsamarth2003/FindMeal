
from django.urls import path
from . import views

urlpatterns = [

    # Category URLs
    path('categories/', views.category_list, name='category_list'),

    path('categories/add/', views.category_add, name='category_add'),

    path('categories/edit/<int:pk>/', views.category_edit, name='category_edit'),

    path('categories/delete/<int:pk>/', views.category_delete, name='category_delete'),

    # Menu Item URLs
    path('items/', views.menu_item_list, name='menu_item_list'),

    path('items/add/', views.menu_item_add, name='menu_item_add'),

    path('items/edit/<int:pk>/', views.menu_item_edit, name='menu_item_edit'),

    path('items/delete/<int:pk>/', views.menu_item_delete, name='menu_item_delete'),

]
