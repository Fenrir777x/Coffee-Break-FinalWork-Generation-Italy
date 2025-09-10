# Modules to import:
import csv
import pandas as pd
from misc_functions.funzionidb import *
# from query_sql.query_creation_merged import *
from numpy import nan, isnan
from tqdm import tqdm

# Funtions definition:
d_dates = {
    "january": "01",
    "february": "02",
    "march": "03",
    "april": "04",
    "may": "05",
    "june": "06",
    "july": "07",
    "august": "08",
    "september": "09",
    "october": "10",
    "november": "11",
    "december": "12"
}


def formatta_data(data: str):
    l1 = data.split(",")
    l2 = [l1[1].strip(), d_dates[l1[0].split(" ")[0].strip().lower()], l1[0].split(" ")[1].strip().rstrip("htdrns")]
    if len(l2[2]) == 1:
        l2[2] = "0" + l2[2]
    return "-".join(l2)


def formatta_harvest(data: str):  # Sept 2009 - April 2010
    if pd.isna(data):
        return data
    elif len(data) >= 4 and data[-4:].isdigit():
        return data[-4:]
    else:
        return None


def formatta_ico(ico: str):
    if ico == "unknown" or ico == "NONE" or ico == "0" or ico == "x" or ico == "NIL":
        return None
    else:
        return ico


def etl_merged_coffee(
        conn: mysql.connector.connection,
        path="../dataset/Dataset/coffe_arabica_robusta/merged_data_cleaned.csv",
        path_country="../etl_coffee/paesi_caffe.csv"
):
    df = pd.read_csv(path)

    df.drop(
        [
            "Altitude",
            "Number.of.Bags",
            "Bag.Weight",
            "Category.One.Defects",
            "Quakers",
            "Category.Two.Defects",
            "Expiration",
            "unit_of_measurement",
            "Lot.Number",
            "Owner.1",
            "altitude_low_meters",
            "altitude_high_meters",
            "Clean.Cup",
            "Cupper.Points"
        ],
        inplace=True,
        axis="columns"
    )

    df["Grading.Date"] = df["Grading.Date"].apply(formatta_data)
    df["Harvest.Year"] = df["Harvest.Year"].apply(formatta_harvest)
    df["ICO.Number"] = df["ICO.Number"].apply(formatta_ico)

    # FK specie
    specie = set(df["Species"])
    d_specie = {}
    i = 1
    for elem in specie:
        if elem is nan:
            d_specie[elem] = nan
        else:
            d_specie[elem] = i
            i += 1

    # FK owner
    owner = set(df["Owner"])
    d_owner = {}
    i = 1
    for elem in owner:
        if elem is nan:
            d_owner[elem] = nan
        else:
            d_owner[elem] = i
            i += 1

    # FK farm
    farm = set(df["Farm.Name"])
    d_farm = {}
    i = 1
    for elem in farm:
        if elem is nan:
            d_farm[elem] = nan
        else:
            d_farm[elem] = i
            i += 1

    # FK mill
    mill = set(df["Mill"])
    d_mill = {}
    i = 1
    for elem in mill:
        if elem is nan:
            d_mill[elem] = nan
        else:
            d_mill[elem] = i
            i += 1

    # FK partner
    partner = set(df["In.Country.Partner"])
    d_partner = {}
    i = 1
    for elem in partner:
        if elem is nan:
            d_partner[elem] = nan
        else:
            d_partner[elem] = i
            i += 1

    # FK company
    company = set(df["Company"])
    d_company = {}
    i = 1
    for elem in company:
        if elem is nan:
            d_company[elem] = nan
        else:
            d_company[elem] = i
            i += 1

    # FK producer
    producer = set(df["Producer"])
    d_producer = {}
    i = 1
    for elem in producer:
        if elem is nan:
            d_producer[elem] = nan
        else:
            d_producer[elem] = i
            i += 1

    # FK region
    region = set(df["Region"])
    d_region = {}
    i = 1
    for elem in region:
        if elem is nan:
            d_region[elem] = nan
        else:
            d_region[elem] = i
            i += 1

    # FK method
    method = set(df["Processing.Method"])
    d_method = {}
    i = 1
    for elem in method:
        if elem is nan:
            d_method[elem] = nan
        else:
            d_method[elem] = i
            i += 1

    for k, v in d_specie.items():
        df.loc[df["Species"] == k, "Species"] = v

    for k, v in d_owner.items():
        df.loc[df["Owner"] == k, "Owner"] = v

    for k, v in d_farm.items():
        df.loc[df["Farm.Name"] == k, "Farm.Name"] = v

    for k, v in d_mill.items():
        df.loc[df["Mill"] == k, "Mill"] = v

    for k, v in d_partner.items():
        df.loc[df["In.Country.Partner"] == k, "In.Country.Partner"] = v

    for k, v in d_company.items():
        df.loc[df["Company"] == k, "Company"] = v

    for k, v in d_producer.items():
        df.loc[df["Producer"] == k, "Producer"] = v

    for k, v in d_method.items():
        df.loc[df["Processing.Method"] == k, "Processing.Method"] = v

    df.drop("Unnamed: 0", axis="columns", inplace=True)

    df.rename({i: i + 1 for i in range(len(df))}, axis="index", inplace=True)

    df = df.reindex(
        [
            "ICO.Number",
            "Harvest.Year",
            "Grading.Date",
            "Variety",
            "Aroma",
            "Flavor",
            "Aftertaste",
            "Acidity",
            "Body",
            "Balance",
            "Uniformity",  # 10
            "Color",
            "Moisture",
            "Sweetness",
            "Total.Cup.Points",
            "Certification.Body",
            "Certification.Address",
            "Certification.Contact",
            "altitude_mean_meters",
            "Species",
            "Owner",  # 20
            "Farm.Name",
            "Mill",
            "In.Country.Partner",
            "Company",
            "Producer",
            "Region",
            "Processing.Method",
            "Country.of.Origin"
        ],
        axis="columns"
    )

    d_countries = {}
    last_index = 0
    with open(path_country, "r") as f:
        lett = csv.reader(f)
        next(lett)

        for row in lett:
            d_countries[row[1]] = int(row[0])
            last_index = int(row[0])

    last_index += 1

    l_region_values = []
    l_country_values = []

    for i in tqdm(range(len(df)), desc="Formattazione countries coltivazioni"):
        country = df.iloc[i, 28]

        region = df.iloc[i, 26]

        if country in d_countries:
            l_region_values.append((d_region[region], region, d_countries[country]))
        else:
            if country is nan:
                l_region_values.append((d_region[region], region, None))
            else:
                l_country_values.append((last_index, country))
                d_countries[country] = last_index
                l_region_values.append((d_region[region], region, d_countries[country]))
                last_index += 1

    l_region_values = list(set(l_region_values))
    l_region_values1 = []

    for tupla in l_region_values:
        if tupla[1] is nan:
            continue
        else:
            l_region_values1.append(tupla)

    for k, v in d_region.items():
        df.loc[df["Region"] == k, "Region"] = v

    df.to_csv("prova_merged.csv", index=True, index_label="coltivation_id")

    l_species_values = [(v, k) for k, v in d_specie.items() if k is not nan]
    l_mill_values = [(v, k) for k, v in d_mill.items() if k is not nan]
    l_owner_values = [(v, k) for k, v in d_owner.items() if k is not nan]
    l_producer_values = [(v, k) for k, v in d_producer.items() if k is not nan]
    l_company_values = [(v, k) for k, v in d_company.items() if k is not nan]
    l_partner_values = [(v, k) for k, v in d_partner.items() if k is not nan]
    l_method_values = [(v, k) for k, v in d_method.items() if k is not nan]
    l_farm_values = [(v, k) for k, v in d_farm.items() if k is not nan]

    execute_many_query(conn, "INSERT INTO specie VALUES (%s, %s)", values=l_species_values, commit=False)
    execute_many_query(conn, "INSERT INTO mill VALUES (%s, %s)", values=l_mill_values, commit=False)
    conn.commit()
    execute_many_query(conn, "INSERT INTO owner VALUES (%s, %s)", values=l_owner_values, commit=False)
    execute_many_query(conn, "INSERT INTO producer VALUES (%s, %s)", values=l_producer_values, commit=False)
    conn.commit()
    execute_many_query(conn, "INSERT INTO company VALUES (%s, %s)", values=l_company_values, commit=False)
    execute_many_query(conn, "INSERT INTO partner VALUES (%s, %s)", values=l_partner_values, commit=False)
    conn.commit()
    execute_many_query(conn, "INSERT INTO method VALUES (%s, %s)", values=l_method_values, commit=False)
    execute_many_query(conn, "INSERT INTO farm VALUES (%s, %s)", values=l_farm_values, commit=False)
    conn.commit()

    execute_many_query(conn, "INSERT INTO country VALUES (%s, %s)", values=l_country_values, commit=False)
    conn.commit()
    execute_many_query(conn, "INSERT INTO region VALUES (%s, %s, %s)", values=l_region_values1, commit=False)
    conn.commit()

    df.drop("Country.of.Origin", axis="columns", inplace=True)

    l_coltivation_values = []

    for t in tqdm(df.to_records(), desc="Creazione records coltivation"):
        # print(t)
        l1 = []
        for i in range(len(t)):
            if pd.isna(t[i]):
                l1.append(None)
            elif i in (1, 2, 3, 4, 12, 16, 17, 18):
                l1.append(str(t[i]))
            elif i == 0 or i >= 19:
                l1.append(int(t[i]))
            else:
                l1.append(float(t[i]))

        l_coltivation_values.append(tuple(l1))

    for elem in tqdm(l_coltivation_values, desc="Datadumping coltivations"):
        execute_query(conn,
                      "INSERT INTO coltivation VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, "
                      "%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                      val=elem, commit=False)

    conn.commit()


# Main code:
if __name__ == '__main__':
    print("Hello")
