INSERT INTO journal_group (id, name) VALUES
(1, 'ИКБО-01-22'),
(2, 'ИКБО-02-22')
ON CONFLICT (id) DO NOTHING;

INSERT INTO journal_subject (id, title) VALUES
(1, 'Веб-разработка'),
(2, 'Базы данных'),
(3, 'Программная инженерия')
ON CONFLICT (id) DO NOTHING;

INSERT INTO journal_student (id, first_name, last_name, email, group_id) VALUES
(1, 'Иван', 'Иванов', 'ivanov@example.com', 1),
(2, 'Анна', 'Петрова', 'petrova@example.com', 1),
(3, 'Павел', 'Сидоров', 'sidorov@example.com', 2),
(4, 'Мария', 'Соколова', 'sokolova@example.com', 2)
ON CONFLICT (id) DO NOTHING;

INSERT INTO journal_lesson (id, date, topic, group_id, subject_id) VALUES
(1, '2026-03-01', 'Django MVC', 1, 1),
(2, '2026-03-02', 'Нормализация', 1, 2),
(3, '2026-03-03', 'REST API', 2, 1),
(4, '2026-03-04', 'Архитектурные паттерны', 2, 3)
ON CONFLICT (id) DO NOTHING;

INSERT INTO journal_attendance (id, status, lesson_id, student_id) VALUES
(1, 'present', 1, 1),
(2, 'absent', 1, 2),
(3, 'late', 2, 1),
(4, 'present', 3, 3),
(5, 'present', 4, 4)
ON CONFLICT (id) DO NOTHING;

INSERT INTO journal_grade (id, value, date, comment, student_id, subject_id) VALUES
(1, 5, '2026-03-01', 'Отлично', 1, 1),
(2, 3, '2026-03-01', 'Нужно доработать', 2, 1),
(3, 4, '2026-03-02', 'Хорошо', 1, 2),
(4, 5, '2026-03-03', 'Отличная работа', 3, 1),
(5, 4, '2026-03-04', 'Уверенный ответ', 4, 3)
ON CONFLICT (id) DO NOTHING;