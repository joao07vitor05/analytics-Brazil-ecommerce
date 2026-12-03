
"""
Modelo 1 - Previsão de atraso de entrega
Projeto: Olist Brazilian E-Commerce Analytics

Fluxo:
1. Carregar dataset do PostgreSQL
2. Separar treino, validação e teste temporalmente
3. Treinar e avaliar o Dummy Classifier
4. Treinar a Regressão Logística
5. Avaliar diferentes thresholds na validação
6. Avaliar o modelo no teste final
7. Analisar o desempenho por mês
"""

import pandas as pd
from sqlalchemy import create_engine

from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)

from src.config import DATABASE_URL
from ml.src.preprocessing import create_preprocessor
from ml.src.evaluate import evaluate_model


# Threshold escolhido durante a etapa de validação
BEST_THRESHOLD = 0.20


def load_dataset():
    """Carrega o dataset de atraso do PostgreSQL."""

    engine = create_engine(DATABASE_URL)

    query = """
        SELECT *
        FROM ml.order_delay_dataset
    """

    df = pd.read_sql(query, con=engine)

    engine.dispose()

    print(f"\nDataset carregado: {len(df)} pedidos")

    return df


def split_dataset(df, split_name="treino/teste"):
    """Realiza separação temporal dos dados."""

    df = df.sort_values(
        "purchase_timestamp"
    ).reset_index(drop=True)

    split_index = int(len(df) * 0.80)

    train_df = df.iloc[:split_index].copy()
    test_df = df.iloc[split_index:].copy()

    excluded_columns = [
        "order_id",
        "purchase_timestamp",
        "is_late"
    ]

    feature_columns = [
        column
        for column in df.columns
        if column not in excluded_columns
    ]

    X_train = train_df[feature_columns]
    X_test = test_df[feature_columns]

    y_train = train_df["is_late"]
    y_test = test_df["is_late"]

    print(f"\n--- Separação temporal: {split_name} ---")

    print(f"Registros para treinamento: {len(X_train)}")
    print(f"Registros para avaliação: {len(X_test)}")

    print(
        f"Última compra do treinamento: "
        f"{train_df['purchase_timestamp'].max()}"
    )

    print(
        f"Primeira compra da avaliação: "
        f"{test_df['purchase_timestamp'].min()}"
    )

    print("\nDistribuição do alvo no treinamento:")
    print(y_train.value_counts(normalize=True) * 100)

    print("\nDistribuição do alvo na avaliação:")
    print(y_test.value_counts(normalize=True) * 100)

    return X_train, X_test, y_train, y_test, train_df, test_df


def train_dummy_model(X_train, y_train):
    """Treina o modelo de referência."""

    model = DummyClassifier(
        strategy="most_frequent"
    )

    print("\nTreinando Dummy Classifier...")

    model.fit(X_train, y_train)

    print("Dummy Classifier treinado!")

    return model


def train_model(X_train, y_train):
    """Treina a Regressão Logística com pré-processamento."""

    preprocessor = create_preprocessor(X_train)

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                LogisticRegression(
                    class_weight=None,
                    max_iter=1000,
                    random_state=42
                )
            )
        ]
    )

    print("\nTreinando Regressão Logística...")

    model.fit(X_train, y_train)

    print("Regressão Logística treinada!")

    return model


def evaluate_thresholds(model, X_val, y_val):
    """Compara thresholds utilizando exclusivamente a validação."""

    y_proba = model.predict_proba(X_val)[:, 1]

    thresholds = [
        0.10, 0.20, 0.30, 0.40,
        0.50, 0.60, 0.70, 0.80
    ]

    print("\n" + "=" * 65)
    print("AVALIAÇÃO DE THRESHOLDS - VALIDAÇÃO")
    print("=" * 65)

    print(
        f"{'Threshold':<12}"
        f"{'Precisão':<12}"
        f"{'Recall':<12}"
        f"{'F1-score':<12}"
        f"{'% Previsões':<15}"
    )

    for threshold in thresholds:
        y_pred = (y_proba >= threshold).astype(int)

        precision = precision_score(
            y_val, y_pred, zero_division=0
        )

        recall = recall_score(
            y_val, y_pred, zero_division=0
        )

        f1 = f1_score(
            y_val, y_pred, zero_division=0
        )

        prediction_rate = y_pred.mean() * 100

        print(
            f"{threshold:<12.2f}"
            f"{precision:<12.4f}"
            f"{recall:<12.4f}"
            f"{f1:<12.4f}"
            f"{prediction_rate:<15.2f}"
        )


def analyze_test_by_month(model, test_df, X_test, y_test):
    """Analisa o desempenho do modelo em cada mês do teste final."""

    y_proba = model.predict_proba(X_test)[:, 1]

    y_pred = (
        y_proba >= BEST_THRESHOLD
    ).astype(int)

    analysis_df = pd.DataFrame({
        "purchase_timestamp": test_df["purchase_timestamp"].values,
        "actual": y_test.values,
        "predicted": y_pred
    })

    analysis_df["month"] = pd.to_datetime(
        analysis_df["purchase_timestamp"]
    ).dt.to_period("M")

    print("\n" + "=" * 65)
    print("DESEMPENHO POR MÊS - TESTE FINAL")
    print("=" * 65)

    for month, group in analysis_df.groupby("month"):

        precision = precision_score(
            group["actual"],
            group["predicted"],
            zero_division=0
        )

        recall = recall_score(
            group["actual"],
            group["predicted"],
            zero_division=0
        )

        f1 = f1_score(
            group["actual"],
            group["predicted"],
            zero_division=0
        )

        true_positives = (
            (group["actual"] == 1) &
            (group["predicted"] == 1)
        ).sum()

        print(f"\nMês: {month}")
        print(f"Pedidos avaliados: {len(group)}")
        print(f"Atrasos reais: {group['actual'].sum()}")
        print(f"Atrasos previstos: {group['predicted'].sum()}")
        print(f"Atrasos identificados corretamente: {true_positives}")
        print(f"Taxa real de atraso: {group['actual'].mean():.2%}")
        print(f"Precisão: {precision:.4f}")
        print(f"Recall: {recall:.4f}")
        print(f"F1-score: {f1:.4f}")


def main():

    # 1. Carregar dataset
    df = load_dataset()

    # 2. Separar treino e teste final
    (
        X_train_full,
        X_test,
        y_train_full,
        y_test,
        train_df,
        test_df
    ) = split_dataset(df, "treino/teste final")

    # 3. Separar treino e validação
    (
        X_train,
        X_val,
        y_train,
        y_val,
        _,
        _
    ) = split_dataset(train_df, "treino/validação")

    # 4. Treinar modelo de referência
    dummy_model = train_dummy_model(
        X_train_full,
        y_train_full
    )

    # 5. Treinar modelo para seleção do threshold
    validation_model = train_model(
        X_train,
        y_train
    )

    # 6. Avaliar thresholds na validação
    evaluate_thresholds(
        validation_model,
        X_val,
        y_val
    )

    # 7. Treinar modelo final com todos os dados de treinamento
    final_model = train_model(
        X_train_full,
        y_train_full
    )

    # 8. Avaliar modelo de referência no teste final
    evaluate_model(
        dummy_model,
        X_test,
        y_test,
        "Dummy Classifier - Teste Final"
    )

    # 9. Avaliar Regressão Logística no teste final
    evaluate_model(
        final_model,
        X_test,
        y_test,
        "Regressão Logística - Teste Final",
        threshold=BEST_THRESHOLD
    )

    # 10. Analisar desempenho por mês
    analyze_test_by_month(
        final_model,
        test_df,
        X_test,
        y_test
    )


if __name__ == "__main__":
    main()
