from django.contrib import admin
from django.urls import path, include
from debug_toolbar.toolbar import debug_toolbar_urls
from events.views import SignUp,Login,Logout
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include("events.urls")),
    path('users/signup',SignUp, name='signup'),
    path('users/login',Login,name='login'),
    path('logout/', Logout, name='logout')
    # path('users/logout',)
]+ debug_toolbar_urls()
