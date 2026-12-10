from django.contrib import admin
from django.urls import path
from chat import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),

    path('join/', views.room_entry_view, name='room_entry'),
    path('logout/', views.logout_view, name='logout'),
    
    path('chat/<str:room_name>/', views.chat_view, name= 'chat'),
]
