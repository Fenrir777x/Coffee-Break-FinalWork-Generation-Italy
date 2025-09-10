# Module to import:
import os
import pandas as pd
from tqdm import tqdm
from statistics import mean


# Functions definition:
def format_col_name(df: pd.DataFrame):
    col_to_del = []
    d_reindex = {}

    for colname in df.columns:
        if colname == "Country":
            d_reindex[colname] = colname
        elif colname.startswith("19") or colname.startswith("20"):
            if "/" in colname:
                d_reindex[colname] = colname[:colname.find("/")]
            else:
                d_reindex[colname] = colname
        else:
            col_to_del.append(colname)

    df.drop(col_to_del, inplace=True, axis="columns")
    df.rename(d_reindex, axis="columns", inplace=True)
    df.sort_values(by="Country", inplace=True)
    return df


def formatta_rapporto(df: pd.DataFrame):
    l_rapporti = []
    for j in range(1, len(df.columns)):
        if df.iloc[1, j] != 0 and df.iloc[18, j] != 0:
            tot = int(df.iloc[1, j]) + int(df.iloc[18, j])
            l_rapporti.append(int(df.iloc[1, j]) / tot)
    rapporto = round(mean(l_rapporti), 2)

    for z in range(len(df.columns)):
        if df.iloc[1, z] == 0 and df.iloc[18, z] == 0:
            df.iloc[1, z] = round(int(df.iloc[2, z]) * rapporto)
            df.iloc[18, z] = round(int(df.iloc[2, z]) * (1 - rapporto))

    df.drop(2, axis="index", inplace=True)
    return df


# Main code:
dest_path = os.path.abspath("new_datasets")
path = "../dataset/Dataset/coffe_consumption_import_export"
path = os.path.abspath(path)

for file in tqdm(os.listdir(path), desc="Formatting csv..."):
    new_filename = file.split(".")[0] + "_formatted" + ".csv"
    os.chdir(path)
    df = format_col_name(pd.read_csv(file))

    if "import" in file or "re_export" in file:
        df = formatta_rapporto(df)

    lista_col = list(df.columns)
    lung_anni = len(lista_col)

    df1 = pd.DataFrame()
    for i in range(len(df)):
        country = df.iloc[i, 0].strip()
        for j in range(1, lung_anni):
            df1 = pd.concat(
                [
                    df1,
                    pd.DataFrame(
                        {
                            "Country": country,
                            "Anno": lista_col[j],
                            "Valore(kg)": df.iloc[i, j]
                        },
                        index=[0]
                    )
                ],
                ignore_index=True
            )
    df1.to_csv(f"{dest_path}/{new_filename}", index=False)
