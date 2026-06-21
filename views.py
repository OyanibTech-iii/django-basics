from django.shortcuts import render


def index(request):
    """Serve the landing page."""
    return render(request, 'index.html')
