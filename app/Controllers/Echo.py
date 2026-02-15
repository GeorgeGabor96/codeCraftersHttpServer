from typing import List
from .. import HttpRequest
from .. import HttpResponse

# note: /echo/{str}
def handle_echo(request: HttpRequest, tokens: List[str]) -> HttpResponse:
    # assume for now that its exactly this format /echo/{str}
    assert len(tokens) == 2
    data = tokens[1]
    response = HttpResponse.get_200_plain_text_response(data)
    return response