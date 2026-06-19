def site_context(request):
    """Global context available in every template."""
    nav_links = [
        {'label': 'Work',    'url': '/work/',    'name': 'work'},
        {'label': 'About',   'url': '/about/',   'name': 'about'},
        {'label': 'Stack',   'url': '/stack/',   'name': 'stack'},
        {'label': 'Contact', 'url': '/contact/', 'name': 'contact'},
    ]

    # Determine active nav item from path
    path = request.path.strip('/')
    for link in nav_links:
        link['active'] = path == link['name']

    return {
        'nav_links': nav_links,
        'site': {
            'name': 'Debjit Paul',
            'tagline': 'Engineer. Builder. Systems thinker.',
            'url': 'https://debjit-paul.tech',
            'email': 'hello@debjit-paul.tech',
            'github': 'https://github.com/Code-Knight-Debjit',
        },
    }
