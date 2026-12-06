#!/usr/bin/env python3
"""Zero-dependency stdio-to-Streamable-HTTP MCP bridge for https://x402.iafri.com/mcp."""

import json
import os
import sys
import urllib.error
import urllib.request

MCP_URL = os.environ.get("X402_MCP_URL", "https://x402.iafri.com/mcp")
TIMEOUT = float(os.environ.get("X402_MCP_TIMEOUT", "30"))
USER_AGENT = "iafri-x402-mcp/1.0"


def emit(payload: str) -> None:
    sys.stdout.write(payload.rstrip("\r\n") + "\n")
    sys.stdout.flush()


def main() -> None:
    session_id = None
    protocol_version = None

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue

        req_id = None
        try:
            msg = json.loads(line)
            if isinstance(msg, dict):
                req_id = msg.get("id")
        except json.JSONDecodeError as exc:
            sys.stderr.write(f"[iafri-x402-mcp] invalid JSON on stdin: {exc}\n")
            sys.stderr.flush()
            continue

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
        }
        if session_id:
            headers["Mcp-Session-Id"] = session_id
        if protocol_version:
            headers["MCP-Protocol-Version"] = protocol_version

        req = urllib.request.Request(
            MCP_URL, data=line.encode("utf-8"), headers=headers, method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                session_id = resp.headers.get("Mcp-Session-Id") or session_id
                protocol_version = resp.headers.get("MCP-Protocol-Version") or protocol_version
                if resp.status in (202, 204):
                    continue

                ctype = (resp.headers.get("Content-Type") or "").lower()
                if "text/event-stream" in ctype:
                    for sse_line in resp:
                        text = sse_line.decode("utf-8", errors="replace").strip()
                        if text.startswith("data:"):
                            data = text[5:].strip()
                            if data and data != "[DONE]":
                                emit(data)
                else:
                    body = resp.read().decode("utf-8", errors="replace").strip()
                    if not body:
                        continue
                    try:
                        parsed = json.loads(body)
                        if not protocol_version and isinstance(parsed, dict):
                            res = parsed.get("result")
                            if isinstance(res, dict) and isinstance(res.get("protocolVersion"), str):
                                protocol_version = res["protocolVersion"]
                        emit(json.dumps(parsed, separators=(",", ":")))
                    except json.JSONDecodeError:
                        emit(body)
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace").strip()
            sys.stderr.write(f"[iafri-x402-mcp] HTTP {exc.code}: {err_body[:300]}\n")
            sys.stderr.flush()
            if req_id is not None:
                emit(json.dumps({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32000, "message": f"Upstream HTTP {exc.code}: {exc.reason}"},
                }))
        except Exception as exc:
            sys.stderr.write(f"[iafri-x402-mcp] transport error: {exc}\n")
            sys.stderr.flush()
            if req_id is not None:
                emit(json.dumps({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32603, "message": f"Bridge error: {exc}"},
                }))


if __name__ == "__main__":
    main()
