import sys

def validate_click_interval(interval):
    """Ensure click interval is a positive number."""
    try:
        val = float(interval)
        if val <= 0:
            raise ValueError("Interval must be greater than zero.")
        return val
    except (TypeError, ValueError) as e:
        print(f"[Error] Invalid interval '{interval}': {e}", file=sys.stderr)
        sys.exit(1)

def validate_click_count(count):
    """Ensure click count is either infinite (-1) or a positive integer."""
    try:
        val = int(count)
        if val < -1 or val == 0:
            raise ValueError("Count must be -1 (infinite) or a positive integer.")
        return val
    except (TypeError, ValueError) as e:
        print(f"[Error] Invalid count '{count}': {e}", file=sys.stderr)
        sys.exit(1)

def validate_hotkey(hotkey):
    """Ensure hotkey string is valid and not empty."""
    if not isinstance(hotkey, str) or not hotkey.strip():
        print(f"[Error] Invalid hotkey '{hotkey}': must be a non-empty string.", file=sys.stderr)
        sys.exit(1)
    return hotkey.strip().lower()

def validate_config(config_dict):
    """Run full validation suite on the loaded configuration."""
    validated = {}
    validated['interval'] = validate_click_interval(config_dict.get('interval', 0.1))
    validated['count'] = validate_click_count(config_dict.get('count', -1))
    validated['hotkey'] = validate_hotkey(config_dict.get('hotkey', 'f6'))
    return validated
