from django.urls import path
from . import views

urlpatterns = [

# HOME
path('', views.home, name='home'),

# class → subject
path('standard/<int:id>/', views.subject_list, name='subject_list'),

# subject → chapter
path('subject/<int:id>/', views.chapter_list, name='chapter_list'),

# chapter → material
path('chapter/<int:id>/', views.chapter_detail, name='chapter_detail'),

path('material/<int:id>/', views.view_material, name='view_material'),

###########################################################
# MOCK TEST FLOW

# show tests subject wise
path(
'subject/<int:id>/mocktests/',
views.mocktest_list,
name='mocktest_list'
),

# instructions page
path(
'instructions/<int:id>/',
views.instructions,
name='instructions'
),

# start test
path(
'start-test/<int:id>/',
views.start_test,
name='start_test'
),

# submit test
path(
'submit-test/<int:id>/',
views.submit_test,
name='submit_test'
),

###########################################################
# TEST SERIES PDF
path(
'testseries/<int:id>/',
views.view_testseries,
name='view_testseries'
),

]