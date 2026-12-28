import socket
import struct
import threading


def _read_packet(conn):
    size = struct.unpack("<i", conn.recv(4))[0]
    data = b""
    while len(data) < size:
        data += conn.recv(size - len(data))
    rid, ptype = struct.unpack("<ii", data[:8])
    return rid, ptype, data[8:-2].decode()


def _packet(rid, ptype, body):
    data = struct.pack("<ii", rid, ptype) + body.encode() + b"\x00\x00"
    return struct.pack("<i", len(data)) + data


def fake_server(password):
    """Servidor RCON mínimo que responde como Minecraft."""
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)

    def run():
        conn, _ = srv.accept()
        with conn:
            while True:
                try:
                    rid, ptype, body = _read_packet(conn)
                except (struct.error, OSError):
                    return
                if ptype == 3:
                    conn.sendall(_packet(rid if body == password else -1, 2, ""))
                elif ptype == 2:
                    conn.sendall(_packet(rid, 0, f"eco: {body}"))

    threading.Thread(target=run, daemon=True).start()
    return srv.getsockname()[1]


def test_auth_y_comando(mcctl):
    port = fake_server("secreto")
    r = mcctl.RCON("127.0.0.1", port, "secreto")
    ok, msg = r.connect()
    assert ok and msg == "OK"
    assert r.command("list") == "eco: list"
    r.close()
    assert r.sock is None


def test_password_incorrecta(mcctl):
    port = fake_server("secreto")
    r = mcctl.RCON("127.0.0.1", port, "otra")
    ok, _ = r.connect()
    assert not ok
    assert not r.authed
    r.close()


def test_conexion_rechazada(mcctl):
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    ok, err = mcctl.RCON("127.0.0.1", port, "x").connect()
    assert not ok and err
