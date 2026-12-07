from django import forms
from .models import Collection
from common.mixins import DisabledFieldsFormMixin


class SaveRecipeToCollectionsForm(forms.Form):
    collections = forms.ModelMultipleChoiceField(
        queryset=Collection.objects.none(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["collections"].queryset = Collection.objects.filter(owner=user)


class CollectionBaseForm(forms.ModelForm):
    class Meta:
        model = Collection
        fields = ['name']
        widgets = {
            'name': forms.TextInput(
                attrs={'autofocus': True,}
            )
        }


class CollectionCreateForm(CollectionBaseForm):
    ...


class CollectionEditForm(CollectionBaseForm):
    ...


class CollectionDeleteForm(DisabledFieldsFormMixin, CollectionBaseForm):
    ...
