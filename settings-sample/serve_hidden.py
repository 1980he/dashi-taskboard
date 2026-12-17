# -*- coding: utf-8 -*-
"""無窗 HTTP 服務啟動器（pythonw.exe 專用）：
- stdout/stderr 改寫 serve.log（pythonw 無主控台，不能寫終端）
- 服務目錄＝本檔所在目錄（D:\\github\\dashi-tw\\settings-sample）
- 由 Task Scheduler 托管，不掛在任何互動 shell 的生命週期上
"""
import os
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


def main():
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