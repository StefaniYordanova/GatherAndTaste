from django.contrib.auth import get_user_model
from django.test import TestCase
from accounts.models import Profile
from django.db import IntegrityError

UserModel = get_user_model()


class CustomUserAndProfileTests(TestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user(
            email='example@example.com',
            username='example123@',
            phone_number='+3598888888',
            password="StrongPassword1!",
        )

    def test_signal_for_creating_profile_after_the_creation_of_user(self):
        profile = Profile.objects.filter(
            user=self.user,
        ).first()

        self.assertIsNotNone(profile)

    def test_two_users_with_the_same_username__raises_exception(self):
        with self.assertRaises(IntegrityError):
            UserModel.objects.create_user(
                email='example@examples.com',
                username='example123@',
                phone_number='+3598888888',
                password="StrongPassword1!",
            )

    def test_two_users_with_the_same_email__raises_exception(self):
        with self.assertRaises(IntegrityError):
            UserModel.objects.create_user(
                email='example@example.com',
                username='examples123@',
                phone_number='+3598888888',
                password="StrongPassword1!",
            )
