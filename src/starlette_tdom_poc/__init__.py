from contextlib import asynccontextmanager
from string.templatelib import Template

from starlette.applications import Starlette
from starlette.routing import Route
from starlette.requests import Request
from starlette_tdom import TdomTemplates, url_for


tdom_templates = TdomTemplates()


def Footer() -> Template:
    about_url = url_for('about')
    return t'<div class="footer"><a href={about_url}>About</a></div>'


def Layout(children: Template, head_t: Template | None = None) -> Template:
    return t'''<!doctype html>
<html lang="en-US">
    <head>
        <meta charset="utf-8">
        {head_t}
    </head>
    {children}
</html>'''


def homepage(request):
    head_t = t'<title>Home</title>'
    page_t = t'''<{Layout} head_t={head_t}>
    <h1>Hello, Starlette!</h1>
    <{Footer} />
</{Layout}>'''
    return tdom_templates.TemplateResponse(request, page_t)


def about(request):
    head_t = t'<title>Home</title>'
    page_t = t'''<{Layout} head_t={head_t}><h1>About</h1></{Layout}>'''
    return tdom_templates.TemplateResponse(request, page_t)


routes = [
    Route('/', homepage, name="homepage"),
    Route('/about', about, name="about"),
]

app = Starlette(debug=True, routes=routes)
