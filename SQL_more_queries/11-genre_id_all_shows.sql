-- Lists all shows with each genre id, or NULL when a show has no genre
-- Keep every show with a LEFT JOIN, ordered by title then genre id
SELECT tv_shows.title, tv_show_genres.genre_id
FROM tv_shows
LEFT JOIN tv_show_genres ON tv_shows.id = tv_show_genres.show_id
ORDER BY tv_shows.title ASC, tv_show_genres.genre_id ASC;
