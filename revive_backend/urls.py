from django.urls import path, re_path
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Catch-all: serve the React SPA shell for any route EXCEPT api and assets
    re_path(r"^(?!api/|assets/).*$", TemplateView.as_view(template_name="index.html")),
]

# Explicitly tell Django's dev server where to find the React assets
if settings.DEBUG:
    urlpatterns += static('/assets/', document_root=settings.BASE_DIR / 'public' / 'assets')
