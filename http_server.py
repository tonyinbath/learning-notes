from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


HOST = "127.0.0.1"
PORT = 8000


class ServerHandler(SimpleHTTPRequestHandler):
    """Serve the repository directory over HTTP."""


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), ServerHandler)
    print(f"Serving HTTP on http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server")
    finally:
        server.server_close()
