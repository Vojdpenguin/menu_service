class BuildVersionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        build_version = request.headers.get('Build-Version')
        request.build_version = build_version
        return self.get_response(request)
