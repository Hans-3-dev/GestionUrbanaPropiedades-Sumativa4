
from django import template

register = template.Library()


@register.filter
def pesos(valor):
    if valor is None:
        return ""

    return f"{int(valor):,}".replace(",", ".")
