# def vowel_count(s):
#     words = s.split()

#     result = []
#     previous_vowel_count = -1

#     for word in words:

#         if len(word) == len(set(word)):

#             vowel_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count += 1

#             if vowel_count > previous_vowel_count:
#                 result.append(word)

#             previous_vowel_count = vowel_count

#     return result

# print(vowel_count("lamp idea gate equal"))


# def special_words(s):
#     words = s.split()

#     result = []
#     previous_vowels = -1

#     for word in words:

#         if len(word) == len(set(word)):

#             vowel_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count += 1

#             if vowel_count > previous_vowels:
#                 result.append(word)

#                 previous_vowels = vowel_count

#     return result

# print(special_words("lamp idea gate equal"))


# def count_vowels(a):
#     words = a.split()
#     previous_vowels = -1

#     for word in words:
#         if len(word) == len(set(word)):
#             vowel_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1

#             if vowel_count < previous_vowels:
#                 return word

#             previous_vowels = vowel_count
#     return False


# print(count_vowels("idea equal lamp gate"))



# def unique_words(s):
#     words = s.split()
#     previous_vowels = -1
#     result = []

#     for word in words:
#         vowel_count = 0
#         if len(word) == len(set(words)):

#             for ch in word:
#                 if ch.lower() in "aeiou" and len(word) >=4:
#                     vowel_count+=1

#             if vowel_count > previous_vowels:
#                         result.append(word)
                    
#             previous_vowels = vowel_count
#     return result

# print(unique_words("cat idea equal gate lamp ocean"))


# def unique_words(s):
#     words = s.split()
#     previous_vowel_count = -1
#     result = []

#     for word in words:
#         if len(word) == len(set(word)) and len(word) >=4:
#             vowel_count = 0
              
#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1

#             if previous_vowel_count > vowel_count:
#                 result.append(word)
            
#             previous_vowel_count = vowel_count
#     return result

# print(unique_words("cat idea equal gate lamp ocean "))



def unique_words(s):
    words = s.split()
    previous_vowels = -1
    max_increase = -1
    best_word = ""

    for word in words:
        if len(word)==len(set(word)) and len(word)>=4:
            current_vowel=0

            for ch in word:
                if ch.lower() in "aeiou":
                    current_vowel +=1

            increase = current_vowel = previous_vowels


            if increase > max_increase:
                max_increase = increase
                best_word = word
            previous_vowels = current_vowel
    return best_word

print(unique_words("lamp idea ocean unite"))


def count_vowels(s):
    words = s.split()
    previous_vowel = -1
    best_word = []

    for word in words:
        if len(word)==len(set(word)) and len(word)>=4:
            vowel_count = 0

            for ch in word:
                if ch.lower() in "aeiou":
                    vowel_count +=1

        increase = vowel_count - previous_vowel
        
        if increase >=2:
            best_word.append(word)

            previous_vowel = vowel_count
        
    return best_word
print(count_vowels("lamp idea ocean unite"))



def special_words(s):
    words = s.split()

    previous_vowels = -1
    result = []

    for word in words:

        if len(word) >= 4 and len(word) == len(set(word)):

            vowel_count = 0

            for ch in word:
                if ch.lower() in "aeiou":
                    vowel_count += 1

            increase = vowel_count - previous_vowels

            if increase >= 2:
                result.append(word)

        previous_vowels = vowel_count

    return result

print(special_words("lamp idea ocean unite"))



                      
                        



