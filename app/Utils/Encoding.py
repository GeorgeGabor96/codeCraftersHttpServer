from .. import HttpRequest
from .. import HttpResponse

from typing import List
import gzip

def encode_response(request: HttpRequest, response: HttpResponse) -> bool:
    encodings = request.get_accepted_encodings()

    compressed_body = response.response_body.value
    compressed_len = len(compressed_body)

    for encoding in encodings:
        # only gzip is supported now
        if encoding.lower() == 'gzip':
            response_body = response.response_body.value

            compressed_body = gzip.compress(response_body)
            compressed_len = len(compressed_body)

            header = HttpResponse.ResponseHeader('Content-Encoding', 'gzip')
            response.response_headers.add_header(header)
            break

    # set the compressed body and add body lenght header
    response.response_body.value = compressed_body
    header = HttpResponse.ResponseHeader('Content-Length', str(compressed_len))
    response.response_headers.add_header(header)

    return True
