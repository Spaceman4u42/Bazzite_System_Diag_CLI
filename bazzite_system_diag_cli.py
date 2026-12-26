def main():
 import json,os,platform,shutil
 print(json.dumps(dict(host=platform.node(),load=os.getloadavg(),free_gb=round(shutil.disk_usage("/").free/1e9,2))))
if __name__=="__main__": main()
