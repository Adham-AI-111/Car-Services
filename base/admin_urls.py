from django.urls import path
from . import views_admin


urlpatterns = [
    path('login/', views_admin.admin_login, name='admin-login'),
    path('logout/', views_admin.admin_logout, name='admin-logout'),
    
    path('useradmin/', views_admin.admin, name='admin'),
    path('edit-order/<int:pk>/', views_admin.admin_edit_order, name='edit-order'),
    path('add-service/', views_admin.addService, name='add-service'),
    path('delete-order/<int:pk>/', views_admin.deleteOrder, name='delete-order'),
]
