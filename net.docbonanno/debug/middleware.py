import os
import debugpy
                
from django.conf import settings

class DebugPyMiddleware(object):

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            if getattr(settings, "CODE_DEBUG"):
                if not debugpy.is_client_connected():
                    os.environ['PYDEVD_LOAD_NATIVE_LIB'] = '0'
                    os.environ['PYDEVD_USE_CYTHON'] = '0'
                    # debugpy.log_to('logs/debugpy')
                    debugpy.configure(python="/usr/bin/python3")
                    try:
                        debugpy.listen(("0.0.0.0", 3001))
                    except:
                        ...
                    else:
                        debugpy.wait_for_client()
        except Exception as ex:
            print(ex)
        return self.get_response(request)