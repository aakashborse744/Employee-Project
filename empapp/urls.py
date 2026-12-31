from django.urls import path
from . import views

urlpatterns = [
    path('GetEmpPage/', views.GetEmpPage, name='GetEmpPage'),
    path('EmployeeInfo/', views.EmployeeInfo, name='EmployeeInfo'),
    path('GetShowAllPage/', views.GetShowAllPage, name='GetShowAllPage'),
    path('GetSearchPage/', views.GetSearchPage, name='GetSearchPage'),

    path('GetUpdatePage/', views.GetUpdatePage, name='GetUpdatePage'),
    path('GetShowUpdatePage/', views.GetShowUpdatePage, name='GetShowUpdatePage'),
    path('UpdatePage/', views.UpdatePage, name='UpdatePage'),

    path('DeletePage/ <int:empID>', views.DeletePage, name='DeletePage'),
   
]