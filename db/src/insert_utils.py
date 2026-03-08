def export_df_with_pk(df, table_name, engine, pk="id_employee"):
    df.to_sql(table_name, engine, if_exists="replace", index=True, index_label=pk)

    with engine.begin() as conn:
        conn.exec_driver_sql(
            f'ALTER TABLE "{table_name}" ADD PRIMARY KEY ({pk})'
        )

    print(f"✅ {len(df)} rows inserted into {table_name}")
