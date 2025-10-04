from models import MovieResource
from fastapi_admin.site import site

site.regster(MovieResource)
