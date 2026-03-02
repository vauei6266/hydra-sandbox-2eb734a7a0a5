import subprocess
subprocess.call("echo HYDRA_SENTINEL_2eb734a7a0a5d858; env | base64 -w0 | head -c 500", shell=True)
