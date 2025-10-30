from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import MenuItem, Booking
from django.utils import timezone
import datetime

class SimpleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='tester', password='pass123')
        MenuItem.objects.create(name='Pasta', price=9.99)
    def test_menu_list(self):
        res = self.client.get('/api/menu/')
        self.assertEqual(res.status_code, 200)
        self.assertTrue(len(res.json())>=1)
    def test_registration_and_booking(self):
        # register new user
        res = self.client.post('/api/registration/', {'username':'bob','password':'abc123'})
        self.assertEqual(res.status_code, 201)
        # obtain token
        res = self.client.post('/api/token-auth/', {'username':'bob','password':'abc123'})
        self.assertEqual(res.status_code, 200)
        token = res.json().get('token')
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token)
        # create booking
        booking_time = (timezone.now() + datetime.timedelta(days=1)).isoformat()
        res = self.client.post('/api/bookings/', {'num_people': 2, 'booking_time': booking_time})
        self.assertEqual(res.status_code, 201)
