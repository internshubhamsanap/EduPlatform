from django.urls import path
from . import views

urlpatterns = [

    path('', views.admin_dashboard, name='admin_dashboard'),

    path('standards/', views.standard_list, name='admin_standards'),
    path('subjects/', views.subject_list, name='admin_subjects'),
    path('chapters/', views.chapter_list, name='admin_chapters'),
    path('materials/', views.material_list, name='admin_materials'),
    path('tests/', views.test_list, name='admin_tests'),
    path('users/', views.user_list, name='admin_users'),
    path('results/', views.result_list, name='admin_results'),

    # ADD FEATURES
    path('add-standard/', views.add_standard, name='add_standard'),
    path('add-subject/', views.add_subject, name='add_subject'),
    path('add-chapter/', views.add_chapter, name='add_chapter'),
    path('add-material/', views.add_material, name='add_material'),
    path('add-test/', views.add_test, name='add_test'),

    path('export-users/', views.export_users, name='export_users'),
]