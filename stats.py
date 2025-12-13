def get_num_words(text):
    """
    Counts the number of words in a given text.
    
    Args:
        text (str): The text to count words in.
    
    Returns:
        int: The number of words in the text.
    """
    words = text.split()
    return len(words)

def get_num_characters(text):
    """
    Counts the frequency of characters in a given text.
    
    Args:
        text (str): The text to count characters in.
    
    Returns:
        dict: A dictionary with characters as keys and their frequencies as values.
    """
    text = text.lower()
    char_count = {}
    for char in text:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def dict_to_sorted_list(char_dict):
    """
    Converts a character frequency dictionary to a list of tuples.
    
    Args:
        char_dict (dict): A dictionary with characters as keys and their frequencies as values.
    
    Returns:
        list: A list of tuples. 
    """
    char_list = []
    for char, count in char_dict.items():
        char_list.append({'char': char, 'num': count})
    char_list.sort(reverse=True, key=lambda x: x['num'])
    return char_list