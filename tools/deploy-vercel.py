#!/usr/bin/env python3
"""
Deploy the site/ folder to Vercel as a static site (no build step, no node/npm).

    VERCEL_TOKEN=xxx python3 tools/deploy-vercel.py [project-name]

Notes
-----
* The `files[].data` field carries the RAW file content (not base64).
* `framework: null` makes Vercel serve the files as a plain static site.
* Deployment protection (Vercel Authentication) is switched off on the project so the
  judges can open the URL without an account.
"""
import base64
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
TOKEN = os.environ.get("VERCEL_TOKEN", "").strip()
NAME = sys.argv[1] if len(sys.argv) > 1 else "instax-parallel"
API = "https://api.vercel.com"


def req(method, path, body=None, ctype="application/json"):
    data = body if isinstance(body, bytes) else (json.dumps(body).encode() if body is not None else None)
    r = urllib.request.Request(API + path, data=data, method=method)
    r.add_header("Authorization", "Bearer " + TOKEN)
    if data is not None:
        r.add_header("Content-Type", ctype)
    try:
        with urllib.request.urlopen(r, timeout=180) as resp:
            return json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return {"error": {"message": e.read().decode()[:400], "code": e.code}}


def main():
    if not TOKEN:
        sys.exit("set VERCEL_TOKEN")
    if not os.path.isfile(os.path.join(SITE, "index.html")):
        sys.exit("missing site/index.html")

    # 1. project (create if needed)
    proj = req("GET", "/v9/projects/" + NAME)
    if "error" in proj:
        proj = req("POST", "/v10/projects", {"name": NAME, "framework": None})
        if "error" in proj:
            sys.exit("project error: " + json.dumps(proj["error"]))
    print("project :", proj.get("name"), "|", proj.get("id"))

    # 2. public access - no Vercel login required to view
    p = req("PATCH", "/v9/projects/" + NAME, {"ssoProtection": None})
    print("public  :", "ssoProtection ->", json.dumps(p.get("ssoProtection")) if "error" not in p else p["error"])

    # 3. collect files (raw content)
    files = []
    for dirpath, _dirs, names in os.walk(SITE):
        for n in sorted(names):
            full = os.path.join(dirpath, n)
            rel = os.path.relpath(full, SITE).replace(os.sep, "/")
            raw = open(full, "rb").read()
            try:
                content = raw.decode("utf-8")
            except UnicodeDecodeError:
                content = base64.b64encode(raw).decode()
                files.append({"file": rel, "encoding": "base64", "data": content})
                continue
            files.append({"file": rel, "data": content})
            print("  upload:", rel, len(raw), "bytes")

    # 4. deploy
    dep = {}
    for attempt in range(4):
        try:
            dep = req("POST", "/v13/deployments", {
                "name": NAME,
                "target": "production",
                "files": files,
                "projectSettings": {"framework": None, "outputDirectory": None},
            })
        except Exception as e:
            print("deploy attempt %d failed: %s" % (attempt + 1, str(e)[:90]))
            time.sleep(4)
            continue
        if "error" not in dep:
            break
        print("deploy attempt %d: %s" % (attempt + 1, json.dumps(dep["error"])[:140]))
        time.sleep(4)
    if not dep or "error" in dep:
        sys.exit("deploy error: " + json.dumps(dep.get("error", {"message": "no response"})))
    print("deploy  :", dep.get("id"), "|", dep.get("readyState") or dep.get("state"))
    print("URL     : https://" + (dep.get("url") or "?"))
    print("ALIAS   : https://" + NAME + ".vercel.app")

    # 5. pin the production alias to THIS deployment.
    #    Without this, any other deployment (e.g. a blocked git one) can steal the
    #    alias and the public URL starts returning 404.
    #    Wait for READY first, otherwise the API refuses the pin.
    import time
    state = dep.get("readyState") or dep.get("state")
    tries = 0
    while state not in ("READY", "ERROR") and tries < 20:
        time.sleep(3)
        tries += 1
        cur = req("GET", "/v13/deployments/" + dep["id"])
        state = cur.get("readyState") or cur.get("state")
        if cur.get("error"):
            break
    print("ready  :", state, "(%ds)" % (tries * 3))
    al = req("POST", "/v13/deployments/%s/aliases" % dep["id"], {"alias": NAME + ".vercel.app"})
    if "error" in al:
        print("alias   : WARNING " + json.dumps(al["error"])[:160])
    else:
        print("alias   : pinned to this deployment")


if __name__ == "__main__":
    main()
