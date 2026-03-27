"""
A Simple server used to show altair graphics from a prompt or script.

This is adapted from the mpld3 package; see
https://github.com/mpld3/mpld3/blob/master/mpld3/_server.py
"""
import itertools
import random
import socket
import sys
import threading
import webbrowser
from http import server
from io import BytesIO as IO
JUPYTER_WARNING = "\nNote: if you're in the Jupyter notebook, Chart.serve() is not the best\n      way to view plots. Consider using Chart.display().\nYou must interrupt the kernel to cancel this command.\n"

class MockRequest:

    def makefile(self, *args, **kwargs):
        pass

    def sendall(self, response):
        pass

class MockServer:

    def __init__(self, ip_port, Handler):
        Handler(MockRequest(), ip_port[0], self)

    def serve_forever(self):
        pass

    def server_close(self):
        pass

def generate_handler(html, files=None):
    pass

def find_open_port(ip, port, n=50):
    """Find an open port near the specified port."""
    pass

def serve(html, ip='127.0.0.1', port=8888, n_retries=50, files=None, jupyter_warning=True, open_browser=True, http_server=None) -> None:
    """
    Start a server serving the given HTML, and (optionally) open a browser.

    Parameters
    ----------
    html : string
        HTML to serve
    ip : string (default = '127.0.0.1')
        ip address at which the HTML will be served.
    port : int (default = 8888)
        the port at which to serve the HTML
    n_retries : int (default = 50)
        the number of nearby ports to search if the specified port is in use.
    files : dictionary (optional)
        dictionary of extra content to serve
    jupyter_warning : bool (optional)
        if True (default), then print a warning if this is used within Jupyter
    open_browser : bool (optional)
        if True (default), then open a web browser to the given HTML
    http_server : class (optional)
        optionally specify an HTTPServer class to use for showing the
        figure. The default is Python's basic HTTPServer.
    """
    pass