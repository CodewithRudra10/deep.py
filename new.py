def count_vowels(s):
    words = s.split()
    count = 0

    for word in words:
        count_vowel = 0
        for ch in word:
            if ch in "aeiou":
                count_vowel += 1

        if count_vowel == 2:
                count +=1
    return count

print(count_vowels("sky dog idea apple"))


# def sum_of_digits(a):
#     count = 0

#     for ch in a:
#         if ch.isdigit():
#             digit = int(ch)
#             if digit > 5:
#                 count +=digit

#     return count

# print(sum_of_digits("a1b673"))


# def consonants(s):
#     words = s.split()

#     for word in words:
#         max_val = s[0]
#         for word in s:
#             if word not in "aeiou":
#                 if word > max_val:
#                     max_val = word
#     return word

# print(consonants(""))


# def has_unique_word(s):
#     words = s.split()
    
#     for word in words:
#         if len(word) == len(set(word)):
#             return True
#     return False

# print(has_unique_word("apple dog moon"))



# def vowels(s):
#     words = s.split()
#     count = 0
    
#     for word in words:
#         vowel_count = 0
#         for ch in words:
#             if ch in "aeiou":
#                 vowel_count +=1
    
            
#     if vowel_count == 2:
#                 count +=1
        
#     return count

# print(vowels("apple dog idea sky"))


# def consonant_count(a):
#     words = a.split()
#     count = 0
#     vowels = "aeiou"

#     for word in words:
#         vowel_count = 0
#         consonant_count = 0


#         for ch in word.lower():
#             if ch in vowels:
#                 vowel_count +=1
#             else:
#                 consonant_count +=1

#         if consonant_count > vowel_count:
#                 count+=1
#     return count

# print(consonant_count("dog sky apple ceo"))



def count_special_words(s):
    words = s.split()
    count = 0
    vowels = "aeiou"

    for word in words:
        vowel_count = 0
        consonant_count = 0

        for ch in word:
            if ch in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

        if consonant_count > vowel_count :
                count += 1

    return count

print(count_special_words("apple dog sky idea"))
                          
