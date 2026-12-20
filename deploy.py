"""Lets GitHub Actions update the live site after every merge to main.
"""
import hmac
import os
import subprocess

from flask import Blueprint, abort, request

deploy_bp = Blueprint("deploy", __name__)
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))


@deploy_bp.route("/deploy", methods=["POST"])
def deploy():
    secret = os.environ.get("DEPLOY_SECRET", "")
    sent = request.headers.get("X-Deploy-Secret", "")
    if not secret or not hmac.compare_digest(secret, sent):
        abort(403)

    result = subprocess.run(
        ["git", "pull", "--ff-only"],
        cwd=PROJECT_DIR, capture_output=True, text=True, timeout=60,
    )
    if result.returncode != 0:
        return result.stderr, 500

    # On PythonAnywhere, touching the WSGI file reloads the web app
    wsgi_file = os.environ.get("WSGI_FILE")
    if wsgi_file:
        os.utime(wsgi_file)
    return result.stdout, 200