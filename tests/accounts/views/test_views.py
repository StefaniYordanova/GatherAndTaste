from django.contrib.auth import get_user_model
from django.test import TestCase
from model_bakery import baker
from django.urls import reverse
from django.contrib.auth.models import Permission

UserModel = get_user_model()


class AccountsTests(TestCase):
    def setUp(self):
        self.user = baker.make(UserModel, is_staff=False, is_superuser=False)
        self.user.set_password("StrongPass1!")
        self.user.save(update_fields=["password"])

        self.other_user = baker.make(UserModel, is_staff=False, is_superuser=False)
        self.other_user.set_password("OtherPass1!")
        self.other_user.save(update_fields=["password"])


    def test_register_page_for_anonymous_users(self):
        response = self.client.get(reverse('accounts:register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/register.html')

    def test_register_page_forbidden_when_logged_in(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("accounts:register"))
        self.assertEqual(response.status_code, 403)

    def test_login_page_for_anonymous_users(self):
        response = self.client.get(reverse("accounts:login"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/login.html")

    def test_logout_redirects_to_home(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("common:home"), fetch_redirect_response=False)

    def test_profile_detail_requires_login(self):
        response = self.client.get(reverse('accounts:detail'))
        self.assertEqual(response.status_code, 302)

    def test_profile_detail_for_logged_in_users(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('accounts:detail'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/profile-detail-page.html')

    def test_can_set_unusable_password_without_permission__forbidden_403(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse('accounts:unusable-password'),
            data={'user': self.other_user.pk}
        )
        self.assertEqual(response.status_code, 403)
        self.other_user.refresh_from_db()
        self.assertTrue(self.other_user.has_usable_password())

    def test_set_unusable_password_with_permission_to_superuser__raises_validation_error(self):
        perm = Permission.objects.get(
            codename="can_set_unusable_password",
            content_type__app_label="accounts",
        )
        self.user.user_permissions.add(perm)

        self.other_user.is_superuser = True
        self.other_user.save(update_fields=["is_superuser"])

        self.client.force_login(self.user)
        response = self.client.post(
            reverse("accounts:unusable-password"),
            data={"user": self.other_user.pk},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("You cannot ban the superuser", response.context["form"].non_field_errors())

        self.other_user.refresh_from_db()
        self.assertTrue(self.other_user.has_usable_password())

    def test_set_unusable_password_bans_other_user_with_permission(self):
        perm = Permission.objects.get(
            codename="can_set_unusable_password",
            content_type__app_label="accounts",
        )
        self.user.user_permissions.add(perm)
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("accounts:unusable-password"),
            data={"user": self.other_user.pk},
        )

        self.assertRedirects(
            response,
            reverse("accounts:public-detail", kwargs={"pk": self.other_user.pk}),
            fetch_redirect_response=False,
        )
        self.other_user.refresh_from_db()
        self.assertFalse(self.other_user.has_usable_password())