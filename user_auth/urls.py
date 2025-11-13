from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (
    Patient_Viwe,
    Recored_Donation_View,
    Patient_Account_Viwe,
    Fetch_Donated_View,
    Update_Donated_View,
    Verify_Donated_View,
    )


urlpatterns = [
    path('get-patient/', Patient_Viwe.as_view()),
    path('get-account/', Patient_Account_Viwe.as_view()),
    path('doante/', Recored_Donation_View.as_view()),
    path('get-doanted/', Fetch_Donated_View.as_view()),
    path('public-doanted/<int:id>/', Update_Donated_View.as_view()),
    path('verified-doanted/<int:id>/', Verify_Donated_View.as_view()),

    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
