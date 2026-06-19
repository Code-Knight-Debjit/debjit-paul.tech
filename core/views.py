from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

PROJECTS = [
    {
        'slug':     'anupam-bearings',
        'title':    'Anupam Bearings',
        'client':   'Anupam Bearings',
        'category': 'Web + AI',
        'tagline':  'Industrial website with RAG chatbot for a Timken-certified bearing supplier.',
        'stack':    ['Django', 'FAISS', 'Ollama', 'Celery', 'PostgreSQL', 'Docker'],
        'outcome':  'Zero to production-grade digital presence — 28+ product lines, 24/7 AI inquiry handling.',
        'year':     2024,
        'accent':   '#f97316',
    },
    {
        'slug':     'sasp',
        'title':    'SASP',
        'client':   'Engineering College, Bengaluru',
        'category': 'Platform',
        'tagline':  'Academic management platform serving 4,000+ students across exam, results & revaluation.',
        'stack':    ['Django', 'PostgreSQL', 'Redis', 'Razorpay', 'Docker', 'Cloudflare'],
        'outcome':  'Eliminated 2–3 days of staff reconciliation per exam cycle. Zero queues on launch day.',
        'year':     2024,
        'accent':   '#8b5cf6',
    },
    {
        'slug':     'cyberguard',
        'title':    'CyberGuard',
        'client':   'Open Source / Research',
        'category': 'AI Security',
        'tagline':  'AI-powered honeypot deception platform — turns attacker traffic into structured threat intelligence.',
        'stack':    ['FastAPI', 'Llama3', 'MongoDB', 'React Native', 'Docker', 'MITRE ATT\u0026CK'],
        'outcome':  '10 containerised services. Real-time CVSS scoring. $0 LLM inference.',
        'year':     2024,
        'accent':   '#22c55e',
    },
]

SKILL_GROUPS = [
    {'name': 'Backend',         'skills': ['Django', 'FastAPI', 'Python', 'PostgreSQL', 'Redis', 'Celery']},
    {'name': 'AI / ML',         'skills': ['RAG Pipelines', 'FAISS', 'Ollama (Llama3)', 'Sentence Transformers', 'LLM Prompting']},
    {'name': 'Infrastructure',  'skills': ['Docker', 'Docker Compose', 'Nginx', 'Gunicorn', 'Cloudflare', 'GitHub Actions']},
    {'name': 'Frontend',        'skills': ['Django Templates', 'Tailwind CSS', 'HTMX', 'Alpine.js', 'GSAP', 'React Native']},
    {'name': 'Security',        'skills': ['MITRE ATT&CK', 'OWASP Top 10', 'CVSS v3.1', 'Honeypot Design', 'Security Headers']},
    {'name': 'Tooling',         'skills': ['Git', 'GitHub Actions', 'SQLite', 'MongoDB', 'ReportLab', 'Pandas']},
]

BIO_SHORT = (
    "I build complete digital systems — Django backends, AI pipelines, "
    "and the infrastructure that keeps them running."
)

BIO_LONG = (
    "I'm a software engineer based in West Bengal, India. My work sits at the "
    "intersection of backend engineering, AI integration, and production infrastructure. "
    "I build end-to-end systems: from the database schema and the Django application layer, "
    "to the Docker Compose stack, the Nginx configuration, and the AI pipeline running local "
    "LLMs on commodity hardware. Every project I take on goes all the way to production — "
    "not a prototype, a shipped system. I'm currently co-founding an engineering agency "
    "focused on custom software, AI solutions, and digital infrastructure for businesses "
    "across India."
)


def home(request):
    return render(request, 'core/home.html', {
        'projects': PROJECTS,
        'bio_short': BIO_SHORT,
        'page': 'home',
    })

def work(request):
    return render(request, 'core/work.html', {
        'projects': PROJECTS,
        'page': 'work',
    })

def about(request):
    return render(request, 'core/about.html', {
        'bio_long': BIO_LONG,
        'strongest_in': [
            'Django · Python',
            'Docker · Nginx',
            'FAISS · Ollama · RAG',
            'PostgreSQL · Redis',
            'System architecture',
        ],
        'page': 'about',
    })

def stack(request):
    return render(request, 'core/stack.html', {
        'skill_groups': SKILL_GROUPS,
        'page': 'stack',
    })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message received. I'll be in touch soon.")
            return redirect('core:contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form, 'page': 'contact'})
