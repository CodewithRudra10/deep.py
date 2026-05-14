# def special_words(s):
#     words = s.split()
#     previous_vowel = -1


#     for word in words:
#         if len(word) == len(set(word)) and len(word)>=4:
#             vowel_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1

#             if vowel_count - previous_vowel == 2:
#                 return word
                
#             previous_vowel = vowel_count
#     return None
    

# print(special_words("lamp idea ocean unite"))


# def unique_words(a):
#     words = a.split()
#     best_word = ""
#     previous_vowel = -1
#     max_increase = -1

#     for word in words:
#         if len(word)==len(set(word)) and len(word)>=4:
#             vowel_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1

#             increase = vowel_count - previous_vowel

           


#             if increase > max_increase:
#                 max_increase = increase
#                 best_word = word
            
#             previous_vowel = vowel_count
#     return best_word

# print(unique_words("lamp idea ocean unite eagle")) 



# def special_words(s):
#     words = s.split()

#     previous_vowel = -1
#     max_increase = -1
#     result = ""

#     for word in words:

#         if len(word) >= 4 and len(word) == len(set(word)):

#             vowel_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count += 1

#             increase = vowel_count - previous_vowel

#             if increase > max_increase:
#                 max_increase = increase
#                 result = word

#             previous_vowel = vowel_count

#     return result

# print(special_words("lamp idea ocean unite"))

# def special_word(s):
#     words = s.split()
#     previous_vowel_count = -1

#     for word in words:
#         if len(word)==len(set(word)) and len(word)>=4:

#             current_vowel_count = 0
#             consonant_count = 0

#         for ch in word:
#             if ch.lower() in "aeiou":
#                 current_vowel_count +=1
#             else:
#                 consonant_count +=1

#         increase = current_vowel_count - previous_vowel_count

#         if increase > 0 and consonant_count > current_vowel_count:
#             return word
        
#         previous_vowel_count = current_vowel_count

#     return None
# print(special_word("planet lamp unite strong"))

# def unique_words(s):
#     words = s.split()
#     result = []
#     previous_vowel_count = -1

#     for word in words:
#         if len(word)==len(set(word)) and len(word)>=4:

#             vowel_count = 0
#             consonant_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1
#                 else:
#                     consonant_count +=1
            
#             increase = vowel_count - previous_vowel_count

#             if increase == 1 and consonant_count > vowel_count:
#                 result.append(word)
        
#             previous_vowel_count = vowel_count
#     return result

# print(unique_words("lamp planet strong unite crash"))


# def special_word(a):
#     words = a.split()
#     previous_vowels = -1
#     result_list = []
#     max_increase = -1

#     for word in words:
#         if len(word)==len(set(word)) and len(word)>=4:
#             vowel_count = 0
#             consonant_count = 0

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1
#                 else:
#                     consonant_count +=1
                
            
#             increase = vowel_count - previous_vowels

            
#             if increase > max_increase and consonant_count > vowel_count:
#                 max_increase = increase
#                 result_list = [word]

#                 previous_vowels = vowel_count
#     return result_list
# print(special_word("lamp planet strong unit crash"))


# def special_words(s):
#     words = s.split()

#     previous_vowels = -1
#     max_increase = -1
#     result = []

#     for word in words:

#         if len(word) >= 4 and len(word) == len(set(word)):

#             vowel_count = 0
#             consonant_count = 0

#             for ch in word:

#                 if ch.lower() in "aeiou":
#                     vowel_count += 1
#                 else:
#                     consonant_count += 1

#             increase = vowel_count - previous_vowels

#             if consonant_count > vowel_count:

#                 if increase > max_increase:
#                     max_increase = increase
#                     result = [word]

#                 elif increase == max_increase:
#                     result.append(word)

#             previous_vowels = vowel_count

#     return result

# print(special_words("lamp planet strong unit crash"))

def count_vowels(s):
    words = s.split()
    previous_vowel_count = -1

    for word in words:
        if len(word)==len(set(word)) and len(word)>=4:
            vowel_count = 0
            consonant_count = 0


            for ch in word:
                if ch.lower() in "aeiou":
                    vowel_count +=1
                else:
                    consonant_count +=1

            if vowel_count < previous_vowel_count and consonant_count > vowel_count:
                return word
            
            previous_vowel_count = vowel_count
            result=[word]
    return None

print(count_vowels("planet strong crash unite"))


def vowels(a):
    words = a.split()
    result = []
    min_vowel = float('inf')


    for word in words:
        if len(word)==len(set(word)) and len(word)>=4:
            vowel_count = 0
            consonant_count = 0
            

            for ch in word:
                if ch.lower() in  "aeiou":
                    vowel_count +=1
                else:
                    consonant_count +=1

            if min_vowel >= vowel_count and consonant_count > vowel_count:
                result.append(word)

                min_vowel = vowel_count
    return result
    

print(vowels("planet strong crash unite"))


def special_words(s):
    words = s.split()

    min_vowels = float('inf')
    result = []

    for word in words:

        if len(word) >= 4 and len(word) == len(set(word)):

            vowel_count = 0
            consonant_count = 0

            for ch in word:

                if ch.lower() in "aeiou":
                    vowel_count += 1
                else:
                    consonant_count += 1

            if consonant_count > vowel_count:

                if vowel_count < min_vowels:
                    min_vowels = vowel_count
                    result = [word]

                elif vowel_count == min_vowels:
                    result.append(word)

    return result

print(special_words("planet strong crash unite"))

