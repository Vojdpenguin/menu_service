from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import EmployeeRegisterView, VoteCreateView, TodayResultsView

app_name = "employees"

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', EmployeeRegisterView.as_view(), name='employee_register'),
    path('menus/<int:menu_id>/vote/', VoteCreateView.as_view(), name='vote_create'),
    path('results/today/', TodayResultsView.as_view(), name='today_results'),
]
