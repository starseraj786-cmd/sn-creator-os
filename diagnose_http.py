import json, os, socket, subprocess, sys, time, urllib.request
PORT=18739
p=subprocess.Popen([sys.executable,"server.py"],cwd=".",stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True,env={**os.environ,"PORT":str(PORT)})
time.sleep(.4)
result={"socket":False,"http":{},"stderr":""}
try:
    try:
        with socket.create_connection(("127.0.0.1",PORT),timeout=2): result["socket"]=True
    except Exception as e: result["socket_error"]=str(e)
    for path in ["/","/health","/ready","/missing"]:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{PORT}{path}",timeout=2) as r:
                result["http"][path]={"status":r.status,"body":r.read().decode()}
        except Exception as e:
            result["http"][path]={"error":str(e)}
finally:
    p.terminate()
    try: p.wait(timeout=2)
    except subprocess.TimeoutExpired: p.kill()
    result["stderr"]=p.stderr.read()
print(json.dumps(result))
