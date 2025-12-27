#!/usr/bin/env python3
import os
import socket
import signal
import time
import sys

print("[sidecar] Starting sidecar...")

try:
    from kazoo.client import KazooClient
    from kazoo.protocol.states import KazooState
    print("[sidecar] kazoo imported")
except ImportError as e:
    print(f"[sidecar] ERROR: kazoo not installed: {e}")
    sys.exit(1)

ZK_HOSTS = os.getenv("ZK_HOSTS", "localhost:2181")
HOSTNAME = os.getenv("SERVICE_HOST", socket.gethostname())
BACKEND_PORT = os.getenv("BACKEND_PORT", 8000)
FRONTEND_PORT = os.getenv("FRONTEND_PORT", 80)

BACKEND_SERVICE_PATH = os.getenv("BACKEND_SERVICE_PATH", "/services/backend")
FRONTEND_SERVICE_PATH = os.getenv("FRONTEND_SERVICE_PATH", "/services/frontend")

print(f"[sidecar] ZK_HOSTS={ZK_HOSTS}")
print(f"[sidecar] SERVICE_HOST={HOSTNAME}")

zk = None
backend_node_path = None

def connect_zookeeper():
    global zk
    print(f"[sidecar] Connecting to {ZK_HOSTS}...")
    zk = KazooClient(hosts=ZK_HOSTS)
    zk.start()
    print("[sidecar] ZooKeeper connected!")
    
    # Ждём полной готовности
    for i in range(10):
        if zk.connected:
            print("[sidecar] ZooKeeper ready!")
            break
        print(f"[sidecar] Waiting for connection... {i+1}/10")
        time.sleep(1)
    else:
        print("[sidecar] ZooKeeper connection timeout!")
        sys.exit(1)

def register_backend():
    global backend_node_path
    node_path = f"{BACKEND_SERVICE_PATH}/{HOSTNAME}:{BACKEND_PORT}"
    try:
        # makepath=True создаст все родительские пути автоматически
        zk.create(node_path, value=b"ok", ephemeral=True, makepath=True)
        backend_node_path = node_path
        print(f"[sidecar] ✅ Backend REGISTERED: {node_path}")
    except Exception as e:
        print(f"[sidecar] ❌ Backend registration FAILED: {e}")


def register_frontend():
    global frontend_node
    node_path = f"{FRONTEND_SERVICE_PATH}/{HOSTNAME}:{FRONTEND_PORT}"
    try:
        zk.create(node_path, value=b"ok", ephemeral=True, makepath=True)
        frontend_node = node_path
        print(f"[sidecar] ✅ Frontend: {node_path}")
    except Exception as e:
        print(f"[sidecar] ❌ Frontend FAILED: {e}")


def main():
    def cleanup(signum=None, frame=None):
        print(f"[sidecar] Shutdown signal {signum}")
        if zk:
            zk.stop()
        sys.exit(0)
    
    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)

    connect_zookeeper()
    register_backend()
    register_frontend()

    
    print("[sidecar] 🚀 Sidecar running OK!")
    print(f"[sidecar] Check ZK: zkCli.sh -server 158.160.6.146:2181 ls /services/backend")
    print(f"[sidecar] Frontend: zkCli.sh ls /services/frontend")

    
    while True:
        time.sleep(10)
        print("[sidecar] Still alive...")

if __name__ == "__main__":
    main()
