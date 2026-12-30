"""Recovery of an experiment-owned child process only."""
import csv, subprocess, sys, time, statistics
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "results"
def start_child():
    return subprocess.Popen([sys.executable, "-u", "-c",
        "import time; print('READY', flush=True); time.sleep(60)"],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)

def cleanup(child):
    if child.poll() is None:
        child.terminate()
    try:
        child.wait(timeout=5)
    except subprocess.TimeoutExpired:
        child.kill()
        child.wait()
    if child.stdout:
        child.stdout.close()

def run_once(interval):
    child = start_child()
    try:
        if child.stdout.readline().strip() != "READY":
            raise RuntimeError("Test process failed to start")
        start = time.perf_counter()
        child.terminate()
        time.sleep(interval)
        while child.poll() is None:
            if time.perf_counter() - start > 5:
                raise TimeoutError("Test process did not stop")
            time.sleep(interval)
        detect = time.perf_counter()
        cleanup(child)
        child = start_child()
        if child.stdout.readline().strip() != "READY":
            raise RuntimeError("Test process failed to recover")
        end = time.perf_counter()
        return (detect-start)*1000, (end-start)*1000, child.poll() is None
    finally:
        cleanup(child)

def main():
    OUT.mkdir(exist_ok=True)
    rows=[]
    for mode, interval in [("slow_poll", .2), ("fast_poll", .02)]:
        for trial in range(1,11):
            detected, recovered, ready = run_once(interval)
            rows.append(dict(mode=mode, trial=trial, poll_seconds=interval,
                detection_ms=round(detected,3), recovery_ms=round(recovered,3),
                ready=ready))
    with (OUT/"agent_recovery.csv").open("w", newline="") as f:
        writer=csv.DictWriter(f, fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    labels=["slow_poll","fast_poll"]
    values=[statistics.median(r["recovery_ms"] for r in rows if r["mode"]==m) for m in labels]
    fig, ax=plt.subplots(figsize=(6,4)); bars=ax.bar(labels,values,color=["#8495A7","#187D86"])
    ax.bar_label(bars,fmt="%.1f");ax.set_ylabel("Median recovery (ms)")
    ax.set_title("Local test child process | 10 runs each");fig.tight_layout()
    fig.savefig(OUT/"agent_recovery.png",dpi=160);plt.close(fig)
    print(dict(zip(labels,values)))
if __name__=="__main__":main()
