from django import forms


class SearchForm(forms.Form):
    queryset = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Title, tag, or difficulty level...",
                "autocomplete": "off",
            }
        ),
    )
