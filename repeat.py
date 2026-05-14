# def count(s):
#     words = s.split()
#     total_count = 0

#     for word in words:
#         vowel_count = 0
#         consonant_count = 0
#         for ch in word:
#             if ch.lower() in "aeiou":
#                 vowel_count +=1
#             else:
#                 consonant_count +=1

#         if vowel_count > consonant_count and len(word) > 3:
#             total_count +=1
#     return total_count

# print(count("apple dog idea fly orange")) 


# def consonant_count(a):
#     words = a.split()
#     total_count = []

#     for word in words:
#         consonant_count = 0
#         vowel_count = 0

#         for ch in word:
#             if ch.lower() not in "aeiou":
#                 consonant_count +=1
#             else:
#                 vowel_count +=1

#         if consonant_count > vowel_count and len(word) % 2==0:
#             total_count.append(word)
#     return total_count
# print(consonant_count("strenghts rhythm myths"))


# def max_consonants(d):
#     words = d.split()
#     max_count = -1
#     result_word = ""

#     for word in words:
#         consonant_count = 0
#         vowel_count = 0

#         for ch in word:
#             if ch.lower() not in "aeiou":
#                 consonant_count +=1
#             else:
#                 vowel_count +=1
            

#         if consonant_count > max_count:
#             max_count = consonant_count
#             result_word = word

#     return result_word

# print(max_consonants("cat strength rhythm apple"))


# def best_word(s):
#     words = s.split()

#     max_count = -1
#     result = ""

#     for word in words:

#         consonant_count = 0

#         if len(word) >= 4:

#             for ch in word:
#                 if ch not in "aeiou":
#                     consonant_count += 1

#             if consonant_count > max_count:
#                 max_count = consonant_count
#                 result = word

#     return result

# print(best_word("cat strength apple rhythm"))

# def words(s):
#     words = s.split()
#     max_vowels = -1
#     count = ""

#     for word in words:
#         vowel_count = 0
        

#         for ch in word:
#             if ch.lower() in "aeiou":
#                 vowel_count +=1
           
            
#         if vowel_count > max_vowels:
#                 max_vowels = vowel_count
#                 count = word
#     return word

# print(words("idea apple lamp"))


# def search_words(s):
#     words = s.split()


#     for word in words:
#         vowel_count = 0
#         consonant_count = 0

#         for ch in word:
#             if ch.lower() in "aeiou":
#                 vowel_count +=1
#             else:
#                 consonant_count +=1
            
#         if vowel_count > consonant_count and word[0]==word[-1]:
#             return True

        
#     return False

# print(search_words("area car idea radar"))


# def max_vowels_word(s):
#     words = s.split()
#     max_vowels = -1
#     count = ""

#     for word in words:
#         vowel_count = 0


#         for ch in word:
#             if ch.lower() in "aeiou":
#                 vowel_count  +=1

#         if vowel_count > max_vowels:
#             max_vowels = vowel_count
#             count = word
#     return count
# print(max_vowels_word("idea gate education lamp"))
             


# def best_words(s):
#     words = s.split()

#     max_vowels = -1
#     result = []

#     for word in words:

#         if len(word) == len(set(word)):

#             vowel_count = 0

#             for ch in word:
#                 if ch in "aeiou":
#                     vowel_count += 1

#             if vowel_count > max_vowels:
#                     max_vowels = vowel_count
#                     result = [word]

#             elif vowel_count == max_vowels:
#                     result.append(word)

#     return result

# print(best_words("idea gate lamp"))



# def unique_word(s):
#     words = s.split()
#     max_vowels = -1
#     best_word = ""

#     for word in words:
#         if len(word) == len(set(word)):
#             vowel_count = 0
          
#         for ch in word:
#             if ch.lower() in "aeiou":
#                 vowel_count +=1

#         if vowel_count > max_vowels:
#             max_vowels = vowel_count
#             max_vowels = vowel_count
#             best_word = word
#         return best_word

#     return max_vowels

# print(unique_word("idea gate lamp"))


# def max_vowel_count(a):
#     words = a.split()
#     max_vowels = -1
    
#     for word in words:
#         if len(word)==len(set(word)):

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1

#             if vowel_count > max_vowels:
#                 max_vowels = vowel_count
                

#     count = 0
#     vowel_count = 0

#     for word in words:
#         if len(word)==len(set(words)):
            

#             for ch in word:
#                 if ch.lower() in "aeiou":
#                     vowel_count +=1
                
#             if vowel_count > max_vowels:
#                     count +=1
#     return count

# print(max_vowel_count("idea gate equal"))

