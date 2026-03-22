from django.contrib import admin
from django.urls import path
from articles.views import archive, get_article, create_post, register, user_login

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', archive, name='archive'),
    path('article/<int:article_id>/', get_article, name='get_article'),
    path('create/', create_post, name= 'create_post'),
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
]