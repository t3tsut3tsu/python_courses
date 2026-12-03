from addresses import Address, Mailing

mail1 = Mailing(address_from=Address(630000, "Novosibirsk", "Bogdana Hmelnitskogo", "1/1", "None"), address_to=Address(630501, "Krasnoobsk", "None", "None", "310"), cost=5000, track="9000131458")
mail2 = Mailing(address_from=Address(630501, "Krasnoobsk", "None", "None", "310"), address_to=Address(630000, "Novosibirsk", "Bogdana Hmelnitskogo", "1/1", "None"), cost=1500, track="9000131458")
mail3 = Mailing(address_from=Address(532387, "Rostov", "Pobedy", "1", "1"), address_to=Address(127890, "Ryazan", "Kirova", "15", "15/1"), cost=35500, track="9000131458")

mails = [mail1, mail2, mail3]

for i in range(len(mails)):
     print(f"Отправление {mails[i].track} из {mails[i].address_from.city}, {mails[i].address_from.street}, {mails[i].address_from.house}-{mails[i].address_from.apartments} в {mails[i].address_to.city}, {mails[i].address_to.street}, {mails[i].address_to.house}-{mails[i].address_to.apartments}. Стоимость {mails[i].cost} рублей.")
