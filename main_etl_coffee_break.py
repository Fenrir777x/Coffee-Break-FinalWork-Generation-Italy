# Modules to import:
from misc_functions.funzionidb import *
from misc_functions.time_module import *
from etl_bar.etl_bar import etl_bar_list
from etl_bar.query_sql_bar.query_creation_bar import *
from etl_coffee.sql_query.query_tab_primo_DB import *
from etl_coffee.primo_DB import inserimento_dati
from etl_merged.etl_merged import etl_merged_coffee
from etl_merged.query_sql.query_creation_merged import *
from curiositè.curiositè import *


def ricrea_db_coffee():
    conn = create_sql_connection()
    create_database(conn, "coffee_break", drop_duplicate=True)
    conn.close()

    conn = create_sql_connection(db_name="coffee_break")
    execute_query(conn,
                  l_creation_table_bar + l_creation + l_creation_merged + l_constraints_bar + l_alter + l_constraints_merged + l_creation_curiosita)
    return conn


if __name__ == '__main__':
    inizio = timestamp_begin()

    db_coffee = ricrea_db_coffee()

    inserimento_dati("etl_coffee/tipi_caffe.csv", db_coffee)

    etl_bar_list("dataset/Dataset/Mappa-dei-bar-e-caffe-in-Italia.csv", db_coffee)

    etl_merged_coffee(db_coffee, path="dataset/Dataset/coffe_arabica_robusta/merged_data_cleaned.csv",
                      path_country="etl_coffee/paesi_caffe.csv")

    curiosita(db_coffee, path_gpt="curiositè/gpt")

    fine = timestamp_end()

    durata(inizio, fine)
