import math
from datetime import date

# 1. создание словаря письма
email = {
    "subject": " Test Message ",
    "from": " Luba.Sender@Company.ru ",
    "to": " Receiver@GMAIL.com ",
    "body": "Hello,\n\tThis is a test email.\nRegards, Luba"
}
print(email)

# 2. создание переменной дата_отправки_письма, добавление переменной в словарь
send_date = date.today().strftime("%Y-%m-%d")
email["date"] = send_date
print(email)

# 3. нормализация е-mail адресов: удаление пробелов по краям и приведение к нижнему регистру
email["from"] = email["from"].strip().lower()
email["to"] = email["to"].strip().lower()
print(email)

# 4. извлечение логина и домена отправителя
login, domain = email["from"].split("@")
print(login)
print(domain)

# 5. короткая версия текста
email["short_body"] = email["body"][:10] + "..."
print(email["short_body"])

# 6. создание списка доменов с уникальными названиями
personal_domain = ['gmail.com','list.ru', 'yahoo.com','outlook.com',
 'hotmail.com','icloud.com','yandex.ru',
 'mail.ru','list.ru','bk.ru','inbox.ru'
]
corporate_domain = ['company.ru','corporation.com','university.edu',
 'organization.org','company.ru', 'business.net'
]
personal_domain = list(set(personal_domain))
corporate_domain = list(set(corporate_domain))
print(personal_domain)
print(corporate_domain)

# 7. проверка пересечений доменов
intersection = set(personal_domain) & set(corporate_domain)
print(intersection)

# 8. проверка корпоративности отправителя
is_corporate = domain in corporate_domain
print(is_corporate)

# 9. 'чистый' текст письма
email["clean_body"] = email["body"].replace("\t", " ").replace("\n", " ")
print(email["clean_body"])

# 10. формирование текста отправленного письма
email["sent_text"] = f'''
Кому: {email["to"]}, от {email["from"]}
Тема: {email["subject"]}, дата {email["date"]}
{email["clean_body"]}
'''
print(email["sent_text"])

# 11. подсчет количества страниц и округление в большую сторону результата деления
pages = math.ceil(len(email["sent_text"]) / 500)
print(len(email["sent_text"]))
print(pages)

#12. проверка пустоты темы и тела письма
is_subject_empty = True
is_body_empty = True
is_subject_empty = not email["subject"].strip()
is_body_empty = not email["body"].strip()
print(is_subject_empty)
print(is_body_empty)

# 13. создание маски email отправителя
email["masked_from"] = login[:2] +"***@" + domain
print(email["masked_from"])

# 14. удаление доменов из списка личных
personal_domain.remove("list.ru")
personal_domain.remove("bk.ru")
print(personal_domain)


