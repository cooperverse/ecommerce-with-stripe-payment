# 🛒 Ecommerce with Stripe Payment

## 📖 [Full Documentation on DeepWiki](https://deepwiki.com/cooperverse/ecommerce-with-stripe-payment)

![Django](https://img.shields.io/badge/Django-6.0-green)
![DRF](https://img.shields.io/badge/DRF-3.x-red)
![Stripe](https://img.shields.io/badge/Stripe-Payment-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-blue)
![Celery](https://img.shields.io/badge/Celery-Redis-orange)

A production-ready Django REST Framework e-commerce API with complete Stripe payment integration, asynchronous email notifications, JWT authentication, Redis caching, and Docker containerization.

## ✨ Features
- 🔐 JWT Authentication (login, logout, registration)
- 🛍️ Product & Order Management
- 💳 Stripe Payment Integration
- 📧 Celery Email Notifications after payment
- ⚡ Redis Caching
- 🐳 Dockerized (Django + PostgreSQL + Redis + Celery)

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/customer/registration/` | Register |
| POST | `/customer/login/` | Login |
| POST | `/customer/logout/` | Logout |
| GET/POST | `/product/` | Products |
| GET/POST | `/order/` | Orders |
| POST | `/payment/{order_id}/pay/` | Create Payment |
| POST | `/payment/webhook/` | Stripe Webhook |

## ⚙️ Setup

1. Clone the repo
```bash
git clone https://github.com/cooperverse/ecommerce-with-stripe-payment.git
```

2. Create `.env` file:
```env
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
DB_HOST=db
DB_PORT=5432
STRIPE_SECRET_KEY=
STRIPE_WEBHOOK_SECRET=
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
```

3. Run:
```bash
docker-compose up --build
```
