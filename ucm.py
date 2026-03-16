# Create a dictionary named test_settings and add some values to it
test_settings = {
    'theme': 'light',
    'notifications': 'enabled'
}

def add_setting(settings_dict, key_value_tuple):
    """
    Add a new setting to the settings dictionary.
    
    Parameters:
    settings_dict: dictionary of settings
    key_value_tuple: tuple containing a key-value pair
    
    Returns:
    Success or error message
    """
    # Convert key and value to lowercase
    key = key_value_tuple[0].lower()
    value = key_value_tuple[1].lower()
    
    # Check if key already exists
    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    # Add the new key-value pair
    settings_dict[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings_dict, key_value_tuple):
    """
    Update an existing setting in the settings dictionary.
    
    Parameters:
    settings_dict: dictionary of settings
    key_value_tuple: tuple containing a key-value pair
    
    Returns:
    Success or error message
    """
    # Convert key and value to lowercase
    key = key_value_tuple[0].lower()
    value = key_value_tuple[1].lower()
    
    # Check if key exists
    if key not in settings_dict:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    
    # Update the existing key-value pair
    settings_dict[key] = value
    return f"Setting '{key}' updated to '{value}' successfully!"

def delete_setting(settings_dict, key):
    """
    Delete a setting from the settings dictionary.
    
    Parameters:
    settings_dict: dictionary of settings
    key: key to delete
    
    Returns:
    Success or error message
    """
    # Convert key to lowercase
    key = key.lower()
    
    # Check if key exists
    if key not in settings_dict:
        return "Setting not found!"
    
    # Remove the key-value pair
    del settings_dict[key]
    return f"Setting '{key}' deleted successfully!"

def view_settings(settings_dict):
    """
    View all settings in a formatted way.
    
    Parameters:
    settings_dict: dictionary of settings
    
    Returns:
    Formatted string of settings or "No settings available" message
    """
    # Check if dictionary is empty
    if not settings_dict:
        return "No settings available."
    
    # Start with the header
    result = "Current User Settings:\n"
    
    # Add each key-value pair with capitalized key
    for key, value in settings_dict.items():
        capitalized_key = key.capitalize()
        result += f"{capitalized_key}: {value}\n"
    
    return result
