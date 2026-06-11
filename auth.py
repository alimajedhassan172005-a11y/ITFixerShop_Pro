from db import get_conn


def check_login(username: str, password: str):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT id, username, role FROM users WHERE username=? AND password=?",
            (username.strip(), password.strip())
        ).fetchone()
        return dict(row) if row else None
