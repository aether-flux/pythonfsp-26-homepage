from django.urls import path
from . import views

urlpatterns = [
    path('', views.adminLogin),
    path('adlog', views.adlog),
    path('addAdmin', views.addAdmin),
    path('adminCreate', views.adminCreate),
    path('editPerms/<int:id>', views.editPerms),
    path('edit/<int:id>', views.edit),
    path('admins', views.admins),
]
