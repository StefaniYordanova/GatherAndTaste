from django.contrib.auth import get_user_model
from django.test import TestCase
from model_bakery import baker
from accounts.forms import SetUnusablePasswordForm

UserModel = get_user_model()


class SetUnusablePasswordFormTests(TestCase):
    def setUp(self):
        self.user = baker.make(
            UserModel,
            is_superuser=False,
        )
        self.superuser = baker.make(
            UserModel,
            is_superuser=True,
        )

    def test_form_is_valid_with_regular_user__success(self):
        form = SetUnusablePasswordForm(data={'user': self.user.pk})

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['user'], self.user)

    def test_form_invalid_with_superuser__raises_validation_error(self):
        form = SetUnusablePasswordForm(data={'user': self.superuser.pk})

        self.assertFalse(form.is_valid())
        self.assertEqual(["You cannot ban the superuser"], form.non_field_errors())
