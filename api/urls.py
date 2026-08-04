from django.urls import path
from . import views

urlpatterns = [
    path("auth/register/", views.RegisterView.as_view()),
    path("auth/login/", views.LoginView.as_view()),
    path("auth/logout/", views.LogoutView.as_view()),
    path("auth/user/", views.CurrentUserView.as_view()),

    path("products/", views.ProductListView.as_view()),
    path("products/<int:pk>/", views.ProductDetailView.as_view()),
    path("categories/", views.CategoryListView.as_view()),

    path("cart/", views.CartView.as_view()),
    path("cart/items/", views.CartItemAddView.as_view()),
    path("cart/items/<int:item_id>/", views.CartItemDetailView.as_view()),

    path("checkout/", views.CheckoutView.as_view()),
    path("payments/paystack/verify/", views.PaystackVerifyView.as_view()),
    path("orders/", views.OrderListView.as_view()),
    path("orders/<str:order_number>/", views.OrderDetailView.as_view()),
    path("orders/track/<str:tracking_id>/", views.OrderTrackingView.as_view()),
]
