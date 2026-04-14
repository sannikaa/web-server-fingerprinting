import socket
import ssl
import time


def grab_banner(host, port, use_ssl=False):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)

        if use_ssl:
            context = ssl._create_unverified_context()
            s = context.wrap_socket(s, server_hostname=host)

        s.connect((host, port))

        request = f"HEAD / HTTP/1.1\r\nHost: {host}\r\n\r\n"
        s.send(request.encode())

        response = s.recv(4096).decode(errors="ignore")
        s.close()

        return response

    except Exception as e:
        return f"Error: {e}"


def extract_server(response):
    if not response:
        return "No response"

    for line in response.split("\n"):
        if "Server:" in line:
            return line.strip()

    return "Server header not found"


def identify_server(server_line):
    if "Apache" in server_line:
        return "Apache"
    elif "nginx" in server_line:
        return "Nginx"
    elif "IIS" in server_line:
        return "Microsoft IIS"
    elif "cloudflare" in server_line:
        return "Cloudflare (CDN)"
    elif "gws" in server_line:
        return "Google Web Server"
    elif "ECS" in server_line:
        return "Amazon Web Services"
    else:
        return "Unknown"


def extract_version(server_line):
    parts = server_line.split("/")
    if len(parts) > 1:
        return parts[1]
    return "Not found"


def scan_target(host, port):
    print("\n====================================")
    print("Target:", host)
    print("====================================")

    use_ssl = (port == 443)

    start = time.time()

    response = grab_banner(host, port, use_ssl)

    end = time.time()

    server_line = extract_server(response)
    server_type = identify_server(server_line)
    version = extract_version(server_line)

    print("Server Line :", server_line)
    print("Server Type :", server_type)
    print("Version     :", version)
    print("Response Time:", round(end - start, 4), "seconds")


def main():
    print("Web Server Fingerprinting Tool")

    choice = input("1. Single target\n2. Multiple targets\nChoose option: ")

    if choice == "1":
        host = input("Enter host: ")
        port = int(input("Enter port (80/443/8080): "))
        scan_target(host, port)

    elif choice == "2":
        sites = ["google.com", "example.com", "github.com"]
        port = int(input("Enter port for all sites (80 or 443): "))

        for site in sites:
            scan_target(site, port)

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()