class ResponseLine:
    def __init__(self, protocol: str, code: int, code_str: str):
        self.protocol = protocol
        self.code = code
        self.code_str = code_str

    def __str__(self):
        return f'{self.protocol} {self.code} {self.code_str}'

class ResponseHeader:
    def __init__(self, key: str, value: str):
        self.key = key
        self.value = value

    def __str__(self):
        return f'{self.key}: {self.value}'

class ResponseHeaders:
    def __init__(self):
        self.headers = []

    def add_header(self, header: ResponseHeader):
        # if header is already present, overwrite it
        for existing_header in self.headers:
            if existing_header.key.lower() == header.key.lower():
                existing_header.key = header.key
                existing_header.value = header.value
                return # nothing to do
        self.headers.append(header)

    def __str__(self):
        result = ''
        for header in self.headers:
            result += f'{str(header)}\r\n'
        return result

class ResponseBody:
    def __init__(self, value: str):
        self.value = value.encode('utf-8')

    def __str__(self):
        return f'{self.value.decode()}'

class Response:
    def __init__(self,
            repsonse_line: ResponseLine,
            response_headers: ResponseHeaders,
            response_body: ResponseBody):
        self.response_line = repsonse_line
        self.response_headers = response_headers
        self.response_body = response_body

    def __str__(self):
        return f'{str(self.response_line)}\r\n' +\
            f'{str(self.response_headers)}\r\n' +\
            f'{str(self.response_body)}'

    def get_bytes(self):
        result_antet = f'{str(self.response_line)}\r\n' + f'{str(self.response_headers)}\r\n'
        result = result_antet.encode('utf-8') + self.response_body.value
        return result

def get_200_response():
    response_line = ResponseLine(protocol='HTTP/1.1', code=200, code_str='OK')
    response_headers = ResponseHeaders()
    response_body = ResponseBody('')

    response = Response(response_line, response_headers, response_body)
    return response

def get_201_response():
    response_line = ResponseLine(protocol='HTTP/1.1', code=201, code_str='Created')
    response_headers = ResponseHeaders()
    response_body = ResponseBody('')

    response = Response(response_line, response_headers, response_body)
    return response

def get_404_response():
    response_line = ResponseLine(protocol='HTTP/1.1', code=404, code_str='Not Found')
    response_headers = ResponseHeaders()
    response_body = ResponseBody('')

    response = Response(response_line, response_headers, response_body)
    return response

def get_200_plain_text_response(text: str):
    response_line = ResponseLine(protocol='HTTP/1.1', code=200, code_str='OK')
    response_headers = ResponseHeaders()
    response_headers.add_header(ResponseHeader('Content-Type', 'text/plain'))
    response_headers.add_header(ResponseHeader('Content-Length', f'{len(text)}'))
    response_body = ResponseBody(text)

    response = Response(response_line, response_headers, response_body)
    return response

def get_200_file_content_response(content: str):
    response_line = ResponseLine(protocol='HTTP/1.1', code=200, code_str='OK')
    response_headers = ResponseHeaders()
    response_headers.add_header(ResponseHeader('Content-Type', 'application/octet-stream'))
    response_headers.add_header(ResponseHeader('Content-Length', f'{len(content)}'))
    response_body = ResponseBody(content)

    response = Response(response_line, response_headers, response_body)
    return response