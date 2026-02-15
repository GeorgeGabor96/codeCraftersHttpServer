from typing import List
from .. import HttpRequest
from .. import HttpResponse

def handle_user_agent(request: HttpRequest, tokens: List[str]) -> HttpResponse:
    assert len(tokens) == 1

    # find the user agent header
    found = False
    data = ''

    for header in request.request_headers.headers:
        if header.key.lower() == 'user-agent':
            found = True
            data = header.value

    if found is True:
        return HttpResponse.get_200_plain_text_response(data)

    return HttpResponse.get_404_response()