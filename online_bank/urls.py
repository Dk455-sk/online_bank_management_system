"""
URL configuration for online_bank project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,include
from home import views as hviews
from signup import views as sviews
from Login import views as lviews
from USER.views import userhome,deposit_withdraw,balance_details,current_balance,transfer_money
from USER import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',hviews.home,name="home"),
    path('signup/',sviews.signup,name="signup"),
    path('login/',lviews.login,name="login"),
    path('userhome/',userhome,name="userhome"),
    path('deposit_withdraw',deposit_withdraw,name="deposit_withdraw"),
    path('balance_details',balance_details ,name="balance_details"), 
    path('current_balance',current_balance ,name="current_balance"),
    path('transfer_money',transfer_money,name="transfer_money"),
    path('get_receiver_name/', views.get_receiver_name, name='get_receiver_name'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),





]
