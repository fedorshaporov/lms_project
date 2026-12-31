from django.urls import path

from users.views import PaymentListAPIView, UserListAPIView, UserCreateAPIView, UserDetailAPIView

urlpatterns = [
    path("payments/", PaymentListAPIView.as_view(), name="payments"),
    path("users/", UserListAPIView.as_view(), name="user-list"),
    path("users/create/", UserCreateAPIView.as_view(), name="user-create"),
    path("users/<int:pk>/", UserDetailAPIView.as_view(), name="user-detail"),
]
