ALLOWED_HOSTS = ['dev1.docbonanno.local']

DEBUG = True
CODE_DEBUG = False

EXTRA_MIDDLEWARE = [
    'debug.middleware.DebugPyMiddleware',
]