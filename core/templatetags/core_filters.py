from django import template

register = template.Library()


@register.filter
def split(value, delimiter=','):
    """Split a string into a list. Usage: "a,b,c"|split:"," """
    return [item.strip() for item in value.split(delimiter)]


@register.filter
def add_int(value, arg):
    """Add an integer to a value. Usage: mylist|length|add_int:"-3" """
    try:
        return int(value) + int(arg)
    except (ValueError, TypeError):
        return value
