import http.server
import socketserver

# --- Configuration ---
# Set the port number for the server to run on
PORT = 8000
# Define the HTML content to be served
HELLO_HTML = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Vanilla Python Server</title>
    <style>
        body { font-family: sans-serif; text-align: center; margin-top: 50px; background-color: #f4f4f4; }
        h1 { color: #007bff; }
    </style>
</head>
<body>
    <h1>🌟 Hello from Vanilla Python!</h1>
    <p>This web page is served directly using Python's built-in <code>http.server</code> module.</p>
	<p>The time is: <span id="time"></span></p>
	<script>
		function updateTime() {
			document.getElementById('time').innerHTML = new Date().toLocaleTimeString();
		}
		updateTime();
	</script>
</body>
</html>
"""

# --- Custom Request Handler ---
# Create a custom handler inheriting from SimpleHTTPRequestHandler
class CustomHandler(http.server.SimpleHTTPRequestHandler):
    
    # Override the method that handles GET requests
    def do_GET(self):
        # Only handle requests for the root path ('/')
        if self.path == '/':
            # 1. Send the response status code (200 = OK)
            self.send_response(200)
            
            # 2. Send the required headers
            # Tell the browser that the content is HTML
            self.send_header("Content-type", "text/html")
            # End the headers section
            self.end_headers()
            
            # 3. Write the actual content to the response body
            # The content must be converted to bytes using .encode()
            self.wfile.write(HELLO_HTML.encode('utf-8'))
        
        else:
            # For any other path, send a 404 Not Found error
            self.send_error(404)

# --- Server Execution ---
# Create a custom TCPServer class that allows port reuse
class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

# Try to start the server with error handling
try:
    with ReusableTCPServer(("", PORT), CustomHandler) as httpd:
        print(f"✅ Vanilla Python server started at http://localhost:{PORT}")
        print("Press Ctrl+C to stop.")
        
        # Keep the server running until interrupted
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped.")
            httpd.server_close()

except OSError as e:
    if e.errno == 48:  # Address already in use
        print(f"❌ Error: Port {PORT} is already in use!")
        print("💡 Solutions:")
        print("   1. Wait a few seconds and try again")
        print("   2. Kill the existing process: lsof -ti:8000 | xargs kill")
        print("   3. Use a different port by changing the PORT variable")
        print(f"   4. Check what's using the port: lsof -i :{PORT}")
    else:
        print(f"❌ Server error: {e}")