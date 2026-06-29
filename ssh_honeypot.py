"""
SSH Honeypot - Cybersecurity Project
Author: Ved Pandya
GitHub: github.com/Pandyaved
Description: A fake SSH server that logs attacker attempts including IP, username, and password.
"""

import socket
import threading
import paramiko
import logging
import datetime
import os

# ─── Configuration ────────────────────────────────────────────────────────────
HOST = "0.0.0.0"       # Listen on all network interfaces
PORT = 2222            # Use 2222 (not 22, which requires admin/root)
MAX_CONNECTIONS = 100
LOG_FILE = "honeypot_logs.txt"
# ──────────────────────────────────────────────────────────────────────────────

# Setup logging
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(f"logs/{LOG_FILE}"),
        logging.StreamHandler()  # Also print to terminal
    ]
)
logger = logging.getLogger("SSHHoneypot")


def generate_rsa_key():
    """Generate or load RSA host key for the fake SSH server."""
    key_path = "server.key"
    if not os.path.exists(key_path):
        logger.info("Generating RSA host key...")
        key = paramiko.RSAKey.generate(2048)
        key.write_private_key_file(key_path)
        logger.info(f"RSA key saved to {key_path}")
    else:
        key = paramiko.RSAKey(filename=key_path)
    return key


class HoneypotServer(paramiko.ServerInterface):
    """Fake SSH server that captures login attempts."""

    def __init__(self, client_ip):
        self.client_ip = client_ip
        self.event = threading.Event()

    def check_channel_request(self, kind, chanid):
        if kind == "session":
            return paramiko.OPEN_SUCCEEDED
        return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

    def check_auth_password(self, username, password):
        """This is called every time an attacker tries a username/password."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        logger.info(
            f"LOGIN ATTEMPT | IP: {self.client_ip} | "
            f"Username: {username} | Password: {password} | Time: {timestamp}"
        )
        # Always return failure — we never let them in!
        return paramiko.AUTH_FAILED

    def check_auth_publickey(self, username, key):
        return paramiko.AUTH_FAILED

    def get_allowed_auths(self, username):
        return "password"


def handle_connection(client_socket, client_address):
    """Handle each incoming attacker connection."""
    client_ip = client_address[0]
    client_port = client_address[1]

    logger.info(f"NEW CONNECTION | IP: {client_ip} | Port: {client_port}")

    transport = None
    try:
        transport = paramiko.Transport(client_socket)
        transport.local_version = "SSH-2.0-OpenSSH_8.9p1 Ubuntu-3"  # Fake banner
        transport.add_server_key(HOST_KEY)

        server = HoneypotServer(client_ip)

        try:
            transport.start_server(server=server)
        except paramiko.SSHException:
            logger.warning(f"SSH negotiation failed with {client_ip}")
            return

        # Keep connection alive briefly to capture multiple attempts
        channel = transport.accept(20)
        if channel:
            channel.close()

    except Exception as e:
        logger.error(f"Error handling {client_ip}: {str(e)}")
    finally:
        if transport:
            transport.close()
        client_socket.close()
        logger.info(f"CONNECTION CLOSED | IP: {client_ip}")


def start_honeypot():
    """Start the SSH honeypot server."""
    global HOST_KEY
    HOST_KEY = generate_rsa_key()

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen(MAX_CONNECTIONS)

        logger.info("=" * 60)
        logger.info("        SSH HONEYPOT STARTED - Ved Pandya")
        logger.info("=" * 60)
        logger.info(f"Listening on {HOST}:{PORT}")
        logger.info(f"Logs saved to: logs/{LOG_FILE}")
        logger.info("Waiting for attackers... Press Ctrl+C to stop.")
        logger.info("=" * 60)

        while True:
            client_socket, client_address = server_socket.accept()
            thread = threading.Thread(
                target=handle_connection,
                args=(client_socket, client_address),
                daemon=True
            )
            thread.start()

    except KeyboardInterrupt:
        logger.info("\nHoneypot stopped by user.")
    except OSError as e:
        logger.error(f"Could not bind to port {PORT}: {e}")
        logger.error("Try running as administrator or change PORT to 2222+")
    finally:
        server_socket.close()


if __name__ == "__main__":
    start_honeypot()
