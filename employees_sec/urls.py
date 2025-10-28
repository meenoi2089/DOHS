from django.urls import path
from employees_sec import views
from django.conf.urls.static import static 
from django.conf import settings

urlpatterns = [
    path('', views.EmployeeListView.as_view()),
    path('logout/', views.logout_view, name='logout'),
    path('accounts/profile/', views.EmployeeListView.as_view()),
    path('show_employee/', views.EmployeeListView.as_view(), name='employee_list'),
    path('new_employee/', views.EmployeeCreateView.as_view(), name='employee_create'),
    path('<int:pk>', views.EmployeeDetailView.as_view(), name='employee_detail'),
    path('<int:pk>/delete/', views.EmployeeDeleteView.as_view(), name='employee_delete'),
    path('<int:pk>/edit/', views.EmployeeUpdateView.as_view(), name='employee_update'),
]

if settings.DEBUG:  
        urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
