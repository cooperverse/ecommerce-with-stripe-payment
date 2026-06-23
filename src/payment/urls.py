from django.urls import path
from .views import CreatePaymentView, StripeWebhookView

urlpatterns = [
    path('<uuid:order_id>/pay/', CreatePaymentView.as_view()),
    path('webhook/', StripeWebhookView.as_view()),
]