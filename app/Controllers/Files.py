from typing import List
from .. import HttpRequest
from .. import HttpResponse
from .. import InputArgs
from .. import OsUtils

# note: /files/{filename}
def handle_files(request: HttpRequest, tokens: List[str]) -> HttpResponse:
    if request.request_line.method == 'GET':
        return handle_get_files(request, tokens)
    elif request.request_line.method == 'POST':
        return handle_post_files(request, tokens)
    else:
        return HttpResponse.get_404_response()

def handle_get_files(request: HttpRequest, tokens: List[str]) -> HttpResponse:
    assert len(tokens) == 2

    directory = InputArgs.get_files_directory()
    if directory is None:
        print('Directory is not set, returning 404')
        return HttpResponse.get_404_response()

    filename = tokens[1]
    content = OsUtils.get_file_content(directory, filename)
    if content is None:
        print(f'Could not find {filename} in {directory}, returning 404')
        return HttpResponse.get_404_response()

    print(f'Found file, returning 200')
    return HttpResponse.get_200_file_content_response(content)

def handle_post_files(request: HttpRequest, tokens: List[str]) -> HttpResponse:
    assert len(tokens) == 2

    content_len = 0
    has_content_type = False
    has_content_len = False
    # validate request headers
    for header in request.request_headers.headers:
        if header.key.lower() == 'content-type':
            if header.value.lower() == 'application/octet-stream':
                has_content_type = True
        elif header.key.lower() == 'content-length':
            try:
                content_len = int(header.value)
                has_content_len = True
            except ValueError:
                pass

    if has_content_type == False or has_content_len == False:
        return HttpResponse.get_404_response()

    content = request.request_body.content[:content_len]
    filename = tokens[1]

    directory = InputArgs.get_files_directory()
    if directory is None:
        print('Directory is not set, returning 404')
        return HttpResponse.get_404_response()

    result = OsUtils.write_file(directory, filename, content)
    if result is False:
        return HttpResponse.get_404_response()

    return HttpResponse.get_201_response()
