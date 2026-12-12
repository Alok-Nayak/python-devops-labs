import psutil

def get_system_metrics():
    """This API get's the sysstem metrics(CPU, Memory, Disk, System Health..)
    Based on CPU Threshold i.e. 30 (configurable)"""

    cpu_percentage = psutil.cpu_percent(interval=1)
    memory_percentage = psutil.virtual_memory().percent
    disk_percent = psutil.disk_usage("/").percent

    cpu_threshold = 30

    status = "High CPU Usgaes" if cpu_percentage > cpu_threshold else "Healthy"
    
    return{
        "cpu_percentage" : cpu_percentage,
        "memory_percentage" : memory_percentage,
        "disk_percentage" : disk_percent,
        "cpu_threshold" : cpu_threshold,
        "system_status" : status
    }