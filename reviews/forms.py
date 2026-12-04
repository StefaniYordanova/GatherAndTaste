from django import forms
from .models import Review
from GatherAndTaste.mixins import DisabledFieldsFormMixin


class ReviewBaseForm(forms.ModelForm):
    class Meta:
        model = Review
        exclude = ['recipe', 'author']


class ReviewCreateForm(ReviewBaseForm):
    ...


class ReviewEditForm(ReviewBaseForm):
    ...


class ReviewDeleteForm(DisabledFieldsFormMixin, ReviewBaseForm):
    ...
