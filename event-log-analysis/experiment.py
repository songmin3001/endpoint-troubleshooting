"""Evaluate 2 simple rules using synthetic, labeled security events."""
import csv, random
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent/"results"
def generate():
    rng=random.Random(2026);rows=[]
    for i in range(200):
        abnormal=i%5==0
        failures=rng.randint(3,12) if abnormal else rng.randint(0,5)
        unusual=rng.random() < (.72 if abnormal else .10)
        blocked=rng.random() < (.56 if abnormal else .04)
        severity="HIGH" if rng.random()<(.73 if abnormal else .24) else "LOW"
        old=severity=="HIGH"; new=(failures>=7 or (unusual and failures>=4) or blocked)
        rows.append(dict(event_id=i+1,login_failures=failures,unusual_time=unusual,
                         blocked_action=blocked,severity=severity,label=abnormal,
                         before=old,after=new))
    return rows
def evaluate(rows,key):
    tp=sum(r["label"] and r[key] for r in rows);tn=sum(not r["label"] and not r[key] for r in rows)
    fp=sum(not r["label"] and r[key] for r in rows);fn=sum(r["label"] and not r[key] for r in rows)
    return dict(method=key,tp=tp,tn=tn,fp=fp,fn=fn,accuracy=(tp+tn)/len(rows))
def save(path,rows):
    with path.open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
def main():
    OUT.mkdir(exist_ok=True);rows=generate();metrics=[evaluate(rows,k) for k in ("before","after")]
    save(OUT/"event_classification.csv",rows);save(OUT/"event_metrics.csv",metrics)
    fig,axes=plt.subplots(1,3,figsize=(10,3.7))
    for ax,m in zip(axes[:2],metrics):
        values=[[m["tn"],m["fp"]],[m["fn"],m["tp"]]]
        ax.imshow(values,cmap="Blues",vmin=0,vmax=len(rows))
        for y in range(2):
            for x in range(2):ax.text(x,y,values[y][x],ha="center",va="center",color="white" if values[y][x]>100 else "black")
        ax.set_xticks([0,1],["Normal","Alert"]);ax.set_yticks([0,1],["Normal","Anomaly"])
        ax.set_title(m["method"]);ax.set_xlabel("Predicted")
    axes[0].set_ylabel("True")
    bars=axes[2].bar(["Before","After"],[100*m["accuracy"] for m in metrics],color=["#8495A7","#187D86"])
    axes[2].bar_label(bars,fmt="%.1f%%");axes[2].set_ylim(0,120);axes[2].set_ylabel("Accuracy (%)")
    fig.suptitle("Synthetic security events | 200 cases")
    fig.tight_layout();fig.savefig(OUT/"event_classification.png",dpi=160);plt.close(fig)
    print(metrics)
if __name__=="__main__":main()
