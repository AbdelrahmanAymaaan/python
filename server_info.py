import subprocess

def get_server_info():
    try:
        # Current User Current Directory Disk Usage Memory Usage Current Date
        current_user = subprocess.run(['whoami'], capture_output=True, text=True).stdout.strip()
        current_directory = subprocess.run(['pwd'], capture_output=True, text=True).stdout.strip()
        disk_usage = subprocess.run(['df', '-h'], capture_output=True, text=True).stdout.strip()
        memory_usage = subprocess.run(['free', '-h'], capture_output=True, text=True).stdout.strip()
        current_date = subprocess.run(['date'], capture_output=True, text=True).stdout.strip()

        return {
            'current_user': current_user,
            'current_directory': current_directory,
            'disk_usage': disk_usage,
            'memory_usage': memory_usage,
            'current_date': current_date
        }
    except Exception as e:
        return {'error': str(e)}
    
if __name__ == "__main__":
    info = get_server_info()
    for key, value in info.items():
        print(f"{key}: {value}")