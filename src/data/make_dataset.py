import os
import pandas as pd
import argparse


def download_dataset(path):
    """
    Descarga un dataset público si no existe en data/raw.
    (Telco Customer Churn dataset)
    """
    url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"

    print("[INFO] Descargando dataset desde GitHub...")
    df = pd.read_csv(url)
    df.to_csv(path, index=False)
    print(f"[INFO] Dataset descargado en: {path}")
    return df


def load_raw_dataset(raw_path):
    """
    Carga el dataset raw; si no existe, dispara la descarga.
    """
    if not os.path.exists(raw_path):
        print("[WARN] No se encontró el archivo raw. Se descargará automáticamente.")
        df = download_dataset(raw_path)
    else:
        print(f"[INFO] Cargando dataset existente desde {raw_path}...")
        df = pd.read_csv(raw_path)

    return df


def preprocess(df):
    """
    Preprocesamiento básico para tener un dataset consistente:
    - Limpieza de columnas
    - Conversión de variables numéricas
    - Transformación de Yes/No a 1/0
    """
    print("[INFO] Iniciando preprocesamiento...")

    # Renombrar columnas a snake_case
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    # Convertir TotalCharges a numérico (tiene valores vacíos)
    if "totalcharges" in df.columns:
        df["totalcharges"] = pd.to_numeric(df["totalcharges"], errors="coerce")
        df["totalcharges"] = df["totalcharges"].fillna(
            df["totalcharges"].median())

    # Convertir Yes/No a 1/0
    for col in df.select_dtypes(include="object").columns:
        if set(df[col].unique()) == {"Yes", "No"} or set(df[col].unique()) == {"No", "Yes"}:
            df[col] = df[col].map({"Yes": 1, "No": 0})

    print("[INFO] Preprocesamiento completo.")
    return df


def main(args):
    raw_path = os.path.join(args.raw_dir, "churn.csv")
    processed_path = os.path.join(args.processed_dir, "churn_processed.csv")

    print("[INFO] Iniciando pipeline make_dataset...")

    # 1. Cargar dataset raw (o descargarlo)
    df = load_raw_dataset(raw_path)

    # 2. Procesar
    df_processed = preprocess(df)

    # 3. Crear carpeta processed si no existe
    os.makedirs(args.processed_dir, exist_ok=True)

    # 4. Guardar archivo procesado
    df_processed.to_csv(processed_path, index=False)
    print(f"[INFO] Dataset procesado guardado en: {processed_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--raw_dir",
        default="data/raw",
        help="Carpeta donde se guardará/leerá el dataset raw"
    )
    parser.add_argument(
        "--processed_dir",
        default="data/processed",
        help="Carpeta donde se guardará el dataset procesado"
    )

    args = parser.parse_args()
    main(args)
