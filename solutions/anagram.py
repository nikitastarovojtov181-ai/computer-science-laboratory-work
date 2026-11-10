def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False

    for char in s1:
        if s1.count(char) != s2.count(char):
            return False

    return True
    
if __name__ == '__main__':
    print(is_anagram("heart", "earth"))
    print(is_anagram("python", "typhon"))
    print(is_anagram("hello", "world"))
    print(is_anagram("ab", "abc"))