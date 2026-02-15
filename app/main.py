import socket  # noqa: F401
import threading
from . import HttpRequest
from . import HttpResponse
from . import InputArgs
from . import OsUtils
from .Controllers import Echo, Files, UserAgent
from .Utils import Encoding
from .Utils import Connection

def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    server_socket = socket.create_server(("localhost", 4221), reuse_port=False)

    while True:
        (conn_socket, addr) = server_socket.accept() # wait for client

        # spawn a thread for each connection
        # note probably a thread pool is better
        threading.Thread(target=process_connection, args=(conn_socket,)).start()

def process_connection(conn_socket):
    while True:
        if handle_request(conn_socket) == False:
            break

def handle_request(conn_socket):
    request_bytes = conn_socket.recv(1024)
    if len(request_bytes) == 0:
        return False

    request = HttpRequest.Request(request_bytes)

    tokens = request.request_line.request_target.split('/')[1:]
    # note first token is empty

    # Route matching
    if tokens[0] == 'echo':
        response = Echo.handle_echo(request, tokens)

    elif tokens[0] == 'files':
        response = Files.handle_files(request, tokens)

    elif tokens[0] == 'user-agent':
        response = UserAgent.handle_user_agent(request, tokens)

    elif tokens[0] == '':
        response = HttpResponse.get_200_response()
    else:
        response = HttpResponse.get_404_response()

    result = True
    if Encoding.encode_response(request, response) is False:
        result = False

    if Connection.check_connection_closure(request, response) is False:
        result = False

    conn_socket.send(response.get_bytes())
    if result == False:
        conn_socket.close()
    return result

if __name__ == "__main__":
    main()
