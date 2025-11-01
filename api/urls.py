from django.urls import path , include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees',views.EmployeeViewset, basename='employee')

urlpatterns = [
    path('students/',views.students),
    path('students/<int:pk>', views.studentsDetail),
    # path('employees/', views.Employees.as_view()),
    # path('employees/<int:pk>/',views.EmployeesDetail.as_view()),

    path('', include(router.urls)),


    path('blogs/', views.Blogs.as_view()),
    path('comments/', views.Comments.as_view()),

    path('blogs/<int:pk>/', views.BlogsDetail.as_view()),
    path('comments/<int:pk>/', views.CommentsDetail.as_view()),

]
