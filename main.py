import platform
import shutil
import sys
print("===== SYSTEM INFORMATION =====")
print(f"Operating system:{platform.system()}")
print(f"OS version:{platform.release()}")
print(f"Architecture:{platform.machine()}")
print(f"Python version:{sys.version.split()[0]}")
disk=shutil.disk_usage("/")
print(f"Total disk space: {disk.total / (1024**3):.2f} GB")
print(f"Used disk space: {disk.used / (1024**3):.2f} GB")
print(f"Free disk space: {disk.free / (1024**3):.2f} GB")
