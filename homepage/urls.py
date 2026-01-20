from django.urls import path
from . import views

urlpatterns = [
    path('index', views.home),
    path('about', views.about),
    path('contact', views.contact),
    path('contactForm', views.contactForm),
    path('register', views.register),
    path('students', views.students),
    path('aboutupd', views.aboutupd),
    path('updateAbout', views.updateAbout),
    path('reviewSubmit', views.reviewSubmit),
    path('registerStudent', views.registerStudent),
    path('dele/<int:id>', views.dele),
    path('edit/<int:id>', views.edit),
    path('upd/<int:id>', views.upd),
    path('tempHome', views.tempHome),
    path('search', views.search),
    path('ser', views.ser),
    path('logout', views.logout),
]
