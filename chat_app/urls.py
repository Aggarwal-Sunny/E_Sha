from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name="home"),
    path('signup/', views.signup_page, name="signup"),
    path('login', views.login_page, name="login"),
    path('logout/', views.logout_page, name='logout'),
    path('rooms', views.rooms_page, name='rooms'),
    path('room/<int:id>', views.room_detail, name='room_detail'),
    
]