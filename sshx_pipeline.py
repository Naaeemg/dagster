import dagster
import subprocess
import threading

def run_sshx():
    subprocess.run(
        "curl -sSf https://sshx.io/get | sh -s run > /tmp/sshx.log 2>&1",
        shell=True
    )

@dagster.op
def start_sshx_op(context):
    t = threading.Thread(target=run_sshx, daemon=True)
    t.start()
    import time
    time.sleep(30)
    try:
        with open("/tmp/sshx.log") as f:
            link = f.read()
            context.log.info(f"sshx link: {link}")
            return link
    except:
        return "not ready"

@dagster.job
def sshx_job():
    start_sshx_op()
