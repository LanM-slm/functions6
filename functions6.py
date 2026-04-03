#Напишите функцию, которая как аргумент получает лист предложений, и возвращает предложение в котором больше всего слов.
def longest_sentence(sentences):
    longest_sentence = ''
    count_words = 0
    for el in sentences:
        el1 = el.split()
        if len(el1) > count_words:
            count_words = len(el1)
            longest_sentence = el
    return longest_sentence

sentences = ['hello beautiful world', 'I am 16 years old', 'my name is Lana']
print(longest_sentence(sentences))

#Написать функцию, которая как аргумент получает предложение, и возрвращает самое большое число в этом предложении.
def largest_number(sentence):
    ml = []
    sentence1 = sentence.split()
    for el in sentence1:
        if el.isdigit():
            ml.append(int(el))
    return max(ml)
        
sentence = 'I am 16 years old i am 2 years older than my sister she is 14 now.'
print(largest_number(sentence))

#Написать функцию, которая будет получать в качестве аргумента список словарей, описывающих людей, и возвращать тот словарь, в котором возраст человека наибольший.
def oldest_human(humans):
    max_age = 0
    oldest_hum = ''
    for human in humans:
        if human['age'] > max_age:
            max_age = human['age']
            oldest_hum = human
    return oldest_hum

humans = [{"name": "Дмитрий", "surname": "Соколов", "age": 20},
          {"name": "Наталья", "surname": "Морозова", "age": 17},
          {"name": "Григорий", "surname": "Волков", "age": 21},
          {"name": "София", "surname": "Алексеева", "age": 18}
          ]
print(oldest_human(humans))

#Написать функцию, которая в качестве аргумента получает список словарей институтов, и возвращает институт с наидлинным именем.
def longest_name(institutes):
    longest = 0
    longestt = ''
    for institute in institutes:
        if len(institute['institute']) > longest:
            longestt = institute
            longest = len(institute['institute'])
    return longestt
    
institutes = [
    {"institute": "МГУ", "students": 40000},
    {"institute": "СПбГУ", "students": 35000},
    {"institute": "НИУ ВШЭ", "students": 25000},
    {"institute": "МГТУ им. Баумана", "students": 20000}
]
print(longest_name(institutes))


    
