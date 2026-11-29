from importlib.metadata import version

from django import template

register = template.Library()

# Release version from pyproject.toml, read once at import.
# Usage: {% load grime_version %}{% grime_version %}  ->  0.1.1
_VERSION = version("grime")


@register.simple_tag
def grime_version() -> str:
    return _VERSION
