"""
    1. - Criando o socket.
        -   AF_INET: utiliza IPv4.
        -   SOCK_STREAM: utiliza TCP.

    2. - Associando endereço e porta.
        -   server.bind((HOST, PORT))
    3. Colocando o servidor em escuta
        -   server.listen()

    4. Aceitando conexões.
        - connection, address = server.accept()

    5. Recebendo dados.
        - data = connection.recv(1024)
    
    Recebe até 1024 bytes,
    TCP é um fluxo de bytes, não um protocolo de mensagens. Essa primeira implementação é 
    propositalmente simplificada.
"""

import socket

HOST = "127.0.0.1"
PORT = 8080

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        server.bind((HOST, PORT))
        server.listen()

        print(f"TCP Server listening on {HOST}:{PORT}")

        while True:
            connection, address = server.accept()

            with connection:
                print(f"Connection received from {address}")

                data = connection.recv(1024)

                if not data:
                    continue
                
                print(f"Received: {data!r}")

                response = b"Message recevied successfully!"

                connection.sendall(response)

if __name__ == "__main__":
    start_server()