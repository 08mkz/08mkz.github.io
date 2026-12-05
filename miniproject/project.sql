-- источник: adilet.zan.kz (Трудовой кодекс Республики Казахстан от 23 ноября 2015 года № 414DROP TABLE IF EXISTS articles;
DROP TABLE IF EXISTS chapters;

CREATE TABLE chapters (
    chapter_id INTEGER PRIMARY KEY,
    chapter_number INTEGER NOT NULL,
    chapter_title TEXT NOT NULL,
    section_name TEXT NOT NULL
);

CREATE TABLE articles (
    article_id INTEGER PRIMARY KEY,
    chapter_id INTEGER NOT NULL,
    article_number INTEGER NOT NULL,
    article_title TEXT NOT NULL,
    word_count INTEGER NOT NULL,
    has_amendments INTEGER NOT NULL,
    FOREIGN KEY (chapter_id) REFERENCES chapters(chapter_id)
);

INSERT INTO chapters (chapter_id, chapter_number, chapter_title, section_name) VALUES
(1, 1, 'Основные положения', 'Раздел 1. Общие положения'),
(2, 4, 'Трудовой договор', 'Раздел 2. Трудовые отношения'),
(3, 6, 'Рабочее время', 'Раздел 2. Трудовые отношения'),
(4, 7, 'Время отдыха', 'Раздел 2. Трудовые отношения');

INSERT INTO articles (article_id, chapter_id, article_number, article_title, word_count, has_amendments) VALUES
(1, 1, 1, 'Основные понятия, используемые в настоящем Кодексе', 980, 1),
(2, 1, 4, 'Принципы трудового законодательства Республики Казахстан', 210, 0),
(3, 1, 5, 'Свобода труда', 120, 0),
(4, 1, 6, 'Запрещение дискриминации в сфере труда', 260, 1),
(5, 2, 27, 'Отличие трудового договора от иных видов договоров', 190, 0),
(6, 2, 28, 'Содержание трудового договора', 450, 1),
(7, 2, 30, 'Срок трудового договора', 520, 1),
(8, 2, 31, 'Возраст, с которого допускается заключение трудового договора', 230, 0),
(9, 2, 36, 'Условие об испытательном сроке в трудовом договоре', 240, 1),
(10, 3, 67, 'Понятие рабочего времени', 150, 0),
(11, 3, 68, 'Нормальная продолжительность рабочего времени', 180, 0),
(12, 3, 69, 'Сокращенная продолжительность рабочего времени для отдельных категорий работников', 310, 1),
(13, 3, 76, 'Работа в ночное время', 195, 0),
(14, 4, 80, 'Понятие времени отдыха', 95, 0),
(15, 4, 81, 'Перерыв для отдыха и приема пищи', 220, 0),
(16, 4, 87, 'Виды оплачиваемых ежегодных трудовых отпусков', 280, 1);