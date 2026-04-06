from django.test import TestCase
from django.urls import reverse
from .models import User

class UserTaskTest(TestCase):
    # Тест 1: Проверяем создание пользователя
    def test_user_creation(self):
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='password123',
            phone='+79991234567'
        )
        self.assertEqual(user.email, 'test@example.com')
        self.assertEqual(user.phone, '+79991234567')
        self.assertTrue(user.is_active)

    # Тест 2: Проверяем, что страница регистрации доступна
    def test_signup_page_status_code(self):
        # 'signup' — это name из твоего urls.py
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code, 200)