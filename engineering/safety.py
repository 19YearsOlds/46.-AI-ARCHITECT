from config.engineering_limits import MAX_STRESS

def is_safe(stress):
    return stress < MAX_STRESS