import pandas as pd


def clean_eval_df(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    df["heure_supplementaires"] = (
        df["heure_supplementaires"].map({"Oui": 1, "Non": 0}).astype("Int64")
    )
    df["augementation_salaire_precedente"] = (
        df["augementation_salaire_precedente"].str.replace(" %", "").astype("Int64")
    )
    df["id_employee"] = df["eval_number"].str.replace("E_", "").astype("Int64")
    df.drop(columns=["eval_number"], inplace=True)

    df.set_index("id_employee", inplace=True)

    return df


def clean_sirh_df(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    df.loc[df["departement"] == "Ressources Humaines", "departement"] = "RH"

    df["id_employee"] = df["id_employee"].astype("object").astype("Int64")
    df.drop(columns=["nombre_heures_travailless"], inplace=True)

    df.set_index("id_employee", inplace=True)

    return df


def clean_sondage_df(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    df["a_quitte_l_entreprise"] = (
        df["a_quitte_l_entreprise"].map({"Oui": 1, "Non": 0}).astype("Int64")
    )
    df["id_employee"] = df["code_sondage"].astype("object").astype("Int64")
    df["ayant_enfants"] = df["ayant_enfants"].map({"Y": 1, "N": 0}).astype("Int64")

    df.loc[df["domaine_etude"] == "Ressources Humaines", "domaine_etude"] = "RH-etudes"

    df.drop(columns=["code_sondage"], inplace=True)
    df.drop(columns=["ayant_enfants"], inplace=True)
    df.drop(columns=["nombre_employee_sous_responsabilite"], inplace=True)

    df.set_index("id_employee", inplace=True)

    return df

