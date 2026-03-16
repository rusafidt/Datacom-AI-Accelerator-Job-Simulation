from html import escape
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from kudos_service import KudosService


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "kudos.db"
service = KudosService(DB_PATH)
service.initialize()


def page_template(title, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <style>
    :root {{
      --bg: #f6f1e8;
      --panel: #fffaf2;
      --ink: #1f2a1f;
      --muted: #5f6b5f;
      --accent: #1e6f5c;
      --accent-2: #ef8354;
      --line: #d8cdbd;
      --danger: #a33434;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Georgia, "Times New Roman", serif;
      color: var(--ink);
      background:
        radial-gradient(circle at top right, rgba(239, 131, 84, 0.25), transparent 35%),
        linear-gradient(180deg, #f4efe5 0%, var(--bg) 100%);
    }}
    .wrap {{
      max-width: 1080px;
      margin: 0 auto;
      padding: 32px 20px 48px;
    }}
    .hero {{
      display: flex;
      justify-content: space-between;
      gap: 24px;
      align-items: end;
      margin-bottom: 28px;
    }}
    h1, h2 {{ margin: 0 0 12px; }}
    h1 {{
      font-size: clamp(2rem, 5vw, 3.8rem);
      letter-spacing: -0.03em;
    }}
    p {{ color: var(--muted); line-height: 1.5; }}
    .nav a {{
      text-decoration: none;
      color: var(--accent);
      font-weight: 700;
      margin-left: 16px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: minmax(280px, 360px) 1fr;
      gap: 24px;
    }}
    .card {{
      background: rgba(255, 250, 242, 0.96);
      border: 1px solid var(--line);
      border-radius: 18px;
      padding: 22px;
      box-shadow: 0 10px 30px rgba(43, 54, 45, 0.08);
    }}
    label {{
      display: block;
      font-size: 0.92rem;
      font-weight: 700;
      margin: 14px 0 6px;
    }}
    select, textarea, button {{
      width: 100%;
      border-radius: 12px;
      border: 1px solid #c9baa7;
      padding: 12px;
      font: inherit;
    }}
    textarea {{
      min-height: 120px;
      resize: vertical;
    }}
    button {{
      cursor: pointer;
      background: var(--accent);
      color: white;
      border: none;
      font-weight: 700;
      margin-top: 16px;
    }}
    .secondary {{
      background: var(--accent-2);
    }}
    .danger {{
      background: var(--danger);
    }}
    .status {{
      border-radius: 12px;
      padding: 12px 14px;
      margin-bottom: 16px;
      font-weight: 700;
    }}
    .status.ok {{
      background: #e7f6ef;
      color: #215b41;
    }}
    .status.error {{
      background: #fdeceb;
      color: #8f2626;
    }}
    .feed {{
      display: grid;
      gap: 16px;
    }}
    .kudos {{
      padding: 18px;
      border-radius: 16px;
      background: white;
      border: 1px solid var(--line);
    }}
    .meta {{
      display: flex;
      justify-content: space-between;
      gap: 12px;
      color: var(--muted);
      font-size: 0.92rem;
      margin-bottom: 10px;
    }}
    .empty {{
      padding: 28px;
      text-align: center;
      border: 1px dashed var(--line);
      border-radius: 16px;
      color: var(--muted);
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.96rem;
    }}
    th, td {{
      padding: 12px 10px;
      border-bottom: 1px solid var(--line);
      vertical-align: top;
      text-align: left;
    }}
    .actions {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .actions form {{
      margin: 0;
    }}
    .actions button {{
      width: auto;
      margin-top: 0;
      padding: 10px 12px;
    }}
    .pill {{
      display: inline-block;
      border-radius: 999px;
      padding: 4px 10px;
      font-size: 0.8rem;
      font-weight: 700;
      background: #edf4ee;
      color: #1f684c;
    }}
    .pill.hidden {{
      background: #f8e3df;
      color: #8f2626;
    }}
    @media (max-width: 820px) {{
      .hero {{
        flex-direction: column;
        align-items: flex-start;
      }}
      .nav a {{
        margin-left: 0;
        margin-right: 16px;
      }}
      .grid {{
        grid-template-columns: 1fr;
      }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    {body}
  </div>
</body>
</html>"""


def render_dashboard(status=None, is_error=False):
    users = service.list_users()
    visible_kudos = service.list_visible_kudos()
    user_options = "\n".join(
        f'<option value="{escape(user["id"])}">{escape(user["name"])}</option>'
        for user in users
    )
    status_html = ""
    if status:
        css_class = "error" if is_error else "ok"
        status_html = f'<div class="status {css_class}">{escape(status)}</div>'

    if visible_kudos:
        feed_items = "\n".join(
            f"""
            <article class="kudos">
              <div class="meta">
                <strong>{escape(item["sender_name"])} to {escape(item["recipient_name"])}</strong>
                <span>{escape(item["created_at"][:19].replace("T", " "))} UTC</span>
              </div>
              <div>{escape(item["message"])}</div>
            </article>
            """
            for item in visible_kudos
        )
    else:
        feed_items = '<div class="empty">No kudos yet. Be the first to post one.</div>'

    body = f"""
    <header class="hero">
      <div>
        <p>Datacom Internal Portal</p>
        <h1>Kudos Board</h1>
        <p>Share quick recognition across the team and keep recent appreciation visible on the main dashboard.</p>
      </div>
      <nav class="nav">
        <a href="/">Dashboard</a>
        <a href="/admin">Admin Moderation</a>
      </nav>
    </header>
    <section class="grid">
      <div class="card">
        <h2>Give Kudos</h2>
        <p>Select a colleague, write a short message, and publish it to the public feed.</p>
        {status_html}
        <form method="post" action="/kudos">
          <label for="sender_id">From</label>
          <select id="sender_id" name="sender_id" required>
            <option value="">Select sender</option>
            {user_options}
          </select>
          <label for="recipient_id">To</label>
          <select id="recipient_id" name="recipient_id" required>
            <option value="">Select colleague</option>
            {user_options}
          </select>
          <label for="message">Message</label>
          <textarea id="message" name="message" maxlength="280" required></textarea>
          <button type="submit">Send Kudos</button>
        </form>
      </div>
      <div class="card">
        <h2>Recent Kudos</h2>
        <p>Only visible messages appear here. Hidden items remain available to administrators for review.</p>
        <div class="feed">
          {feed_items}
        </div>
      </div>
    </section>
    """
    return page_template("Kudos Dashboard", body)


def render_admin(status=None):
    all_kudos = service.list_all_kudos()
    status_html = f'<div class="status ok">{escape(status)}</div>' if status else ""

    if all_kudos:
        rows = "\n".join(
            f"""
            <tr>
              <td>{item["id"]}</td>
              <td>{escape(item["sender_name"])}</td>
              <td>{escape(item["recipient_name"])}</td>
              <td>{escape(item["message"])}</td>
              <td>{escape(item["created_at"][:19].replace("T", " "))} UTC</td>
              <td>{"<span class='pill'>Visible</span>" if item["is_visible"] else "<span class='pill hidden'>Hidden</span>"}</td>
              <td>
                <div class="actions">
                  <form method="post" action="/admin/hide">
                    <input type="hidden" name="kudos_id" value="{item["id"]}">
                    <button class="secondary" type="submit">Hide</button>
                  </form>
                  <form method="post" action="/admin/delete">
                    <input type="hidden" name="kudos_id" value="{item["id"]}">
                    <button class="danger" type="submit">Delete</button>
                  </form>
                </div>
              </td>
            </tr>
            """
            for item in all_kudos
        )
        content = f"""
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Sender</th>
              <th>Recipient</th>
              <th>Message</th>
              <th>Created</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>{rows}</tbody>
        </table>
        """
    else:
        content = '<div class="empty">No kudos have been submitted yet.</div>'

    body = f"""
    <header class="hero">
      <div>
        <p>Datacom Internal Portal</p>
        <h1>Admin Moderation</h1>
        <p>Review every kudos message and hide or delete inappropriate content.</p>
      </div>
      <nav class="nav">
        <a href="/">Dashboard</a>
        <a href="/admin">Admin Moderation</a>
      </nav>
    </header>
    <section class="card">
      {status_html}
      {content}
    </section>
    """
    return page_template("Kudos Moderation", body)


class KudosHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)

        if parsed.path == "/":
            status = query.get("status", [None])[0]
            error = query.get("error", [None])[0]
            body = render_dashboard(status=status or error, is_error=bool(error))
            self._send_html(body)
            return

        if parsed.path == "/admin":
            status = query.get("status", [None])[0]
            body = render_admin(status=status)
            self._send_html(body)
            return

        self.send_error(HTTPStatus.NOT_FOUND, "Page not found")

    def do_POST(self):
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        payload = self.rfile.read(length).decode("utf-8")
        form = {key: values[0] for key, values in parse_qs(payload).items()}

        if parsed.path == "/kudos":
            try:
                service.create_kudos(
                    form.get("sender_id", ""),
                    form.get("recipient_id", ""),
                    form.get("message", ""),
                )
                self._redirect("/?status=Kudos+submitted+successfully")
            except ValueError as exc:
                self._redirect(f"/?error={str(exc).replace(' ', '+')}")
            return

        if parsed.path == "/admin/hide":
            service.hide_kudos(int(form.get("kudos_id", "0")))
            self._redirect("/admin?status=Kudos+message+hidden")
            return

        if parsed.path == "/admin/delete":
            service.delete_kudos(int(form.get("kudos_id", "0")))
            self._redirect("/admin?status=Kudos+message+deleted")
            return

        self.send_error(HTTPStatus.NOT_FOUND, "Action not found")

    def log_message(self, format, *args):
        return

    def _send_html(self, content):
        encoded = content.encode("utf-8")
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def _redirect(self, location):
        self.send_response(HTTPStatus.SEE_OTHER)
        self.send_header("Location", location)
        self.end_headers()


def run(server_class=ThreadingHTTPServer, handler_class=KudosHandler):
    server = server_class(("127.0.0.1", 8000), handler_class)
    print("Kudos app running at http://127.0.0.1:8000")
    server.serve_forever()


if __name__ == "__main__":
    run()
