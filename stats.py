def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents
    
def get_words(path_to_file):
    content = get_book_text(path_to_file)
    words = content.split()
    num_words = 0
    for word in words:
        num_words += 1
    return num_words

def get_letters(path_to_file):
    dict1 = {}
    words = get_book_text(path_to_file)
    for word in words:
        word = word.lower()
        for letter in word:
            dict1[letter] = 0
    for word in words:
        word = word.lower()
        for letter in word:
            dict1[letter] += 1
    list1 = []
    for k in dict1:
        if str.isalpha(k) == False:
            continue
        list1.append({"char" : k, "num" : dict1[k]})
    list1.sort(key=lambda x: x["num"], reverse=True)   
    return list1