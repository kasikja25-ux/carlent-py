# Echo server program
import socket

class Request:
    def __init__(self, data):
        first_line = data.splitlines()[0]
        self.method, self.path, self.version = first_line.split(" ")

class Response:
    def __init__(self, body, status="200 OK"):
        self.body = body
        self.status = status

    def to_bytes(self):
        body = self.body.encode()
        head = (
            f"HTTP/1.1 {self.status}\r\n"
            f"Content-Type: text/html\r\n"
            f"Content-Length: {len(body)}\r\n"
            "connection: close\r\n\r\n"
        )
        return head.encode() + body

def home(request):
    return Response("<h2>home</h2>")

def about(request): 
    return Response("<h2>about</h2>")

def moto(request): 
    return Response("<h2>moto</h2>")

PATHS = {
    "GET /": {
        "name": "home",
        "func": lambda params:home(params),
    },
    "GET /about": {
        "name": "about",
        "func": lambda params:about(params),
    },
    "GET /moto/1": {
        "name": "moto",
        "func": lambda params:moto(params),
    }
}

HOST = '127.0.0.1'                 # Symbolic name meaning all available interfaces
PORT = 8080         # Arbitrary non-privileged port
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: # with je spojeni dvou funkci open() a defer close()
    s.bind((HOST, PORT))
    s.listen(1)
    conn, addr = s.accept()
    with conn:
        print('Connected by', addr)
        while True:
            data = conn.recv(1024)
            if not data: break
            request = Request(data.decode())   # misto rucniho parsovani
            print(request.method, request.path, request.version)

            key = f"{request.method} {request.path}"

            if key in PATHS:
                response = PATHS[key]["func"](request)
            else:
                response = Response("<h2>Nenalezeno</h2>", "404 Not Found")

            conn.sendall(response.to_bytes())


            

                
                


            

            
            

            



# Host 127.0.0.1 => chceme ho zapnout pro tuto adresu (loopback)
# Port 80 protoze to je HTTP standart (po pripade 8080)

# GET / HTTP/1.1
# Host: localhost
# Connection: keep-alive
# Cache-Control: max-age=0
# sec-ch-ua: "Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"
# sec-ch-ua-mobile: ?0
# sec-ch-ua-platform: "Windows"
# Upgrade-Insecure-Requests: 1
# User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36
# Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
# Sec-Fetch-Site: none
# Sec-Fetch-Mode: navigate
# Sec-Fetch-User: ?1
# Sec-Fetch-Dest: document
# Accept-Encoding: gzip, deflate, br, zstd
# Accept-Language: cs-CZ,cs;q=0.9