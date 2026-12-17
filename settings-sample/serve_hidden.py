# -*- coding: utf-8 -*-
"""無窗 HTTP 服務啟動器（pythonw.exe 專用）：
- stdout/stderr 改寫 serve.log（pythonw 無主控台，不能寫終端）
- 服務目錄＝本檔所在目錄（E:\\projects\\dashi-taskboard-git\\settings-sample）
- 由 Task Scheduler 托管，不掛在任何互動 shell 的生命週期上
- 單例守衛：Startup VBS 與排程任務都會點名啟動，雙啟時第二個實例安静退出
  （12-17 修：雙啟衝突＝使用者看到的「二次重啟錯誤訊息」；log 從不記 bind 錯，
  因錯誤從 VBS 彈出——守衛讓第二例根本不到 bind）
"""
import os
import socket
import sys
import http.server
import socketserver

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "serve.log")

_log = open(LOG, "a", buffering=1, encoding="utf-8")
sys.stdout = _log
sys.stderr = _log

os.chdir(HERE)
PORT = 47825


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def already_running() -> bool:
    """PORT 已在聽＝服務活著；第二個啟動例安靜退出（純函式語義，離線可測連接失敗路徑）。"""
    s = socket.socket()
    s.settimeout(1)
    try:
        s.connect(("127.0.0.1", PORT))
        return True
    except OSError:
        return False
    finally:
        s.close()


def main():
    if already_running():
        _log.write("already running on %s (second launcher pid=%s exits quietly)\n"
                   % (PORT, os.getpid()))
        _log.flush()
        return
    handler = http.server.SimpleHTTPRequestHandler
    with Server(("127.0.0.1", PORT), handler) as httpd:
        _log.write("serving %s on %s (pid=%s, python=%s)\n"
                   % (HERE, PORT, os.getpid(), sys.executable))
        _log.flush()
        try:
            httpd.serve_forever()
        finally:
            _log.write("stopped\n")


if __name__ == "__main__":
    main()