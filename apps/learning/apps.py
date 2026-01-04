from django.apps import AppConfig


class LearningConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.learning'
    verbose_name = 'Learning Management'

    def ready(self):
        """Import signals when the app is ready."""
        import apps.learning.signals
