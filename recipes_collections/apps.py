from django.apps import AppConfig


class RecipesCollectionsConfig(AppConfig):
    name = 'recipes_collections'

    def ready(self):
        import recipes_collections.signals
