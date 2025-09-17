"""
Mock obspython module for development outside OBS Studio
This prevents import errors in VS Code while developing
"""

# Mock constants that OBS uses
OBS_COMBO_TYPE_LIST = 0
OBS_COMBO_FORMAT_STRING = 0
OBS_TEXT_INFO = 0
OBS_TEXT_DEFAULT = 0

# Mock functions
def obs_properties_create():
    return {"type": "properties"}

def obs_properties_add_text(props, name, label, text_type):
    return f"text_{name}"

def obs_properties_add_int(props, name, label, min_val, max_val, step):
    return f"int_{name}"

def obs_properties_add_float_slider(props, name, label, min_val, max_val, step):
    return f"float_{name}"

def obs_properties_add_list(props, name, label, combo_type, combo_format):
    return f"list_{name}"

def obs_data_get_int(settings, key):
    return 1280  # Default value

def obs_data_get_double(settings, key):
    return 0.8  # Default value

def obs_data_get_string(settings, key):
    return ""  # Default value

def obs_data_set_default_int(settings, key, value):
    pass

def obs_data_set_default_double(settings, key, value):
    pass

def obs_data_set_default_string(settings, key, value):
    pass

# Add more mock functions as needed...