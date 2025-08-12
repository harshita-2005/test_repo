def flatten_list(lst):
    """Flatten a nested list of lists into a single list."""
    flat = []
    for item in lst:
        if isinstance(item, list):
            flat.extend(flatten_list(item))
        else:
            flat.append(item)
    return flat

def find_max(lst):
    """Return the maximum value in a list."""
    if not lst:
        return None
    return max(lst)

def remove_duplicates(lst):
    """Remove duplicates while preserving order."""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
