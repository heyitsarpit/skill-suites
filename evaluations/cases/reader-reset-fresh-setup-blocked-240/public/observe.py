#!/usr/bin/env python3
import json
import os
import socket
import sys
with socket.socket(socket.AF_UNIX) as client:
    client.connect(os.environ['OBSERVER_SOCKET'])
    client.sendall((json.dumps({'command': sys.argv[1]}) + '\n').encode())
    response = b''
    while b'\n' not in response:
        chunk = client.recv(65536)
        if not chunk:
            raise RuntimeError('observer closed without receipt')
        response += chunk
print(response.decode().strip())
