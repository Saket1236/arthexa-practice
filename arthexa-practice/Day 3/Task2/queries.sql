-- 1. Find all books written by R. K. Narayan
SELECT title
FROM books
WHERE author = 'R. K. Narayan'
ORDER BY title;

-- 2. Count the number of books per author
SELECT author, COUNT(*) AS total_books
FROM books
GROUP BY author
ORDER BY author;

-- 3. Find books published before 2000
SELECT title, year
FROM books
WHERE year < 2000
ORDER BY year;

-- 4. Sort books by publication year
SELECT title, year
FROM books
ORDER BY year ASC;

-- 5. Find which member borrowed which book
SELECT members.name, books.title
FROM loans
JOIN members ON loans.member_id = members.id
JOIN books ON loans.book_id = books.id
ORDER BY members.name;