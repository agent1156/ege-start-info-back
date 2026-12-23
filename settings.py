# =========================================
# CORS и CSRF
# =========================================
CORS_ALLOWED_ORIGINS = [
    "https://techiev.ru",
    "https://www.techiev.ru",
    "http://111.88.115.235",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

CSRF_TRUSTED_ORIGINS = [
    "https://techiev.ru",
    "https://www.techiev.ru",
]

# Чтобы Django понимал, что за nginx реально HTTPS
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
USE_X_FORWARDED_HOST = True

REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    # Явно укажем аутентификацию, чтобы не тянулась SessionAuthentication по умолчанию
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.BasicAuthentication',
    ],
}