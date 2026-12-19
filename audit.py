import subprocess
import os
import shutil



def show_username():
    print("== Linux Enumeration Tool is starting ==")
    try:
        with open("/etc/passwd") as f:
            for line in f:
                fields = line.split(":")
                print(fields[0])
    except PermissionError as e:
        print(f"could not read :{e}")
    except FileNotFoundError as e:
        print(f"could not read :{e}")

show_username()



def show_operatingsystem():
    print("\n== Details of Operating system ==")
    try:
        with open("/etc/os-release") as f:
            for line in f:
                print(line,end="")
    except PermissionError as e:
        print(f"could not read :{e}")
    except FileNotFoundError as e:
        print(f"could not read :{e}")

show_operatingsystem()



def show_kernelversion():
    print("\n== Details of kernel version ==")
    try:
        with open("/proc/version") as f:
            for content in f:
                print(content)
    except PermissionError as e:
        print(f"could not read :{e}")
    except FileNotFoundError as e:
        print(f"could not read :{e}")

show_kernelversion()


def show_architecture():
    print("\n==  Details of Architecture of linux ==")

    try:
        result = subprocess.run(["uname", "-m"], capture_output=True ,text=True, timeout=10)
        print(result.stdout)

    except PermissionError as e:
        print(f"could not read :{e}")
    except FileNotFoundError as e:
        print(f"could not read :{e}")

show_architecture()




def show_hostname():
    print("\n== Details of Hostname, current user, and current UID ==")
    try:
        host = subprocess.run(["hostname"], capture_output=True ,text=True, timeout=10)        
        user = subprocess.run(["whoami"], capture_output=True, text=True, timeout=10)
        print(f"Hostname: {host.stdout.strip()}")
        print(f"Username: {user.stdout.strip()}")
        print(f"User ID:  {os.getuid()}")

    except PermissionError as e:
        print(f"could not read :{e}")
    except FileNotFoundError as e:
        print(f"could not read :{e}")

show_hostname()

def show_group():
    print("\n== List of groups ==")
    try:
        with open("/etc/group") as f:
            for line in f:
                field = line.split(":")
                print(field[0])
    except PermissionError as e:
        print(f"could not read :{e}")
    except FileNotFoundError as e:
        print(f"could not read :{e}")

show_group()

def show_compilers():
    print("\n== Compilers ==")
    for name in ["gcc", "g++", "clang", "make"]:
        print(f"{name}: {shutil.which(name) or 'not found'}")

show_compilers()


def show_sidh():
    try:
        print("\n== SUID ==")
        command = ["find", "/", "-type", "f", "-perm", "-4000"]
        res = subprocess.run(command, capture_output=True, text=True)
        print(res.stdout)
    except Exception as e:
        print(f"Error occurred: {e}")

show_sidh()

def show_cron():
    try:
        print("\n== Cron Jobs ==")
        with open("/etc/crontab") as f:
            for line in f:
                print(line, end="")
    except FileNotFoundError as e:
        print(f"Error Occurred: {e}")
    except PermissionError as e:
        print(f"Error Occurred: {e}")

show_cron()


def show_runprocesses():
    try:
        print("\n== Running processes ==")
        res = subprocess.run(["ps", "aux"], capture_output=True, text=True)
        print("res.stdout")
    except PermissionError as e:
            print(f"Error Occurred: {e}")
    
show_runprocesses()

def show_sudoperm():
    try:
        print("\n== Sudo Permissions ==")
        res = subprocess.run(["sudo", "-l"], capture_output=True, text=True)
        print("res.stdout")
    except PermissionError as e:
            print(f"Error Occurred: {e}")

show_sudoperm()



