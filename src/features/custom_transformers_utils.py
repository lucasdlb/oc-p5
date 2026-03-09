import numpy as np
import pandas as pd


def feature_name_combiner_fun(feature: str, category: str) -> str:
    return feature + "__" + category


def sum_str(df: pd.DataFrame) -> pd.DataFrame:
    new_name = "_x_".join(df.columns.to_list())
    df = df.apply(lambda x: "-".join(x.astype(str)), axis=1).to_frame()

    return df.rename(columns={0: new_name})


def identity(df: pd.DataFrame) -> pd.DataFrame:
    return df


def mean_std(df: pd.DataFrame, col_suffix: str | None = None) -> pd.DataFrame:
    df = df.apply([np.mean, np.std], axis=1)
    if col_suffix:
        df = df.add_suffix(f"_{col_suffix}")

    return df


def above_threshold(df: pd.DataFrame, threshold: float = 0) -> pd.DataFrame:
    transformed_cols = [f"is_{col}_above_{threshold}" for col in df.columns]
    for col, new_col in zip(df.columns, transformed_cols, strict=True):
        df = df.assign(**{new_col: 0})
        df.loc[df[col] > threshold, new_col] = 1

    return df[transformed_cols]
