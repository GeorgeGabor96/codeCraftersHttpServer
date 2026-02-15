from typing import List

class RequestLine:
    def __init__(self, request_line: str):
        tokens = request_line.split(' ')

        assert len(tokens) == 3, f'Invalid request line {request_line}'

        self.method = tokens[0]
        self.request_target = tokens[1]
        self.http_version = tokens[2]

    def __str__(self):
        return f'HTTP Method {self.method}\n' +\
            f'Request Target {self.request_target}\n' +\
            f'HTTP Version {self.http_version}\n\n'

class RequestHeader:
    def __init__(self, key: str, value: str):
        self.key = key
        self.value = value

    def __str__(self):
        return f'{self.key}: {self.value}\n'

class RequestHeaders:
    def __init__(self):
        self.headers = []

    def add_header(self, header_line: str):
        tokens = header_line.split(': ')
        header = RequestHeader(key=tokens[0], value=tokens[1])
        self.headers.append(header)

    def __str__(self):
        result = ''
        for header in self.headers:
            result += str(header)
        result += '\n'
        return result

class RequestBody:
    def __init__(self, content: str):
        self.content = content

    def __str__(self):
        return f'{self.content}'

class Request:
    def __init__(self, request_bytes: bytes):
        request_str = request_bytes.decode(encoding='utf-8')
        tokens = request_str.split('\r\n')

        request_line = RequestLine(tokens[0])
        request_headers = RequestHeaders()

        i = 1
        for i in range(1, len(tokens)):
            if tokens[i] == '':
                break

            request_headers.add_header(tokens[i])

        request_body = RequestBody(tokens[-1])

        self.request_line = request_line
        self.request_headers = request_headers
        self.request_body = request_body

    def __str__(self):
        result = str(self.request_line) +\
            str(self.request_headers) +\
            str(self.request_body)
        return result

    def get_accepted_encodings(self) -> List[str]:
        result = []
        for header in self.request_headers.headers:
            if header.key.lower() == 'accept-encoding':
                tokens = header.value.split(',')
                for token in tokens:
                    result.append(token.strip())
                break
        return result
