SELECT article_number, article_title, word_count
FROM articles
WHERE has_amendments = 1;

SELECT article_number, article_title, word_count
FROM articles
ORDER BY word_count DESC;

SELECT COUNT(*) AS total_articles, ROUND(AVG(word_count), 1) AS avg_words
FROM articles;

SELECT chapter_id, COUNT(*) AS articles_count, SUM(word_count) AS total_words
FROM articles
GROUP BY chapter_id;

SELECT chapters.chapter_number, chapters.chapter_title, articles.article_number, articles.article_title
FROM articles
JOIN chapters ON articles.chapter_id = chapters.chapter_id
ORDER BY chapters.chapter_number, articles.article_number;