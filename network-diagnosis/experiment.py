"""Offline diagnosis of predefined network test scenarios. No network traffic."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent/"results"
CHECKS=["link","address","gateway","dns","route","firewall","port","tls","proxy","application"]
# A failed check represents a recorded diagnostic observation in an offline test fixture.
SCENARIOS=[("link","offline"),("address","offline"),("gateway","offline"),
           ("dns","name_error"),("route","timeout"),("firewall","timeout"),
           ("port","refused"),("tls","certificate_error"),("proxy","timeout"),
           ("application","http_error")]
BASIC={"offline":"link","name_error":"dns","timeout":"route",
       "refused":"port","certificate_error":"tls","http_error":"application"}
def diagnose(checks):
    return next((key for key in CHECKS if not checks[key]),"healthy")
def main():
    OUT.mkdir(exist_ok=True); rows=[]
    for i,(expected,symptom) in enumerate(SCENARIOS,1):
        checks={key:key!=expected for key in CHECKS}
        before=BASIC.get(symptom,"unknown");after=diagnose(checks)
        rows.append(dict(case=i,symptom=symptom,expected=expected,**checks,
                         before=before,after=after,before_correct=before==expected,after_correct=after==expected))
    with (OUT/"network_diagnosis.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    values=[100*sum(r[k] for r in rows)/len(rows) for k in ("before_correct","after_correct")]
    fig,ax=plt.subplots(figsize=(6,4)); bars=ax.bar(["Symptom only","Checklist"],values,color=["#8495A7","#187D86"])
    ax.bar_label(bars,fmt="%.0f%%");ax.set_ylim(0,115);ax.set_ylabel("Correct (%)")
    ax.set_title("Offline network diagnosis | predefined cases")
    fig.tight_layout();fig.savefig(OUT/"network_diagnosis.png",dpi=160);plt.close(fig)
    print(dict(zip(["symptom_only","checklist"],values)))
if __name__=="__main__":main()
