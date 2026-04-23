"""mysite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.jin),
    path('index/',views.index),
    path('login/',views.login),
    path('det/',views.de),
    path('sen/',views.sen),
    path('login/',views.login),
    path('res/',views.res),
    path('pd/',views.pd),
    path('cen/',views.cen),
    path('logout/',views.logout),
    path('add/',views.add),
    path('modify/',views.modify),
    path('gb/',views.gb),
    path('comment/',views.comment),
    path('zx/',views.zx),
    path('zx2/',views.zx2),
    # path('del_comment/',views.del_comment),

]
