import os, json, shutil, subprocess
def run_diag():
 mem=open("/proc/meminfo").read().splitlines()
 tot=int(mem.__getitem__(0).split().pop(1))//1024
 avail=int(mem.__getitem__(2).split().pop(1))//1024
 disk=shutil.disk_usage("/var/home")
 st=subprocess.run(("rpm-ostree","status","--json"),capture_output=True,text=True,check=False)
 return {"ram_total_mb":tot,"ram_avail_mb":avail,"home_free_gb":round(disk.free/1e9,2),"ostree_ok":st.returncode==0}
if __name__=="__main__":
 print(json.dumps(run_diag(),indent=2))
