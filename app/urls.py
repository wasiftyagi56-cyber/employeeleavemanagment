from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='homepage'),
    path('employees', views.employees, name='employees'),
    path('leaves', views.leaves, name='leaves'),
    path('requests', views.requests, name='requests'),
    path('update_leave/<int:pk>', views.update_leave, name='update_leave'),
    path('add_employee', views.add_employee, name='add_employee'),
    path('update_employee/<int:pk>', views.update_employee, name='update_employee'),
    path('delete_employee/<int:pk>', views.delete_employee, name='delete_employee'),
    path('employee_dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('signup', views.signup, name='signup'),
    path('login', views.login_view, name='login'),
    path('logout', views.logout_view, name='logout'),
    path('apply-leave', views.apply_leave, name='apply-leave'),
]