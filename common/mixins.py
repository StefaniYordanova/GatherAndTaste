from django.db import models


class CreationTimestampMixin(models.Model):
    class Meta:
        abstract = True

    created_at = models.DateField(
        auto_now_add=True,
    )


class UpdatedTimestampMixin(models.Model):
    class Meta:
        abstract = True

    updated_at = models.DateField(
        auto_now=True,
    )


class DisabledFieldsFormMixin:
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        for name in self.fields:
            self.fields[name].disabled = True

