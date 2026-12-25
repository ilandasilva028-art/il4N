import http.server,os,sys
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q+'.html' if not os.path.exists(q) and os.path.exists(q+'.html') else q
    def log_message(s,*a):pass
    def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
os.chdir('/home/user/il4N/site'); http.server.ThreadingHTTPServer(('127.0.0.1',8765),H).serve_forever()
