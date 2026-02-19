from django.urls import path
from .import views
urlpatterns=[
    path('',views.home,name='home'),
    path('add_course',views.add_course,name='add_course'),
    path('add_coursedb',views.add_coursedb,name='add_coursedb'),
    path('add_student',views.add_student,name='add_student'),
    path('add_studentdb',views.add_studentdb,name='add_studentdb'),
    path('showstd_details',views.showstd_details,name='showstd_details'),
    path('edit_db/<int:id>/', views.edit_db, name='edit_db'),
    path('delete_student/<int:id>/', views.delete_student, name='delete_student'),
    path('showth_details',views.showth_details,name='showth_details'),
    path('delete_teacher/<int:id>/', views.delete_teacher, name='delete_teacher'),

    path('signup/', views.signup, name='signup'),
    path('th_signup',views.th_signup,name='th_signup'),
    path('usercreate',views.usercreate,name='usercreate'),
    path('adminpanel',views.adminpanel,name='adminpanel'),
    path('login1',views.login1,name='login1'),
    path('th_home',views.th_home,name='th_home'),
    path('th_profile',views.th_profile,name='th_profile'),
    path('th_edit/', views.th_edit, name='th_edit'),


    path('logout/',views.logout,name='logout'),
    
]