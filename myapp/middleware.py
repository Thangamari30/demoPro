class SimpleMiddleware:
    def __init__(self, get_response):   # ✅ should be __init__, not __int__
        self.get_response = get_response

    def __call__(self, request):
        print("before request")         # runs before the view
        response = self.get_response(request)
        print("after response")         # runs after the view
        return response
