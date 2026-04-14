from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('search/', views.search_messages, name='search_messages'),
    path('post/', views.post_message, name='post_message'),
    path('delete/<int:message_id>/', views.delete_message, name='delete_message'),
    
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
