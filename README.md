# Web Server Fingerprinting Tool

## Description
This project is a socket programming-based client-server application that performs web server fingerprinting. It identifies the type of server by analyzing HTTP response headers.

## Features
- TCP client-server communication
- HTTP and HTTPS support using SSL
- Banner grabbing
- Server identification using pattern matching
- Performance measurement (response time)
- Multi-target scanning

## How it works
The client sends an HTTP HEAD request to the server and receives response headers. It extracts the "Server" field and identifies the server type.

## Technologies Used
- Python
- Socket Programming
- SSL (Secure Socket Layer)

## How to Run

### Start Server
```bash
python3 server.py