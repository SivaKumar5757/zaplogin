from django.apps import AppConfig

class ZaploginConfig(AppConfig):
    name = 'zaplogin'
    def ready(self):
        import zaplogin.signals

