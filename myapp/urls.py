"""
URL configuration for newproject project.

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
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.home),
    path('loginn/',views.loginn),
    path('login_post/',views.login_post),
    path('student_home/',views.student_home),
    path('contact/',views.contact),
    path('about_us/',views.about_us),
    path('terms_conditions/',views.terms_conditions),
    path('support/',views.support),
    path('users/',views.users),
    path('admin_post/',views.admin_post),
    path('admin_home/',views.admin_home),
    path('admin_manage_mark/',views.admin_manage_mark),
    path('admin_mark_post/',views.admin_mark_post),
    path('Admin_winner/',views.Admin_winner),   
    path('admin_view_appeal/',views.admin_view_appeal),
    path('admin_reply_appeal/<id>',views.admin_reply_appeal),
    path('admin_reply_post/',views.admin_reply_post),
    path('admin_complaint_view/',views.admin_complaint_view),
    path('admin_comp_reply/<id>',views.admin_comp_reply),
    path('admin_comp_post/',views.admin_comp_post),
    path('add_student/',views.add_student),
    path('student_post/',views.student_post),
    path('student_admin_view/',views.student_admin_view),
    path('event_management/',views.event_management),
    path('event_post/',views.event_post),
    path('ajax/validate-event/', views.ajax_validate_event, name='ajax_validate_event'),
    path('event_view/',views.event_view),
    path('event_delete/<id>',views.event_delete),
    path('event_edit/<id>',views.event_edit),
    path('event_edit_post/',views.event_edit_post),
    path('ajax/validate-event-edit/', views.ajax_validate_event_edit, name='ajax_validate_event_edit'),
    path('student_delete/<id>',views.student_delete),
    path('student_edit/<id>',views.student_edit),
    path('studentt_post/',views.studentt_post),
    path('student_view/',views.student_view),
    path('password/',views.password),
    path('passsword_post/',views.passsword_post),
    path('student_event_view/',views.student_event_view),
    path('student_registration/<int:id>/', views.student_registration, name='student_registration'),
    path('student_registration_post/<int:id>/', views.student_registration_post, name='student_registration_post'),
    path('validate-student/', views.validate_student, name='validate_student'),
    path('student_registration_view/',views.student_registration_view, name='student_registration_view'),
    path('student_registration_edit/<int:roll_no>/',views.student_registration_edit,name='student_registration_edit'),
    path('student_registration_edit_post/',views.student_registration_edit_post),
    path('ajax-validate-student-edit/', views.ajax_validate_student_edit_fields, name='ajax_validate_student_edit_fields'),
    path('student_registration_delete/<int:pk>/',views.student_registration_delete), 
    path('student_view_result/',views.student_view_result),
    path('student_send_appeal/', views.student_send_appeal, name='student_send_appeal'),
    path('student_send_appeal_post/', views.student_send_appeal_post, name='student_send_appeal_post'),
    path('student_appeal_view/',views.student_appeal_view),
    path('send_compaint/',views.send_compaint),
    path('send_complaint_post/',views.send_complaint_post),
    path('student_complaint_view/',views.student_complaint_view),
    path('forget_password/', views.forget_password, name='forget_password'),
    path('forget_password_post/', views.forget_password_post, name='forget_password_post'),
    path('ajax/validate-student/', views.ajax_validate_student, name='ajax_validate_student'),
    path('ajax-validate-student-edit/', views.ajax_validate_studen_edit, name='ajax_validate_student_edit'),
    path('logout/', views.user_logout, name='user_logout'),
]
