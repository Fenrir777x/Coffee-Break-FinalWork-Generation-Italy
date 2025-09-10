from misc_functions.funzionidb import *
# from sql_query.query_tab_primo_DB import *
import csv
from faker import Faker
import random
from tqdm import tqdm
import numpy as np
import datetime
# import hashlib


def inserimento_dati(path, conn: mysql.connector.connection):
    fake = Faker()
    lista_gender = ["M", "F"]
    # conn = create_sql_connection(host_name, username)
    # create_database(conn, db_name, drop_duplicate=True)
    # conn = create_sql_connection(host_name, username, db_name=db_name)
    # execute_query(conn, l_creation)
    # execute_query(conn, l_alter)
    with open(path, "r", encoding="UTF-8") as f:
        lettore = csv.reader(f)
        next(lettore)
        d_c = {}
        d_r = {}
        d_roast = {}
        d_user = {}
        for row in tqdm(lettore):
            d = 0
            if row[4].capitalize() in d_c:
                c1 = d_c[row[4].capitalize()]
            else:
                c1 = len(d_c) + 1
                d_c[row[4].capitalize()] = c1
                execute_query(conn, "INSERT INTO country VALUES(%s, %s)", commit=False, val=(c1, row[4]))
            if row[5].capitalize() in d_c:
                c2 = d_c[row[5].capitalize()]
            else:
                c2 = len(d_c) + 1
                d_c[row[5].capitalize()] = c2
                execute_query(conn, "INSERT INTO country VALUES(%s, %s)", commit=False, val=(c2, row[5]))
            if row[2].capitalize() in d_r:
                id_r = d_r[row[2].capitalize()]
            else:
                id_r = len(d_r) + 1
                d_r[row[2].capitalize()] = id_r
                execute_query(conn, "INSERT INTO roaster VALUES(%s, %s, %s)", commit=False, val=(id_r, row[2], c1))
            if row[3] in d_roast:
                roast = d_roast[row[3]]
            elif row[3] == "":
                roast = None
            else:
                roast = len(d_roast) + 1
                d_roast[row[3]] = roast
                execute_query(conn, "INSERT INTO roast VALUES(%s, %s)", commit=False, val=(roast, row[3]))
            execute_query(conn, "INSERT INTO coffee VALUES(%s, %s, %s, %s, %s, %s, %s)", commit=False,
                          val=(row[0], row[1], row[6], row[7], id_r, c2, roast))
            for i in range(1, 4):
                d += 1
                username = fake.user_name()
                if username not in d_user:
                    id_u = len(d_user) + 1
                    d_user[username] = id_u
                    gender = random.choice(lista_gender)
                    birthday = fake.date_of_birth(minimum_age=18, maximum_age=100)
                    mail = fake.email()
                    password = fake.password()
                    password_nascosta = nascondi_password(password)
                    execute_query(conn, "INSERT INTO utente(user_ID, username, password, email, birthday, gender) "
                                        "VALUES(%s, %s, %s, %s, %s, %s)", commit=False,
                                  val=(id_u, username, password_nascosta, mail, birthday, gender))
                else:
                    id_u = d_user[username]
                desc = row[8 + d]
                execute_query(conn, "INSERT INTO review(testo, coffee_ID, user_ID) VALUES(%s, %s, %s)",
                              commit=False, val=(desc, row[0], id_u))

        conn.commit()


def crea_csv_paesi(nome_nuovo_file, conn: mysql.connector.connection):
    # conn = create_sql_connection(host_name, username, db_name=db_name)
    with open(nome_nuovo_file, "w", encoding="UTF-8", newline="") as f:
        paesi = read_query(conn, "SELECT * FROM country")
        scrittore = csv.writer(f)
        header = ["country_ID", "country_name"]
        scrittore.writerow(header)
        for paese in paesi:
            scrittore.writerow(paese)
