from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blogs/', views.blog_list, name='blog_list'),
    path('<int:blog_id>/', views.blog_detail, name='blog_detail'),
    path('<int:blog_id>/create/', views.create_comment, name='create_comment'),
    path('bloggers/', views.blogger_list, name='blogger_list'),
    path('blogger/<int:author_id>/', views.blogger_detail, name='blogger_detail'),
]