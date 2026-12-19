"""Run in the #1233 package directory with its pinned Python source and NumPy."""
from hashlib import sha256
from pathlib import Path
source = Path("scripts/verify_r4_deep_generative.py").read_text(encoding="utf-8")
if sha256(source.encode()).hexdigest() != "08e4733a704eb6cf471a1ab67b02210f656ad6b1dbe7af13362f7165bbe30d09":
    raise ValueError("Expected #1233 script at c6130a5fa")
term = "(0.75 * eta_res) * agent_residue"
assert source.count(term) == 1
for label,eta,ex,remove in [
    ("base",.8,False,""),("exit",.8,True,""),
    ("no_channel",0,False,""),("no_carry",.8,False,term),
    ("keep_burden",.8,True,"agent_burden[overloaded] = 0.0"),
    ("keep_residue",.8,True,"agent_residue[overloaded] = 0.0")]:
    code=source
    if remove:
        assert source.count(remove)==1
        code=source.replace(remove, "0.0 * agent_residue" if remove==term else "pass")
    ns={"__name__":"test_only"}
    exec(compile(code, "model", "exec"),ns)
    rows=[ns["simulate_order_regime"]("probe",eta,.9,.8,ex,1.05,seed=i)
          for i in [20261218,*range(100)]]
    angles=[r["final_scaffold_angle_deg"] for r in rows]
    print(label,angles[0],min(angles),max(angles),rows[0]["victim_exits"])
