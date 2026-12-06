from django.test import TestCase
from accounts.validators import PermittedCharacters, PhoneNumberValidator
from django.core.exceptions import ValidationError


class PermittedCharactersValidatorTests(TestCase):
    def setUp(self):
        self.validator = PermittedCharacters()

    def test_value_contains_prohibited_charactes__raises_exception(self):
        with self.assertRaises(ValidationError) as exc:
            self.validator('!#_&')

        self.assertEqual(
            ["The username must consist only of letters, numbers, '_', '.', '@' and '&'!"],
            exc.exception.messages,
        )

    def test_value_contains_only_permitted_characters__success(self):
        result = self.validator('_.user123@&')
        self.assertIsNone(result)


class PhoneNumberValidatorTests(TestCase):
    def setUp(self):
        self.validator = PhoneNumberValidator()

    def test_phone_number_not_starting_with_correct_prefix__raises_exception(self):
        with self.assertRaises(ValidationError) as exc:
            self.validator("359888888888")

        self.assertEqual(
            ["Enter a valid phone number starting with '+' and a correct prefix"],
            exc.exception.messages,
        )

    def test_phone_number_containing_letters__raises_custom_message(self):
        message = "Phone number cannot contain anything else apart from numbers"
        validator_class = PhoneNumberValidator(message)

        with self.assertRaises(ValidationError) as exc:
            validator_class("+359hello")

        self.assertEqual([message], exc.exception.messages)
