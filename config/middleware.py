from django.http import HttpResponseForbidden
from django.http import HttpResponseNotAllowed
from django.http import HttpResponse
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
class RequestMethodMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        if request.path=='/courses/' and request.method != 'GET':
            return HttpResponseNotAllowed(['GET'])
        response=self.get_response(request)
        return response
import time
class RequestTimingMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        start_time=time.time()
        response=self.get_response(request)
        end_time=time.time()
        duration=end_time-start_time
        print(f"request processing time:{duration:4f}seconds")
        return response
class CustomHeaderMiddleware:
    def __init__(self,get_response):
        self.get_respone=get_response
    def __call__(self,request):
        response=self.get_respone(request)
        response['X-LearnHub']='custom Middleware Active'
        return response
class ExceptionHandlingMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        try:
            response=self.get_response(request)
            return response
        except Exception as e:
            print("Exception occured:",e)
            return HttpResponse(
                "something went wrong please try again later.",
                status=500
            )