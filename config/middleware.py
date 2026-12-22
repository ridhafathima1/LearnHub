from django.http import HttpResponseForbidden
from django.http import HttpResponseNotAllowed
class RequestLoggingMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        print("requested URL:",request.path)
        response=self.get_response(request)
        return response
class AuthenticationCheckMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        if request.path=='/admin/' and not request.user.is_authenticated:
            return HttpResponseForbidden("you must login to access this page")
        response=self.get_response(request)
        return response
class RequestMeethodMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        if request.path=='/courses/' and request.method != 'GET':
            return HttpResponseNotAllowed(['GET'])
        response=self.get_response(request)
        return response