from django.urls import path
from . import views, views_auth, views_user

urlpatterns = [
    path('', views.home, name='home'),
    # -------- auth ------------
    path('login/', views_auth.loginUser, name='user-login'),
    path('signup/', views_auth.signup, name='signup'),
    path('logout/', views_auth.logoutUser, name='user-logout'),

    # ------- user -----------
    path('profile/', views_user.profile, name='profile'),
    path('edit-profile/', views_user.edit_profile, name='edit-profile'),
    path('cars/', views_user.cars, name='cars'),
    path('add-car/', views_user.AddCar, name='add-car'),
    path('delete-car/<int:pk>/', views_user.DeleteCar, name='delete-car'),
    path('edit-car/<int:pk>/', views_user.EditCar, name='edit-car'),
    path('add-order/', views.addOrder, name='add-order'),
    path('edit-order/<int:pk>/', views_user.user_edit_order, name='user-edit-order'),

    # ---------- reset passowrd -------------
    path('reset-password/', views.CoustomPasswordResetView.as_view(), name='reset-password'),
    path('reset-password/done', views.CoustomPasswordResetDoneView.as_view(), name='confirm-view'),
    path('confirm-password/<uidb64>/<token>/', views.CoustomPasswordResetConfirmView.as_view(), name='confirm-password'),
    path('confirm-password/done', views.CoustomPasswordResetCompleteView.as_view(), name='complete-view')
]