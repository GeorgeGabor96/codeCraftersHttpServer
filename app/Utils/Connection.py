from .. import HttpRequest
from .. import HttpResponse

def check_connection_closure(request: HttpRequest, response: HttpResponse) -> bool:
    for header in request.request_headers.headers:
        if header.key.lower() == 'connection':
            value = header.value.strip()

            if value.lower() == 'close':
                header = HttpResponse.ResponseHeader('Connection', 'close')
                response.response_headers.add_header(header)

                return False

    return True