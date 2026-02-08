import os

def container_name(request):
    return {
        "container_name": os.getenv("HOSTNAME", "unknown")
    }
