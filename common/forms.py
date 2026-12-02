from django import forms


class SearchForm(forms.Form):
    queryset = forms.CharField(
        max_length=100,
    )
