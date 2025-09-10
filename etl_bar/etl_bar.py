# Modules to import:
import pandas as pd
from numpy import nan
from faker import Faker
import random as rd
from tqdm import tqdm
from misc_functions.funzionidb import *
from misc_functions.time_module import *

# from query_sql_bar.query_creation_bar import *

insert_bar = "INSERT INTO bar(bar_id, name, id_openstreetmap, longitude, latitude, comune_id) VALUES (%s, %s, %s, %s, %s, %s)"
insert_comune = "INSERT INTO comune VALUES (%s, %s, %s)"
insert_provincia = "INSERT INTO provincia VALUES (%s, %s, %s)"
insert_regione = "INSERT INTO regione VALUES (%s, %s)"


# Functions definition:
# def ricrea_db_coffee():
#     conn = create_sql_connection()
#     create_database(conn, "coffee_break", drop_duplicate=True)
#     conn.close()
#
#     conn = create_sql_connection(db_name="coffee_break")
#     execute_query(conn, l_creation_table_bar + l_constraints_bar)
#     return conn


def formatta_prov(prov):
    if "A'" in prov:
        return prov.replace("A'", "À")
    else:
        return prov


def etl_bar_list(path, db_coffee: mysql.connector.connection):

    # Istanza Faker() e prefissi nomi:
    faker = Faker("it_IT")
    prefix = ["Caffè ", "Bar ", "Caffè Centrale ", "Bar Gelateria ", "Caffetteria ", "Sfiziosità ", "Tavola calda "]

    df = pd.read_csv(path,
                     delimiter=";",
                     encoding="latin-1")

    df.drop(["Anno inserimento", "Data e ora inserimento"], axis="columns", inplace=True)

    # Gestione dati mancanti:
    df.loc[df["Comune"] == "ALTRO", "Comune"] = nan
    df.loc[df["Provincia"] == "ALTRO", "Provincia"] = nan
    df.loc[df["Regione"] == "ALTRO", "Regione"] = nan

    # Inserimento nomi casuali ai bar senza nome:
    for i in tqdm(range(len(df)), desc="Replacing nan Values"):
        if pd.isna(df.iloc[i, 3]):
            df.iloc[i, 3] = rd.choice(prefix) + faker.company()

    df.dropna(inplace=True, ignore_index=True)

    df.drop_duplicates(subset=["Longitudine", "Latitudine"], inplace=True, ignore_index=True)

    df["Provincia"] = df["Provincia"].apply(formatta_prov)

    # df.to_csv("prova111.csv", index=False)

    # Creazione dizionari d'appoggio per chiavi esterne:
    comuni = set(df["Comune"])
    d_comuni = {}
    i = 1
    for elem in comuni:
        d_comuni[elem] = i
        i += 1

    province = set(df["Provincia"])
    d_province = {}
    i = 1
    for elem in province:
        d_province[elem] = i
        i += 1

    regioni = set(df["Regione"])
    d_regione = {}
    i = 1
    for elem in regioni:
        d_regione[elem] = i
        i += 1

    # Sostituzione chiavi esterne:
    for k, v in d_comuni.items():
        df.loc[df["Comune"] == k, "Comune"] = v

    for k, v in d_province.items():
        df.loc[df["Provincia"] == k, "Provincia"] = v

    for k, v in d_regione.items():
        df.loc[df["Regione"] == k, "Regione"] = v

    # Reindexing:
    df = df.reindex(["Nome",
                     "Identificatore in OpenStreetMap",
                     "Longitudine",
                     "Latitudine",
                     "Comune",
                     "Provincia",
                     "Regione"],
                    axis="columns")

    # Creazione liste tuple entità minori:
    l_com_values = [
        (v,
         k,
         int(df.loc[df["Comune"] == v, "Provincia"].to_numpy()[0])
         ) for k, v in d_comuni.items()]
    l_prov_values = [
        (v,
         k,
         int(df.loc[df["Provincia"] == v, "Regione"].to_numpy()[0])
         ) for k, v in d_province.items()]
    l_reg_values = [(v, k) for k, v in d_regione.items()]

    # Formattazione df per data dumping:
    df.drop(["Provincia", "Regione"], axis="columns", inplace=True)
    df.rename({i: i + 1 for i in range(len(df))}, axis="index", inplace=True)

    # Dumping regione:
    execute_many_query(db_coffee, insert_regione, values=l_reg_values, commit=False)
    db_coffee.commit()
    print("Bar: Regione committed.")

    # Dumping provincia:
    execute_many_query(db_coffee, insert_provincia, values=l_prov_values, commit=False)
    db_coffee.commit()
    print("Bar: Provincia committed.")

    # Dumping comune:
    execute_many_query(db_coffee, insert_comune, values=l_com_values, commit=False)
    db_coffee.commit()
    print("Bar: Comune committed.")

    # Dumping bar:
    l_bar_values = [(
        int(elem[0]),
        elem[1],
        int(elem[2]),
        str(elem[3]),
        str(elem[4]),
        int(elem[5])
    ) for elem in df.to_records()]

    for tupla in tqdm(l_bar_values, desc="Dumping bar"):
        execute_query(db_coffee, insert_bar, val=tupla, commit=False)
    db_coffee.commit()
    print("Bar: Bar committed.")


# Main code:
if __name__ == '__main__':
    print("Hello")
    # Creazione database coffee_break:
    # db_coffee = ricrea_db_coffee()
    # etl_bar_list("../dataset/Dataset/Mappa-dei-bar-e-caffe-in-Italia.csv", db_coffee=db_coffee)
