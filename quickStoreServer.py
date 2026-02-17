from databaseManager import DatabaseManager
import socket
import select
import threading
import os
import traceback

def readFile(path):
    contents = None
    if os.path.exists(path):
        f = open(path, "rb")
        contents = f.read()
        f.close()
    return contents

def readTemplate(path, data):
    with open(path, "r") as f:
        html = f.read()
    for key, value in data.items():
        html = html.replace("{{" + key + "}}", str(value))
        
    return html.encode()


def httpResponse(sock, html, status="200 OK"):
    body = html
    bodyLength = len(body)
    response = (
        f"HTTP /1.1 {status}\r\n"
        f"Content-Length:{bodyLength}\r\n"
        "Connection: close\r\n"
        "\r\n").encode("utf-8") + body
    sock.sendall(response)


def jsonResponse(sock, json, status="200 OK"):
    bodyLength = len(json)
    response = (
        f"HTTP /1.1 {status}\r\n"
        f"Content-Type: application/json\r\n"
        f"Content-Length:{bodyLength}\r\n"
        "\r\n" + json
    )
    sock.sendall(response.encode("utf-8"))


def sendProductInfo(sock):
    products = databaseManager.getProducts()
    jsonResponse(sock, products)


def sendProductPage(sock, id):
    prods = databaseManager.getProduct(id)
    html = readTemplate("static/product.html", prods)
    httpResponse(sock, html)


def handleRequest(request):
    data = request.recv(1024).decode()

    message = data.split("\r\n")[0].split(" ")
    messageType ,apiRequest = message[0], message[1]
    
    
    if messageType == "GET":

        if apiRequest == "/":
            
            serveStatic(request, apiRequest + "index.html")

        elif "/product/" in apiRequest:
            formatted_apiRequest = apiRequest.replace("/product/","")
            
            if "id=" in formatted_apiRequest:
                id = formatted_apiRequest.replace("id=","")
                sendProductPage(request, id)
                
            elif formatted_apiRequest == "":
                sendProductInfo(request)
            
            else:
                serveStatic(request, formatted_apiRequest)
            
        elif "/cart" in apiRequest:
            formatted_apiRequest = apiRequest.replace("/cart","")
            
            serveStatic(request, apiRequest)
            
        else:
            serveStatic(request, apiRequest)
        
    request.shutdown(socket.SHUT_RDWR)
    
    
def serveStatic(sock, uri):
    body = readFile("static/" + uri)
    if body != None:
        httpResponse(sock, body)
    else:
        body = readFile("static/" + uri + ".html")
        if body != None:
            httpResponse(sock, body)
            



    
databaseManager = DatabaseManager()
SERVER_ADDRESS = ("localhost",8080)

print(f"Server started at http://www.{SERVER_ADDRESS[0]}:{SERVER_ADDRESS[1]}")

def thread(sock):
    try:
        sock.settimeout(5.0)
        handleRequest(sock)
        sock.close()
    except Exception as e:
        print("thread error:", e.args)
        traceback.print_exc()

    


with socket.socket(socket.AF_INET, socket.SOCK_STREAM)as s:
    
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(SERVER_ADDRESS)
    s.listen(5)

    recv = [s]
    while True:
        try:
            recv_ready, _, _ = select.select(recv, [],[])
            for sock in recv_ready:
                if sock is s:
                    newConnection, address = s.accept()
                    recv.append(newConnection)
                else:
                    recv.remove(sock)
                    t = threading.Thread(target= thread ,args = (sock,), daemon=True)
                    t.start()
        except OSError as e:
            print("Socket error: ", e)
    