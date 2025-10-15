from django.urls import path, include
from . import views

urlpatterns = [
    path("dashboard/", views.dashboard, name = "dashboard"),
    path("sign-up/", views.sign_up, name = "sign_up"),
    path("accounts/", include("django.contrib.auth.urls")), # By including Django’s django.contrib.auth.urls URLConf to your user application’s 
                                                            # URL, you automatically add a bunch of URLs to your project, such as URLs for 
                                                            # logging users in and out. Each URL comes with a name that you can later use in 
                                                            # your templates, and the views that are connected to the URLs enable you to perform
                                                            # an authentication task:
]


# Links provided by django.contrib.auth.urls
# URL	                        Task	                          Name
# accounts/login/	    Log a user into your application	    "login"
# accounts/logout/	    Log a user out of your application	    "logout"


# Additionally, django.contrib.auth.urls provides URLs for more advanced tasks, such as changing and resetting passwords.


