import pandas as pd
df_result = pd.read_csv('chgk_questions_dataset.tsv', sep='\t', engine='python')


def build_input_text(row):
    parts = []

    if pd.notna(row['text']) and row['text'].strip():
        parts.append(f"Вопрос: {row['text']}")

    if pd.notna(row['answer']) and row['answer'].strip():
        parts.append(f"Ответ: {row['answer']}")

    if pd.notna(row['zachet']) and row['zachet'].strip():
        parts.append(f"Зачёт: {row['zachet']}")

    if pd.notna(row['comment']) and row['comment'].strip():
        parts.append(f"Комментарий: {row['comment']}")

    return "\n".join(parts)


df_result['input_text'] = df_result.apply(build_input_text, axis=1)

df_result = df_result[df_result['author'].notna()
                      & (df_result['author'].str.strip() != "")]

# author_counts = df_result['author'].value_counts()
# min_n = author_counts.min()
# min_n

df_balanced = (
    df_result
    .groupby('author', group_keys=False)
    .apply(lambda x: x.sample(2500, random_state=42))
    .reset_index(drop=True)
    [['author', 'input_text']]
)

df_balanced.to_csv("balanced.tsv", sep='\t', index=False)

df_unbalanced = (
    df_result
    .sample(n=50_000, random_state=42)
    .reset_index(drop=True)
    [['author', 'input_text']]
)

df_unbalanced.to_csv("unbalanced.tsv", sep='\t', index=False)