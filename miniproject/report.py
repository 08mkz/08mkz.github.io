import sqlite3
from pathlib import Path

db_path = Path(__file__).resolve().parent / "project.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

query = """
SELECT
    chapters.chapter_number,
    chapters.chapter_title,
    COUNT(articles.article_id),
    SUM(articles.word_count)
FROM chapters
JOIN articles ON chapters.chapter_id = articles.chapter_id
GROUP BY chapters.chapter_id
ORDER BY chapters.chapter_number;
"""

cursor.execute(query)
rows = cursor.fetchall()

print("Отчёт по главам кодекса:")
total_articles = 0

for chapter_num, chapter_title, articles_count, total_words in rows:
    print(f"Глава {chapter_num} ({chapter_title}): статей - {articles_count}, слов - {total_words}")
    total_articles += articles_count

print(f"Итого статей: {total_articles}")
conn.close()