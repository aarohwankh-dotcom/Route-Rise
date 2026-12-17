
#!/bin/bash
cd "$(dirname "$0")"
echo "Starting RouteRise Ahmedabad Live Demo at http://127.0.0.1:8765 ..."
open "http://127.0.0.1:8765"
python3 server.py
